"""Read-only access to the Helsinki CityGML/OSM graph projection (helsinki_graph.sqlite).

nodes(node_id, original_id, labels_json, properties_json), edges(edge_id, start_node_id, end_node_id,
relationship_type, properties_json). Labels are exact JSON-array members; properties are JSON text.
"""
import json
import math
import re
import sqlite3
from collections import Counter
from functools import lru_cache

import numpy as np
from pyproj import Transformer

DB_FILE = "helsinki_graph.sqlite"
GUIDE = "SourceGuide.md"
PROJ = "SourceProjection.json"
ATTR = "Attribution.md"


@lru_cache(maxsize=4)
def con(path: str) -> sqlite3.Connection:
    return sqlite3.connect(f"file:{path}?mode=ro", uri=True, check_same_thread=False)


def node(db, original_id: str):
    """(node_id, labels, props) for an original_id, or None."""
    r = db.execute("SELECT node_id, labels_json, properties_json FROM nodes WHERE original_id=?",
                   (original_id,)).fetchone()
    return (r[0], json.loads(r[1]), json.loads(r[2])) if r else None


def node_by_id(db, node_id: str):
    r = db.execute("SELECT original_id, labels_json, properties_json FROM nodes WHERE node_id=?", (node_id,)).fetchone()
    return (r[0], json.loads(r[1]), json.loads(r[2])) if r else None


def out_edges(db, node_id: str, rel: str):
    """[(end_node_id, edge_props)] for outgoing edges of one relationship type."""
    return [(e, json.loads(p)) for e, p in db.execute(
        "SELECT end_node_id, properties_json FROM edges WHERE start_node_id=? AND relationship_type=?", (node_id, rel))]


def in_edges(db, node_id: str, rel: str):
    return [(s, json.loads(p)) for s, p in db.execute(
        "SELECT start_node_id, properties_json FROM edges WHERE end_node_id=? AND relationship_type=?", (node_id, rel))]


@lru_cache(maxsize=16)
def label_records(path: str, label: str):
    """[(original_id, props)] for nodes carrying the exact label (JSON array membership, not substring)."""
    rows = con(path).execute(
        "SELECT original_id, properties_json FROM nodes n WHERE EXISTS "
        "(SELECT 1 FROM json_each(n.labels_json) l WHERE l.value=?)", (label,)).fetchall()
    return [(o, json.loads(p)) for o, p in rows]


@lru_cache(maxsize=4)
def label_counts(path: str) -> Counter:
    c = Counter()
    for (lj,) in con(path).execute("SELECT labels_json FROM nodes"):
        c.update(json.loads(lj))
    return c


@lru_cache(maxsize=4)
def edge_stats(path: str, rel: str):
    """(edges, distinct start nodes, distinct end nodes, Counter of end-node label sets)."""
    db = con(path)
    n, s, e = db.execute("SELECT count(*), count(DISTINCT start_node_id), count(DISTINCT end_node_id) FROM edges "
                         "WHERE relationship_type=?", (rel,)).fetchone()
    by = Counter(dict(db.execute(
        "SELECT n.labels_json, count(*) FROM edges e JOIN nodes n ON n.node_id=e.end_node_id "
        "WHERE e.relationship_type=? GROUP BY 1", (rel,)).fetchall()))
    return n, s, e, by


@lru_cache(maxsize=4)
def building_by_address(path: str, address: str):
    """Building original_ids whose CityGML katuosoite equals the address (case-insensitive).

    Some stored addresses carry U+FFFD in place of a non-ASCII letter (source mojibake); it matches any one letter.
    """
    a = address.strip().lower()
    out = []
    for o, p in label_records(path, "Building"):
        k = str(p.get("katuosoite", "")).strip().lower()
        if k == a or ("�" in k and re.fullmatch(re.escape(k).replace("�", "."), a)):
            out.append(o)
    return out


