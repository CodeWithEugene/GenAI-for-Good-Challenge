"""Liverpool TPO family: file registry, cached loaders and calculators (area, references, dates).

Files use three identifier schemes: point files (tpo-trees.csv, trees.gpkg) use 'TPO527.T3',
tpo-groups.csv uses 'TPO165.A1', the GeoJSON files use '1912/A1' or '1/T6', and the order register
(trees-dataset csv) uses order numbers 'TPO453'. Geometry is EPSG:27700 in the CSV WKT columns and
the GeoPackage, EPSG:4326 in the GeoJSON files.
"""
from __future__ import annotations

import re
from datetime import date, datetime
from functools import lru_cache

import geopandas as gpd
import pandas as pd
from shapely import wkt as shp_wkt
from shapely.validation import explain_validity

from ..core import DATA, manifest

BNG = 27700
TREES_CSV, GROUPS_CSV = "tpo-trees.csv", "tpo-groups.csv"
REGISTER, TREES_GJ, ZONES_GJ, GPKG = ("trees-dataset-2026-06-23.csv", "trees-2026-06-23.geojson",
                                      "zones-2026-06-23.geojson", "trees.gpkg")
GUIDE = "SourceGuide.txt"
FILES = (TREES_CSV, GROUPS_CSV, REGISTER, TREES_GJ, ZONES_GJ, GPKG)
WKT_COL = {TREES_CSV: "wkt_geom", GROUPS_CSV: "wkt"}
# how a question may name each file without its filename
ALIASES = {
    TREES_CSV: r"tpo-trees|point csv|trees? csv|csv of (?:tree )?points",
    GROUPS_CSV: r"tpo-groups|groups? csv",
    REGISTER: r"trees-dataset|order register|register csv|orders? (?:dataset|csv)",
    TREES_GJ: r"trees-2026|trees?[\w -]*geojson|point geojson",
    ZONES_GJ: r"zones-2026|zones?[\w -]*geojson|polygon geojson",
    GPKG: r"trees\.gpkg|geopackage|gpkg",
}
REF_RE = r"\b(?:TPO\d+(?:\.[A-Z]+\d+)?|\d+/[A-Z]+\d+)\b"


def family_sid(name: str, S=None) -> str | None:
    if S is not None and S.has(name):
        return S.sid(name)
    for sid, r in manifest().items():
        if r["Original_File"] == name and "liverpool" in (r["Source_URL"] + r["Publisher"]).lower():
            return sid
    return None


def _path(sid: str):
    return DATA / manifest()[sid]["File"]


@lru_cache(maxsize=None)
def load(sid: str):
    """DataFrame (CSV, all text, empty cells as NaN) or GeoDataFrame (GeoJSON / GPKG) with a 'layer' attr."""
    name = manifest()[sid]["Original_File"]
    p = _path(sid)
    if name.endswith(".csv"):
        df = pd.read_csv(p, dtype=str, encoding="utf-8-sig")
        df.attrs["layer"] = None
        return df
    layer = gpd.list_layers(p).iloc[0]["name"] if name.endswith(".gpkg") else None
    g = gpd.read_file(p, layer=layer) if layer else gpd.read_file(p)
    g.attrs["layer"] = layer
    return g


def ref_locator(name: str, layer: str | None) -> str:
    """Where the reference field lives (the renderer prefixes the filename)."""
    if name.endswith(".gpkg"):
        return f"{layer}.reference"
    if name.endswith(".geojson"):
        return "properties.reference"
    return "reference column"


@lru_cache(maxsize=None)
def geoms_bng(sid: str):
    """GeoSeries in EPSG:27700 indexed like load(sid), and the references whose WKT failed to parse."""
    name = manifest()[sid]["Original_File"]
    df = load(sid)
    if name in WKT_COL:
        bad, out = [], []
        for ref, w in zip(df["reference"], df[WKT_COL[name]]):
            try:
                out.append(shp_wkt.loads(w))
            except Exception:  # noqa: BLE001 - malformed published WKT is reported, not repaired
                out.append(None)
                bad.append((ref, str(w)[:40]))
        return gpd.GeoSeries(out, index=df.index, crs=BNG), bad
    if isinstance(df, gpd.GeoDataFrame):
        return df.geometry.to_crs(BNG), []
    return None, []


def find_rows(sid: str, ref: str) -> pd.DataFrame:
    """Rows whose reference (or id) equals ref; an order number 'TPO123' also matches the order field."""
    df = load(sid)
    m = pd.Series(False, index=df.index)
    for c in ("reference", "id"):
        if c in df:
            m |= df[c] == ref
    if not m.any() and re.fullmatch(r"TPO\d+", ref):
        if "tree-preservation-order" in df:
            m |= df["tree-preservation-order"] == ref
        elif "reference" in df:
            m |= df["reference"].fillna("").str.startswith(ref + ".")
    return df[m]


def ref_check(sid: str) -> dict:
    """Null, duplicate and distinct counts of the reference field."""
    s = load(sid)["reference"]
    vc = s.dropna().value_counts()
    dups = vc[vc > 1]
    return {"rows": len(s), "nulls": int(s.isna().sum()), "distinct": int(s.nunique()),
            "dup_values": dups.to_dict(), "set": set(s.dropna())}


def compare_refs(sid_a: str, sid_b: str) -> dict:
    a, b = ref_check(sid_a), ref_check(sid_b)
    return {"a": a, "b": b, "only_a": sorted(a["set"] - b["set"]), "only_b": sorted(b["set"] - a["set"]),
            "common": len(a["set"] & b["set"])}


def order_of(ref) -> str | None:
    m = re.match(r"TPO\d+", str(ref))
    return m.group() if m else None


def orders_in(sid: str) -> set:
    df = load(sid)
    col = "tree-preservation-order" if "tree-preservation-order" in df else "reference"
    return {o for o in map(order_of, df[col].dropna()) if o}


def parse_date(v) -> date | None:
    if v is None or (isinstance(v, float) and pd.isna(v)) or str(v).strip() in ("", "nan", "None"):
        return None
    s = str(v).strip()
    for f in ("%Y-%m-%d", "%d/%m/%Y %H:%M:%S", "%d/%m/%Y", "%Y-%m-%dT%H:%M:%S", "%Y/%m/%d"):
        try:
            return datetime.strptime(s, f).date()
        except ValueError:
            pass
    return None


def long_date(d: date | None) -> str:
    return f"{d.day} {d:%B %Y}" if d else "null (not recorded)"


def date_cols(df) -> list[str]:
    return [c for c in df.columns if re.search(r"date", c)]


def geom_report(sid: str, idx) -> dict:
    """Area/length of one feature's published geometry in EPSG:27700, without repair."""
    gs, _ = geoms_bng(sid)
    g = gs.loc[idx] if gs is not None else None
    if g is None:
        return {"geom": None}
    out = {"geom": g, "type": g.geom_type, "valid": g.is_valid, "area": g.area, "length": g.length,
           "parts": len(getattr(g, "geoms", [g]))}
    if not g.is_valid:
        out["why"] = explain_validity(g)
        out["area_made_valid"] = g.buffer(0).area if g.area else None
    return out


def guide_lines(sid: str) -> list[str]:
    """SourceGuide.txt split into sentences (lines re-joined first)."""
    body = _path(sid).read_text(encoding="utf-8", errors="replace").strip().split("\n", 1)[-1]  # drop title line
    txt = re.sub(r"\s*\n\s*", " ", body).strip()
    return [s.strip() for s in re.split(r"(?<=[.])\s+(?=[A-Z©])", txt) if s.strip()]
