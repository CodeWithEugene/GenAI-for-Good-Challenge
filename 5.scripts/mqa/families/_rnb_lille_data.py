"""Loaders, geometry and question-text parsing for the RNB building extract (rnb_lille family).

Records.json / BuildingDetails.json are arrays of native RNB API objects joined on rnb_id;
Buildings.geojson carries the same geometry (shape) as a FeatureCollection. Geometry is WGS84
lon/lat and is projected to EPSG:2154 (Lambert-93, metres) for planar areas and distances.
"""
from __future__ import annotations

import json
import re
import unicodedata
from functools import lru_cache

from pyproj import Transformer
from shapely.geometry import Point, Polygon, shape
from shapely.ops import transform

from ..core import Sources, fmt, norm

REC, DET, GEO, COL, GUIDE = "Records.json", "BuildingDetails.json", "Buildings.geojson", "Collection.json", "SourceGuide.txt"
ID_RE = re.compile(r"\b[0-9A-Z]{12}\b")
WORDS = {"no": 0, "zero": 0, "one": 1, "a": 1, "an": 1, "single": 1, "two": 2, "three": 3, "four": 4,
         "five": 5, "six": 6, "seven": 7, "eight": 8, "nine": 9, "ten": 10}
_TO_L93 = Transformer.from_crs(4326, 2154, always_xy=True)


def _objs(data) -> list[dict]:
    """Native building objects from a plain array, a {results: [...]} wrapper or a list of pages."""
    if isinstance(data, dict):
        if "rnb_id" in data:
            return [data]
        data = data.get("results") or data.get("buildings") or data.get("pages") or list(data.values())
    out = []
    for x in data if isinstance(data, list) else []:
        if isinstance(x, dict) and "rnb_id" in x:
            out.append(x)
        elif isinstance(x, (dict, list)):
            out += _objs(x)
    return out


def l93(geom):
    return transform(_TO_L93.transform, geom)


@lru_cache(maxsize=8)
def _load(rec_path: str, det_path: str, geo_path: str) -> dict:
    recs = _objs(json.loads(open(rec_path, encoding="utf-8").read())) if rec_path else []
    dets = _objs(json.loads(open(det_path, encoding="utf-8").read())) if det_path else []
    feats = {}
    if geo_path:
        for f in json.loads(open(geo_path, encoding="utf-8").read()).get("features", []):
            fid = f.get("id") or (f.get("properties") or {}).get("rnb_id")
            feats[fid] = f
    det_by = {d["rnb_id"]: d for d in dets}
    base = recs or dets
    blds = {}
    for i, r in enumerate(base):
        d = det_by.get(r["rnb_id"], {})
        gj = (feats.get(r["rnb_id"]) or {}).get("geometry") or r.get("shape") or d.get("shape")
        g = shape(gj) if gj else None
        g93 = l93(g) if g is not None else None
        poly = g93 is not None and g93.geom_type in ("Polygon", "MultiPolygon")
        parts = (list(g93.geoms) if g93.geom_type == "MultiPolygon" else [g93]) if poly else []
        filled = sum(Polygon(p.exterior).area for p in parts)
        pt = r.get("point") or d.get("point")
        b = dict(id=r["rnb_id"], idx=i, rec=r, det=d, geom=g, g93=g93, poly=poly,
                 stype=gj["type"] if gj else None, area=g93.area if poly else None,
                 filled=filled if poly else None, holes=sum(len(p.interiors) for p in parts),
                 lonlat=tuple(pt["coordinates"][:2]) if pt else None,
                 p93=l93(Point(pt["coordinates"][:2])) if pt else None,
                 addrs=r.get("addresses") or [], ext=r.get("ext_ids") or [],
                 plots=d.get("plots") if d else None)
        blds[r["rnb_id"]] = b
    return dict(blds=blds, n_rec=len(recs), n_det=len(dets), n_feat=len(feats),
                rec_ids=[r["rnb_id"] for r in recs], det_ids=[d["rnb_id"] for d in dets], feat_ids=list(feats))


