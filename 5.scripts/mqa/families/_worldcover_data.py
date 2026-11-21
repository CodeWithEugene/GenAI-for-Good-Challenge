"""ESA WorldCover readers: raster metadata, boundary features, geodesic cell areas, class tabulations.

Convention (ReadingGuide.md, numerical convention): native cells whose centre lies in the boundary
(rasterio geometry_mask, all_touched=False), nodata 0 excluded, area = sum of WGS84 geodesic cell areas.
A cell's geodesic area depends only on its row (latitude), so tabulations are kept per row.
"""
from __future__ import annotations

import json
import math
import re
from functools import lru_cache
from pathlib import Path

import numpy as np
import rasterio
import shapely
from pyproj import Geod
from rasterio.features import geometry_mask
from shapely.geometry import box, shape

from ..core import DATA, manifest

GEOD = Geod(ellps="WGS84")
ALIASES = {"durban": "ethekwini"}  # common English name for the eThekwini metro


def wc_sids(source_ids) -> list[str]:
    """Source ids of WorldCover rasters (by manifest publisher), so renamed crops still match."""
    m = manifest()
    return [s for s in source_ids if s in m and m[s]["Original_File"].lower().endswith(".tif")
            and "worldcover" in m[s]["Publisher"].lower()]


@lru_cache(maxsize=None)
def raster_meta(path: str) -> dict:
    with rasterio.open(path) as d:
        tags = d.tags()
        legend = {int(c): n.strip() for c, n in re.findall(r"(\d+)\s+([^\n]+)", tags.get("legend", ""))}
        return {"tags": tags, "legend": legend, "bounds": tuple(d.bounds), "transform": d.transform,
                "shape": (d.height, d.width), "count": d.count, "nodata": d.nodata, "crs": d.crs.to_string(),
                "year": int(tags.get("time_start", "0000")[:4] or 0),
                "version": tags.get("product_version", ""), "tile": tags.get("product_tile", "")}


@lru_cache(maxsize=None)
def features(path: str) -> list[dict]:
    g = json.loads(Path(path).read_text(encoding="utf-8"))
    out = []
    for i, f in enumerate(g["features"]):
        geom = shape(f["geometry"])
        out.append({"i": i, "name": f["properties"].get("shapeName", f"feature {i}"), "props": f["properties"],
                    "geojson": f["geometry"], "geom": geom, "area": geod_area(geom)})
    return out


def geod_area(geom) -> float:
    """WGS84 geodesic area in m²; densified so straight lon/lat edges (tile edges) follow parallels."""
    return abs(GEOD.geometry_area_perimeter(shapely.segmentize(geom, 1e-4))[0])


def feature_for(raster_path: str, gj_path: str) -> dict:
    """The boundary feature that overlaps a raster window most."""
    rb = box(*raster_meta(raster_path)["bounds"])
    return max(features(gj_path), key=lambda f: f["geom"].intersection(rb).area)


def find_feature(gj_path: str, text: str) -> list[dict]:
    t = text.lower()
    for a, b in ALIASES.items():
        t = t.replace(a, b)
    out = []
    for f in features(gj_path):
        words = [w for w in re.findall(r"[a-z]+", f["name"].lower()) if w not in ("city", "of", "the", "municipality")]
        if words and all(w in t for w in words):
            out.append(f)
    return out


@lru_cache(maxsize=None)
def row_areas(path: str) -> np.ndarray:
    """Geodesic area (m²) of one cell in each raster row (pyproj.Geod on the 4 cell corners)."""
    tr, (h, _) = raster_meta(path)["transform"], raster_meta(path)["shape"]
    l, r = tr.c, tr.c + tr.a
    out = np.empty(h)
    for i in range(h):
        top, bot = tr.f + i * tr.e, tr.f + (i + 1) * tr.e
        out[i] = abs(GEOD.polygon_area_perimeter([l, r, r, l], [top, top, bot, bot])[0])
    return out


def row_areas_zone(path: str) -> np.ndarray:
    """Independent check: exact ellipsoidal area between two parallels (authalic latitude formula)."""
    tr, (h, _) = raster_meta(path)["transform"], raster_meta(path)["shape"]
    a, f = 6378137.0, 1 / 298.257223563
    e2 = f * (2 - f)
    e = math.sqrt(e2)

    def q(phi):
        s = math.sin(phi)
        return (1 - e2) * (s / (1 - e2 * s * s) - math.log((1 - e * s) / (1 + e * s)) / (2 * e))
    lat = np.radians(tr.f + np.arange(h + 1) * tr.e)
    qs = np.array([q(p) for p in lat])
    return np.abs(a * a / 2 * (qs[:-1] - qs[1:]) * math.radians(tr.a))


@lru_cache(maxsize=4)
def _read(path: str) -> np.ndarray:
    with rasterio.open(path) as d:
        return d.read(1)


@lru_cache(maxsize=None)
def _mask(raster_path: str, gj_path: str, fi: int) -> np.ndarray:
    m = raster_meta(raster_path)
    return ~geometry_mask([features(gj_path)[fi]["geojson"]], out_shape=m["shape"], transform=m["transform"],
                          all_touched=False)


