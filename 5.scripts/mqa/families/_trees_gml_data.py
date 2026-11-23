"""Readers for the Berlin tree-register WFS exports (trees_gml family).

Native layers: anlagenbaeume (park trees) and strassenbaeume (street trees), each as GML 3.2,
GeoJSON and GeoPackage, plus XSD schemas, WFS capabilities and the publisher CSW record.
A missing GML property element (minOccurs=0) or xsi:nil means null; values are typed by the XSD.
"""
from __future__ import annotations

import json
import math
import re
import sqlite3
from functools import lru_cache
from pathlib import Path

from lxml import etree
from pyproj import CRS, Transformer

LAYERS = ("anlagenbaeume", "strassenbaeume")
LABEL = {"anlagenbaeume": "park (Anlagenbäume)", "strassenbaeume": "street (Straßenbäume)"}
NS = {"gml": "http://www.opengis.net/gml/3.2", "wfs": "http://www.opengis.net/wfs/2.0",
      "xsd": "http://www.w3.org/2001/XMLSchema", "gmd": "http://www.isotc211.org/2005/gmd",
      "gco": "http://www.isotc211.org/2005/gco", "ows": "http://www.opengis.net/ows/1.1"}
XSI_NIL = "{http://www.w3.org/2001/XMLSchema-instance}nil"


def fname(layer: str, ext: str) -> str:
    return f"{layer}.{ext}"


@lru_cache(maxsize=None)
def xsd_fields(path: Path) -> dict:
    """{field: (xsd type, documentation, nillable, minOccurs)} in schema order."""
    out = {}
    for el in etree.parse(str(path)).iterfind(".//xsd:element[@name]", NS):
        doc = el.findtext(".//xsd:documentation", namespaces=NS)
        if el.get("type", "").startswith("baumbestand:"):
            continue
        out[el.get("name")] = (el.get("type"), (doc or "").strip(), el.get("nillable"), el.get("minOccurs"))
    return out


def _cast(v: str | None, typ: str):
    if v is None:
        return None
    if typ in ("xsd:double", "xsd:decimal", "xsd:float"):
        return float(v)
    if typ in ("xsd:int", "xsd:integer", "xsd:long", "xsd:short"):
        return int(v)
    return v


def _axis_swap(srs: str | None) -> bool:
    """True when the CRS's first axis is northing/latitude (GML pos then lists N before E)."""
    m = re.search(r"EPSG(?:/0/|::?)(\d+)", srs or "")
    if not m:
        return False
    return CRS.from_epsg(int(m.group(1))).axis_info[0].direction.lower() in ("north", "south")


@lru_cache(maxsize=None)
def read_gml(path: Path, xsd: Path | None = None) -> dict:
    """{'records': [...], 'attrs': root attributes, 'srs': srsName, 'envelope': (lo, hi)} with x = easting."""
    types = {k: v[0] for k, v in xsd_fields(xsd).items()} if xsd else {}
    root = etree.parse(str(path)).getroot()
    recs, srs = [], None
    for member in root.iterfind("wfs:member", NS):
        feat = member[0]
        layer = etree.QName(feat).localname
        d = {"layer": layer, "gml_id": feat.get(f"{{{NS['gml']}}}id")}
        for c in feat:
            n = etree.QName(c).localname
            if n == "boundedBy":
                continue
            pos = c.find(".//gml:pos", NS)
            if pos is not None:
                srs = c.find(".//gml:Point", NS).get("srsName")
                a, b = map(float, pos.text.split()[:2])
                d["x"], d["y"] = (b, a) if _axis_swap(srs) else (a, b)
                continue
            d[n] = None if c.get(XSI_NIL) == "true" else _cast(c.text, types.get(n, "xsd:string"))
        for n, typ in types.items():
            if not typ.startswith("gml:"):
                d.setdefault(n, None)
        recs.append(d)
    env = root.find("wfs:boundedBy/gml:Envelope", NS)
    lo = hi = None
    if env is not None:
        lo = tuple(map(float, env.findtext("gml:lowerCorner", namespaces=NS).split()))
        hi = tuple(map(float, env.findtext("gml:upperCorner", namespaces=NS).split()))
    return {"records": recs, "attrs": dict(root.attrib), "srs": srs, "envelope": (lo, hi)}