def load(S: Sources) -> dict:
    p = lambda n: str(S.path(n)) if S.has(n) else ""
    return _load(p(REC), p(DET), p(GEO))


def m2(x) -> str:
    """'12.35 m²', plus the three-decimal value when x sits on a half-cent rounding boundary.

    Source coordinates snap to a 0.1 m grid, so areas often end in exactly 5 at the third decimal.
    """
    s = f"{fmt(x)} m²"
    return s + f" ({fmt(x, 3)} m² at three decimals)" if abs(abs(x) * 100 % 1 - 0.5) < 1e-4 else s


def area_ev(K, b):
    return K.ev(GEO, f"feature id={b['id']}, geometry ({b['stype']})", f"{b['id']} footprint in EPSG:2154 = {m2(b['area'])}")


def guide_sentences(S: Sources) -> list[tuple[int, int, str]]:
    """(paragraph number, sentence number in it, sentence) triples of SourceGuide.txt."""
    try:
        paras = [p for p in re.split(r"\n\s*\n", S.text(GUIDE)) if p.strip()]
    except KeyError:  # guide absent or ambiguous in this source set
        return []
    out = []
    for i, p in enumerate(paras, 1):
        for j, s in enumerate(re.split(r"(?<=\.)\s+", p.strip()), 1):
            out.append((i, j, re.sub(r"\s+", " ", s).strip()))
    return out


def fold(s: str) -> str:
    """norm() plus accents stripped and apostrophes/hyphens as spaces, for address matching."""
    s = unicodedata.normalize("NFKD", norm(s or ""))
    s = "".join(c for c in s if not unicodedata.combining(c))
    return re.sub(r"\s+", " ", re.sub(r"['\-,]", " ", s)).strip()


def ids_in(text: str, blds: dict) -> list[str]:
    out = []
    for m in ID_RE.findall(text):
        if m in blds and m not in out:
            out.append(m)
    return out


def num(tok: str) -> float | None:
    tok = tok.strip().lower()
    if tok in WORDS:
        return WORDS[tok]
    try:
        return float(tok.replace(",", ""))
    except ValueError:
        return None


CMP = {"more than": ">", "over": ">", "above": ">", "greater than": ">", "exceeding": ">", "at least": ">=",
       "fewer than": "<", "less than": "<", "under": "<", "below": "<", "at most": "<=", "exactly": "==",
       "no more than": "<="}
CMP_RE = r"(no more than|more than|over|above|greater than|exceeding|at least|fewer than|less than|under|below|at most|exactly)"


def check(v, op, x) -> bool:
    return {">": v > x, ">=": v >= x, "<": v < x, "<=": v <= x, "==": v == x}[op]


def conditions(text: str) -> list[tuple[str, str, float]]:
    """('area'|'address'|'parcel', op, value) conditions written in the question."""
    t, out = norm(text), []
    for m in re.finditer(CMP_RE + r"\s+([\w,.]+)\s+(?:supplied\s+)?(address|parcel|plot)", t):
        v = num(m.group(2))
        if v is not None:
            out.append(("parcel" if m.group(3) in ("parcel", "plot") else "address", CMP[m.group(1)], v))
    for m in re.finditer(CMP_RE + r"\s+([\d,.]+)\s*(?:m²|m2|square met)", t):
        out.append(("area", CMP[m.group(1)], float(m.group(2).replace(",", ""))))
    return out


def euros(text: str) -> list[tuple[float, str]]:
    """(amount, unit phrase) for '€120 per building', '€40 for each of its address links'."""
    t = norm(text)
    return [(float(m.group(1).replace(",", "")), m.group(2))
            for m in re.finditer(r"(?:€|eur\s?)\s*([\d,]+(?:\.\d+)?)\s*(?:per|for each|each)\s+((?:of its |of the )?[\w ]{0,30})", t)]
