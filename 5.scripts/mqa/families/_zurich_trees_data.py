"""Loaders and small helpers for the zurich_trees family (cached; files are read once per process)."""
from __future__ import annotations

import json
import re
from functools import lru_cache

import geopandas as gpd
import numpy as np
import shapely
from pyproj import Transformer

from ..core import DATA, Sources, manifest, norm

REG, INV = "register.geojson", "inventory.geojson"
CROWN, POS, PARTS = "crown-drawing-view.geojson", "position-symbol-view.geojson", "tree-parts-view.geojson"
COUNT_XML, REG_META, INV_META, GUIDE = "tree-parts-count.xml", "register-metadata.json", "inventory-metadata.json", "ReadingGuide.txt"
FAMILY_FILES = (REG, INV, CROWN, POS, PARTS, COUNT_XML, REG_META, INV_META)
LV95 = 2056


def src(S: Sources, name: str):
    """(source_id, path) for a family file; falls back to the manifest when the question does not list it."""
    if S.has(name):
        return S.sid(name), S.path(name)
    rows = [r for r in manifest().values() if r["Original_File"] == name]
    if len(rows) > 1:  # ReadingGuide.txt exists in several families: take the one about Zürich trees
        rows = [r for r in rows if (DATA / r["File"]).stat().st_size < 20000
                and "Zürich" in (DATA / r["File"]).read_text(errors="replace")]
    return (rows[0]["Source_ID"], DATA / rows[0]["File"]) if rows else (None, None)


@lru_cache(maxsize=None)
def _read(path: str) -> gpd.GeoDataFrame:
    return gpd.read_file(path, engine="pyogrio")


def layer(S: Sources, name: str) -> gpd.GeoDataFrame:
    return _read(str(src(S, name)[1]))


@lru_cache(maxsize=None)
def _lv95(path: str) -> gpd.GeoDataFrame:
    """Layer transformed EPSG:4326 -> EPSG:2056 with x/y (lon/lat) axis order; geometry otherwise unchanged."""
    g = _read(path)
    return g.to_crs(LV95) if g.crs and g.crs.to_epsg() != LV95 else g


def layer_lv95(S: Sources, name: str) -> gpd.GeoDataFrame:
    return _lv95(str(src(S, name)[1]))


@lru_cache(maxsize=None)
def _json(path: str) -> dict:
    return json.loads(open(path, encoding="utf-8").read())


def meta(S: Sources, name: str) -> dict:
    return _json(str(src(S, name)[1])).get("result", {})


def raw_bbox(S: Sources, name: str):
    return _json(str(src(S, name)[1])).get("bbox")


def guide_text(S: Sources) -> str:
    p = src(S, GUIDE)[1]
    return p.read_text(encoding="utf-8", errors="replace") if p else ""


def sentence(text: str, *keywords: str) -> str | None:
    """First sentence of text that contains every keyword (case-insensitive regexes)."""
    text = re.sub(r"[*\\]", "", text or "")
    for s in re.split(r"(?<=[.!?])(?<!excl\.)(?<!inkl\.)(?<!\bca\.)(?<!\bz\.B\.)(?<!str\.)\s+|\n+", text):
        if s.strip() and all(re.search(k, s, re.I) for k in keywords):
            return s.strip()
    return None


def meta_sentence(S: Sources, name: str, *keywords: str, fields=("notes", "sszBemerkungen")):
    """(field, sentence) from a catalogue JSON's text fields."""
    m = meta(S, name)
    for f in fields:
        s = sentence(m.get(f, ""), *keywords)
        if s:
            return f, s
    return None, None


def xml_attrs(S: Sources) -> dict:
    p = src(S, COUNT_XML)[1]
    if not p:
        return {}
    txt = p.read_text(encoding="utf-8", errors="replace")
    out = dict(re.findall(r'\b(numberOfFeatures|numberMatched|timeStamp)="([^"]*)"', txt))
    m = re.search(r"TYPENAME=([\w]+)", txt)
    if m:
        out["typename"] = m.group(1)
    return out


def z_span(geom) -> tuple[float, float]:
    z = shapely.get_coordinates(geom, include_z=True)[:, 2]
    return float(np.nanmin(z)), float(np.nanmax(z))


def tree_ids(q_text: str) -> list[str]:
    """Tree numbers named in a question (WD-10651, BK_WD-10651, TLM3D_EB-127133, nn-1851), in order."""
    out = []
    for m in re.finditer(r"\b(?:BK_|TLM3D_)?[A-Za-z]{2}-\d+\b", q_text):
        if m.group() not in out:
            out.append(m.group())
    return out