@lru_cache(maxsize=None)
def read_geojson(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


@lru_cache(maxsize=None)
def read_gpkg(path: Path) -> dict:
    """{'table', 'rows' (dicts in fid order, geometry dropped), 'contents', 'srs', 'columns'}."""
    con = sqlite3.connect(f"file:{path}?mode=ro", uri=True)
    con.row_factory = sqlite3.Row
    try:
        contents = dict(con.execute("select * from gpkg_contents where data_type='features'").fetchone())
        geom = con.execute("select column_name, srs_id from gpkg_geometry_columns where table_name=?",
                           (contents["table_name"],)).fetchone()
        srs = dict(con.execute("select * from gpkg_spatial_ref_sys where srs_id=?", (geom["srs_id"],)).fetchone())
        cols = [tuple(r)[1:3] for r in con.execute(f'pragma table_info("{contents["table_name"]}")')]
        rows = [{k: r[k] for k in r.keys() if k != geom["column_name"]}
                for r in con.execute(f'select * from "{contents["table_name"]}" order by fid')]
    finally:
        con.close()
    return {"table": contents["table_name"], "rows": rows, "contents": contents, "srs": srs, "columns": cols}


def layer_records(S, layer: str) -> list[dict]:
    """Native records of one layer: GML first, then GeoJSON, then GeoPackage."""
    if S.has(fname(layer, "gml")):
        xsd = S.path(fname(layer, "schema.xsd")) if S.has(fname(layer, "schema.xsd")) else None
        return read_gml(S.path(fname(layer, "gml")), xsd)["records"]
    if S.has(fname(layer, "geojson")):
        return [dict(f["properties"], layer=layer, x=f["geometry"]["coordinates"][0], y=f["geometry"]["coordinates"][1])
                for f in read_geojson(S.path(fname(layer, "geojson")))["features"]]
    return []


def all_records(S) -> list[dict]:
    return [r for lay in LAYERS for r in layer_records(S, lay)]


def by_gisid(S) -> dict:
    return {r["gisid"]: r for r in all_records(S)}


def year(v) -> int | None:
    try:
        return int(str(v).strip())
    except (TypeError, ValueError):
        return None


def formats_summary(S, layer: str) -> dict:
    """Per-format count, gisid set, timestamp and CRS declaration for one layer."""
    out = {}
    if S.has(fname(layer, "gml")):
        g = read_gml(S.path(fname(layer, "gml")))
        out["GML"] = {"n": len(g["records"]), "ids": {r["gisid"] for r in g["records"]},
                      "time": g["attrs"].get("timeStamp"), "crs": g["srs"],
                      "matched": g["attrs"].get("numberMatched"), "returned": g["attrs"].get("numberReturned")}
    if S.has(fname(layer, "geojson")):
        j = read_geojson(S.path(fname(layer, "geojson")))
        out["GeoJSON"] = {"n": len(j["features"]), "ids": {f["properties"]["gisid"] for f in j["features"]},
                          "time": j.get("timeStamp"), "crs": (j.get("crs") or {}).get("properties", {}).get("name"),
                          "matched": j.get("numberMatched"), "returned": j.get("numberReturned")}
    if S.has(fname(layer, "gpkg")):
        p = read_gpkg(S.path(fname(layer, "gpkg")))
        out["GeoPackage"] = {"n": len(p["rows"]), "ids": {r["gisid"] for r in p["rows"]},
                             "time": p["contents"].get("last_change"),
                             "crs": f"{p['srs']['organization']}:{p['srs']['organization_coordsys_id']}",
                             "fids": [r["fid"] for r in p["rows"]], "gpkg_rows": p["rows"]}
    return out


def native_srs(S) -> str | None:
    """CRS declaration of the first available native layer file."""
    for lay in LAYERS:
        if S.has(fname(lay, "gml")):
            return read_gml(S.path(fname(lay, "gml")))["srs"]
        if S.has(fname(lay, "geojson")):
            return (read_geojson(S.path(fname(lay, "geojson"))).get("crs") or {}).get("properties", {}).get("name")
        if S.has(fname(lay, "gpkg")):
            s = read_gpkg(S.path(fname(lay, "gpkg")))["srs"]
            return f"EPSG:{s['organization_coordsys_id']}"
    return None


def crs_name(epsg: int | None) -> str:
    return CRS.from_epsg(epsg).name if epsg else "unknown CRS"


def to_lonlat(x: float, y: float, epsg: int) -> tuple[float, float]:
    return Transformer.from_crs(epsg, 4326, always_xy=True).transform(x, y)


def epsg_of(srs: str | None) -> int | None:
    m = re.search(r"EPSG(?:/0/|::?)(\d+)", srs or "")
    return int(m.group(1)) if m else None


def lens_area(r1: float, r2: float, d: float) -> float:
    """Intersection area of two circles (radii r1, r2, centre distance d)."""
    if d >= r1 + r2:
        return 0.0
    if d <= abs(r1 - r2):
        return math.pi * min(r1, r2) ** 2
    a1 = r1 * r1 * math.acos((d * d + r1 * r1 - r2 * r2) / (2 * d * r1))
    a2 = r2 * r2 * math.acos((d * d + r2 * r2 - r1 * r1) / (2 * d * r2))
    k = 0.5 * math.sqrt((-d + r1 + r2) * (d + r1 - r2) * (d - r1 + r2) * (d + r1 + r2))
    return a1 + a2 - k


# ---- evidence helpers -------------------------------------------------------------------------

def src_file(S, layer: str) -> str:
    for ext in ("gml", "geojson", "gpkg"):
        if S.has(fname(layer, ext)):
            return fname(layer, ext)
    raise KeyError(layer)


def ev_rec(S, R, r: dict, fields: str, claim: str) -> str:
    f = src_file(S, r["layer"])
    loc = (f"wfs:member gml:id={r.get('gml_id') or r['layer'] + '.' + r['gisid']}, {fields}"
           if f.endswith(".gml") else f"feature gisid={r['gisid']}, {fields}")
    return R.ev(S.sid(f), loc, claim)


def ev_layer(S, R, layer: str, fields: str, claim: str) -> str:
    f = src_file(S, layer)
    n = len(layer_records(S, layer))
    unit = "wfs:member features" if f.endswith(".gml") else "features"
    return R.ev(S.sid(f), f"all {n} {unit}, {fields}", claim)


def ev_xsd(S, R, layer: str, field: str, claim: str) -> str | None:
    f = fname(layer, "schema.xsd")
    if not S.has(f):
        return None
    return R.ev(S.sid(f), f"xsd:element name={field}, xsd:documentation", claim)


def xsd_doc(S, layer: str, field: str) -> str:
    f = fname(layer, "schema.xsd")
    return xsd_fields(S.path(f)).get(field, ("", ""))[1] if S.has(f) else ""


def ev_xsd_sequence(S, R, layer: str, absent: str, what: str) -> str | None:
    """Evidence for 'the feature type has no <what> field': None when a field name or annotation matches absent."""
    f = fname(layer, "schema.xsd")
    if not S.has(f):
        return None
    fields = xsd_fields(S.path(f))
    if any(re.search(absent, f"{k} {v[1]}", re.I) for k, v in fields.items()):
        return None
    ct = etree.parse(str(S.path(f))).find(".//xsd:complexType[@name]", NS).get("name")
    return R.ev(S.sid(f), f"xsd:complexType name={ct}, xsd:sequence, all {len(fields)} xsd:element children",
                f"{len(fields)} elements ({', '.join(fields)}); none is a {what} field")


def guide(S, R, pattern: str, claim: str | None = None) -> tuple[str, str] | None:
    """(sentence, tag) of the first SourceGuide.txt sentence matching pattern."""
    if not S.has("SourceGuide.txt"):
        return None
    paras = [p for p in re.split(r"\n\s*\n", S.text("SourceGuide.txt")) if p.strip()]
    for i, p in enumerate(paras, 1):
        for s in re.split(r"(?<=[.])\s+(?=[A-Z])", p.strip()):
            if re.search(pattern, s, re.I):
                tag = R.ev(S.sid("SourceGuide.txt"), f"paragraph {i}", claim or s.strip())
                return s.strip(), tag
    return None


@lru_cache(maxsize=None)
def csw_facts(path: Path) -> dict:
    t = etree.parse(str(path))
    texts = lambda xp: [e.text.strip() for e in t.iterfind(xp, NS) if e.text and e.text.strip()]  # noqa: E731
    return {"abstract": (texts(".//gmd:abstract/gco:CharacterString") or [""])[0],
            "title": (texts(".//gmd:citation//gmd:title/gco:CharacterString") or [""])[0],
            "use": texts(".//gmd:useConstraints/../gmd:otherConstraints/gco:CharacterString"),
            "crs": texts(".//gmd:referenceSystemInfo//gmd:code/gco:CharacterString"),
            "lineage": (texts(".//gmd:lineage//gmd:statement/gco:CharacterString") or [""])[0]}


@lru_cache(maxsize=None)
def capabilities_facts(path: Path) -> dict:
    t = etree.parse(str(path))
    ft = {}
    for f in t.iterfind(".//wfs:FeatureType", NS):
        name = f.findtext("wfs:Name", namespaces=NS)
        ft[name] = {"title": f.findtext("wfs:Title", namespaces=NS), "abstract": f.findtext("wfs:Abstract", namespaces=NS),
                    "default_crs": f.findtext("wfs:DefaultCRS", namespaces=NS),
                    "other_crs": [e.text for e in f.iterfind("wfs:OtherCRS", NS)]}
    return {"fees": t.findtext(".//ows:ServiceIdentification/ows:Fees", namespaces=NS) or "",
            "abstract": t.findtext(".//ows:ServiceIdentification/ows:Abstract", namespaces=NS) or "",
            "feature_types": ft}