def _per_row(h: int, k: int, chunks) -> np.ndarray:
    """Accumulate (row, bin) counts from (row0, bins_2d, mask_2d) chunks, kept small for memory."""
    out = np.zeros(h * k, np.int64)
    for r0, bins, sel in chunks:
        rows = np.arange(r0, r0 + bins.shape[0], dtype=np.int64)[:, None] * k
        idx = (rows + bins) if sel is None else (rows + bins)[sel]
        out += np.bincount(idx.ravel(), minlength=h * k)
    return out.reshape(h, k)


def _sum(per_row: np.ndarray, ra: np.ndarray):
    return per_row.sum(0), (per_row * ra[:, None]).sum(0)


@lru_cache(maxsize=None)
def tab(raster_path: str, gj_path: str, fi: int) -> dict:
    """{'in': {code: (cells, m²)}, 'rect': {...}} for cells inside feature fi and for the whole window."""
    arr, ra, m = _read(raster_path), row_areas(raster_path), _mask(raster_path, gj_path, fi)
    h, step = arr.shape[0], 1024
    out = {}
    for key, use_mask in (("in", True), ("rect", False)):
        chunks = ((r, arr[r:r + step].astype(np.int64), m[r:r + step] if use_mask else None) for r in range(0, h, step))
        cells, area = _sum(_per_row(h, 256, chunks), ra)
        out[key] = {int(c): (int(cells[c]), float(area[c])) for c in np.nonzero(cells)[0]}
    return out


@lru_cache(maxsize=None)
def xtab(path_a: str, path_b: str, gj_path: str, fi: int) -> dict:
    """{(code_a, code_b): (cells, m²)} over cells inside fi that are valid (non-nodata) in both editions."""
    ma, mb = raster_meta(path_a), raster_meta(path_b)
    if ma["transform"] != mb["transform"] or ma["shape"] != mb["shape"]:
        raise ValueError("rasters are not on the same grid")
    a, b, ra, m = _read(path_a), _read(path_b), row_areas(path_a), _mask(path_a, gj_path, fi)
    nd_a, nd_b = int(ma["nodata"] or 0), int(mb["nodata"] or 0)
    codes = sorted(set(ma["legend"]) | set(mb["legend"]) | {nd_a, nd_b})
    lut = np.zeros(256, np.int64)
    lut[codes] = np.arange(len(codes))
    k, h, step = len(codes), a.shape[0], 1024
    chunks = ((r, lut[a[r:r + step]] * k + lut[b[r:r + step]],
               m[r:r + step] & (a[r:r + step] != nd_a) & (b[r:r + step] != nd_b)) for r in range(0, h, step))
    cells, area = _sum(_per_row(h, k * k, chunks), ra)
    return {(codes[i // k], codes[i % k]): (int(cells[i]), float(area[i])) for i in np.nonzero(cells)[0]}


def coverage(raster_path: str, feat: dict) -> dict:
    """Vector check: share of the boundary's geodesic area inside the raster window."""
    inter = feat["geom"].intersection(box(*raster_meta(raster_path)["bounds"]))
    a_in = geod_area(inter) if not inter.is_empty else 0.0
    rest = feat["geom"].difference(box(*raster_meta(raster_path)["bounds"]))
    return {"inside": a_in, "total": feat["area"], "pct": a_in / feat["area"] * 100, "rest": rest}


def tile_name(lon: float, lat: float) -> str:
    """3x3-degree tile containing a point, named by its southwest corner (ProductNotes section 1)."""
    lo, la = math.floor(lon / 3) * 3, math.floor(lat / 3) * 3
    return f"{'S' if la < 0 else 'N'}{abs(la):02d}{'W' if lo < 0 else 'E'}{abs(lo):03d}"


# ---------- organiser documents: quote sentences with a section locator ----------

@lru_cache(maxsize=None)
def doc_sentences(path: str) -> list[tuple[str, str]]:
    """[(locator, sentence)] for a text guide. Numbered headings give 'section N'; else 'paragraph N'."""
    text = Path(path).read_text(encoding="utf-8", errors="replace")
    out, section, para = [], None, 0
    for block in re.split(r"\n\s*\n", text):
        lines = [ln.strip() for ln in block.strip().splitlines() if ln.strip()]
        if not lines:
            continue
        head = re.match(r"^(\d+)\.\s+(.+)$", lines[0])
        if head:
            section, lines = f"section {head.group(1)} ({head.group(2)})", lines[1:]
        para += 1
        loc = section or f"paragraph {para}"
        body = " ".join(lines)
        for s in re.split(r"(?<=[.;])\s+(?=[A-Z©])", body):
            if s:
                out.append((loc, s.strip()))
    return out


def quote(path: str, pattern: str, limit: int = 2) -> list[tuple[str, str]]:
    return [(loc, s) for loc, s in doc_sentences(path) if re.search(pattern, s, re.I)][:limit]


def data_path(sid: str) -> str:
    return str(DATA / manifest()[sid]["File"])