def other_tags(p: dict) -> dict:
    try:
        return json.loads(p.get("other_tags") or "{}")
    except ValueError:
        return {}


def osm_tags(p: dict) -> dict:
    """OSM key -> value from osm_* properties plus the nested other_tags JSON document."""
    t = {k[4:]: v for k, v in p.items() if k.startswith("osm_") and k not in ("osm_id", "osm_type", "osm_kind")}
    t.update(other_tags(p))
    return t


_TO_WGS = Transformer.from_crs("EPSG:3879", "EPSG:4326", always_xy=True)


def to_wgs84(x: float, y: float):
    """EPSG:3879 easting/northing (metres) -> (longitude, latitude)."""
    return _TO_WGS.transform(x, y)


def env_area(p: dict) -> float:
    return (p["bbox_max_x"] - p["bbox_min_x"]) * (p["bbox_max_y"] - p["bbox_min_y"])


def ring_coords(pos_list: str) -> np.ndarray:
    v = np.array([float(t) for t in pos_list.split()])
    return v.reshape(-1, 3)


def ring_vector_area(xyz: np.ndarray) -> np.ndarray:
    """Newell vector area of a closed 3D ring (its norm = planar area, |z| = horizontal projection)."""
    p = xyz[:-1] if np.allclose(xyz[0], xyz[-1]) else xyz
    p = p - p[0]
    return 0.5 * np.cross(p, np.roll(p, -1, axis=0)).sum(axis=0)


def surfaces(db, building_node: str, surface_type: str | None = None, lod: str | None = None):
    """Semantic boundary surfaces via HAS_BOUNDARY -> HAS_POLYGON -> exterior/interior rings.

    Returns dicts: original_id, props, area3d, plan, tilt (deg above horizontal), rings (count), holes.
    Interior rings (holes) are subtracted. A surface with several polygons gets an area-weighted mean tilt.
    """
    out = []
    for sn, _ in out_edges(db, building_node, "HAS_BOUNDARY"):
        sid, _, sp = node_by_id(db, sn)
        if surface_type and sp.get("surface_type") != surface_type:
            continue
        if lod and str(sp.get("lod")) != str(lod):
            continue
        a3 = plan = 0.0
        n_rings = holes = 0
        for pn, _ in out_edges(db, sn, "HAS_POLYGON"):
            ext = [ring_vector_area(ring_coords(node_by_id(db, rn)[2]["pos_list"]))
                   for rn, _ in out_edges(db, pn, "HAS_EXTERIOR_RING")]
            ints = [ring_vector_area(ring_coords(node_by_id(db, rn)[2]["pos_list"]))
                    for rn, _ in out_edges(db, pn, "HAS_INTERIOR_RING")]
            n_rings += len(ext) + len(ints)
            holes += len(ints)
            for e in ext:  # planar polygon: area = |exterior| - sum |holes|, plan = area x |cos(normal, z)|
                area = float(np.linalg.norm(e)) - sum(float(np.linalg.norm(h)) for h in ints)
                a3 += area
                plan += area * abs(e[2]) / float(np.linalg.norm(e))
        tilt = math.degrees(math.acos(min(1.0, plan / a3))) if a3 else float("nan")
        out.append(dict(original_id=sid, props=sp, area3d=a3, plan=plan, tilt=tilt, rings=n_rings, holes=holes))
    return sorted(out, key=lambda s: s["original_id"])


def guide_sentence(text: str, pattern: str):
    """(paragraph number, sentence) of the first sentence in a markdown guide matching a regex."""
    paras = [p for p in re.split(r"\n\s*\n", text) if p.strip() and not p.lstrip().startswith("#")]
    for i, para in enumerate(paras, 1):
        for s in re.split(r"(?<=[.!?])\s+(?=[A-Z\"*])", para.strip()):
            if re.search(pattern, s, re.I):
                return i, re.sub(r"\s+", " ", s).strip()
    return None, ""
