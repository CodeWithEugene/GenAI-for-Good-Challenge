"""3DBAG API pages (CityJSON 2.0 FeatureCollection of CityJSONFeatures): decoding and geometry.

Each page carries its own transform in metadata.transform; a feature's integer vertices decode as
x = i * scale + translate (EPSG:7415, RD New metres plus NAP metre heights). Geometry lives on the
BuildingPart children (LoD 1.2 / 1.3 / 2.2 Solids); the Building parent holds attributes and LoD 0.
"""
from __future__ import annotations

import json
from functools import lru_cache

import numpy as np


@lru_cache(maxsize=None)
def page(path: str) -> dict:
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def decode(pg: dict, feat: dict) -> np.ndarray:
    tr = pg["metadata"]["transform"]
    return np.asarray(feat["vertices"], dtype=float) * np.asarray(tr["scale"]) + np.asarray(tr["translate"])


def features(pages: list[tuple[str, str]]) -> list[dict]:
    """[{file, index, id, building (CityObject), parts [CityObject], types [CityObject type], verts}] in page
    order, duplicates kept."""
    out = []
    for fname, path in pages:
        pg = page(path)
        for i, ft in enumerate(pg.get("features", [])):
            objs = ft.get("CityObjects", {})
            bid = ft.get("id") or next((k for k, o in objs.items() if o.get("type") == "Building"), None)
            b = objs.get(bid, {})
            parts = [objs[c] for c in b.get("children", []) if c in objs]
            out.append({"file": fname, "index": i, "id": bid, "building": b, "parts": parts,
                        "types": [o.get("type") for o in objs.values()], "verts": decode(pg, ft)})
    return out


def distinct(feats: list[dict]) -> dict:
    """id -> first feature with that Building id; later copies are recorded under 'copies'."""
    out = {}
    for f in feats:
        if f["id"] in out:
            out[f["id"]].setdefault("copies", []).append(f)
        else:
            out[f["id"]] = dict(f)
    return out


def short(bid: str) -> str:
    return bid.rsplit(".", 1)[-1]


def solid(feat: dict, lod: str):
    """(geometry dict, part index) of the first Solid at lod among the Building's parts."""
    for pi, p in enumerate(feat["parts"]):
        for g in p.get("geometry", []):
            if g.get("lod") == lod and g.get("type") == "Solid":
                return g, pi
    return None, None


def faces(feat: dict, lod: str) -> list[dict]:
    """Faces of the exterior shell (shell 0) at lod: {rings, sem: dict, i: face index, s: semantics surface index}."""
    g, _ = solid(feat, lod)
    if g is None:
        return []
    sem = g.get("semantics", {})
    surfs, vals = sem.get("surfaces", []), (sem.get("values") or [[]])[0]
    V = feat["verts"]
    out = []
    for i, face in enumerate(g["boundaries"][0]):
        si = vals[i] if i < len(vals) else None
        out.append({"rings": [V[r] for r in face], "sem": surfs[si] if si is not None else {}, "i": i, "s": si})
    return out


def vector_area(ring: np.ndarray) -> np.ndarray:
    """Newell vector area of a closed ring (half the sum of cross products about the origin)."""
    r = ring - ring[0]
    return 0.5 * np.cross(r, np.roll(r, -1, axis=0)).sum(axis=0)


def face_area(rings: list) -> float:
    """Exterior-ring vector-area magnitude minus interior-ring magnitudes."""
    return float(np.linalg.norm(vector_area(rings[0])) - sum(np.linalg.norm(vector_area(r)) for r in rings[1:]))


def face_area_xy(rings: list) -> float:
    """Top-down (horizontal projection) area: |z component| of the vector areas."""
    return float(abs(vector_area(rings[0])[2]) - sum(abs(vector_area(r)[2]) for r in rings[1:]))


def volume(feat: dict, lod: str) -> float:
    """Divergence-theorem volume of the closed solid (all shells, all faces), fan triangles per ring."""
    g, _ = solid(feat, lod)
    if g is None:
        return float("nan")
    V, tot = feat["verts"], 0.0
    c = V.mean(axis=0)  # shift origin near the building to avoid cancellation on RD coordinates
    for si, shell in enumerate(g["boundaries"]):
        sv = 0.0
        for face in shell:
            for ring in face:
                p = V[ring] - c
                sv += float(np.einsum("ij,ij->i", np.broadcast_to(p[0], p[1:-1].shape),
                                      np.cross(p[1:-1], p[2:])).sum()) / 6.0
        tot += abs(sv) if si == 0 else -abs(sv)
    return tot


def roof_faces(feat: dict, lod: str = "2.2") -> list[dict]:
    return [f for f in faces(feat, lod) if f["sem"].get("type") == "RoofSurface"]


def footprint_area(feat: dict) -> float:
    """LoD 0 MultiSurface footprint area of the Building (first surface set)."""
    for g in feat["building"].get("geometry", []):
        if g.get("lod") == "0":
            V = feat["verts"]
            return sum(face_area_xy([V[r] for r in s]) for s in g["boundaries"])
    return float("nan")