def values_in_text(series, q_text: str) -> list[str]:
    """Distinct values of a column that occur verbatim in the question, longest first."""
    t = norm(q_text)
    vals = {v for v in series.dropna().unique() if isinstance(v, str) and len(v) > 3 and norm(v) in t
            and re.search(r"(?<!\w)" + re.escape(norm(v)) + r"(?!\w)", t)}
    return sorted(vals, key=len, reverse=True)


def year_threshold(q_text: str):
    m = re.search(r"\b(1[89]\d\d|20\d\d)\s+or\s+(?:later|after|newer)|(?:since|from)\s+(1[89]\d\d|20\d\d)", q_text)
    return int(m.group(1) or m.group(2)) if m else None


def radius_m(q_text: str):
    m = re.search(r"(\d+(?:\.\d+)?)\s*(?:m|metres|meters)\b", norm(q_text))
    return float(m.group(1)) if m else None


def lv95_point(lon: float, lat: float) -> tuple[float, float]:
    return Transformer.from_crs(4326, LV95, always_xy=True).transform(lon, lat)


def namespace(ids):
    """Inventory ID namespace: text before the first underscore (BK, TLM3D)."""
    return ids.str.extract(r"^([A-Za-z0-9]+)_")[0]


INTERVAL_EN = {"woechentlich": "weekly", "jaehrlich": "yearly", "monatlich": "monthly", "taeglich": "daily"}


def interval_en(m: dict) -> str:
    """Catalogue updateInterval translated to English where the German term is known."""
    return ", ".join(INTERVAL_EN.get(v, v) for v in m.get("updateInterval", []))


def yn(q_text: str) -> bool:
    """True when the question contains a yes/no clause (a sentence or clause opening with an auxiliary verb)."""
    return bool(re.search(r"(^|[.?!:;]\s+|,\s*(?:and\s+)?|\band\s+)(are|is|should|can|could|would|does|do|did|have|has|"
                          r"will|was|were)\b", q_text.strip(), re.I))


def no(q_text: str) -> str:
    """'No. ' prefix only for yes/no questions."""
    return "No. " if yn(q_text) else ""


def stamp(s: str) -> str:
    """'202212151503' -> '2022-12-15 15:03'; '20221212' -> '2022-12-12'."""
    s = str(s)
    out = f"{s[:4]}-{s[4:6]}-{s[6:8]}"
    return out + (f" {s[8:10]}:{s[10:12]}" if len(s) >= 12 else "")


def quote_meta(S, R, name, gloss, *keywords, fields=("notes", "sszBemerkungen")) -> str | None:
    """Note an English gloss plus the original German catalogue sentence; returns the sentence."""
    field, s = meta_sentence(S, name, *keywords, fields=fields)
    if not s:
        return None
    words = " ".join(s.split()[:6])
    tag = R.ev(src(S, name)[0], f"result.{field}, sentence '{words} ...'", gloss[:88])
    R.note(f"{gloss} ({name}, {field}: \"{s}\") [{tag}]")
    return s


def quote_guide(S, R, gloss, *keywords) -> str | None:
    txt = guide_text(S)
    s = sentence(txt, *keywords)
    if not s:
        return None
    para = next((i + 1 for i, p in enumerate(re.split(r"\n\s*\n", txt)) if s in p), 1)
    words = " ".join(s.split()[:6])
    tag = R.ev(src(S, GUIDE)[0], f"paragraph {para}, sentence '{words} ...'", gloss[:88])
    R.note(f"{gloss} ({GUIDE}: \"{s}\") [{tag}]")
    return s


def inputs_years(S) -> dict:
    """Input Datenstand years named in the inventory catalogue's Datengrundlage section."""
    txt = meta(S, INV_META).get("sszBemerkungen", "")
    out = {}
    for key, pat in (("Baumkataster (GSZ tree register)", r"-\s*Baumkataster[^\n]*?Datenstand (\d{4})"),
                     ("swissTLM3D landscape model (swisstopo)", r"swissTLM3D[^\n]*?Datenstand (\d{4})"),
                     ("LiDAR tree heights (Kanton Zürich)", r"LIDAR[^\n]*?Datenstand (\d{4})")):
        m = re.search(pat, txt)
        if m:
            out[key] = int(m.group(1))
    return out
