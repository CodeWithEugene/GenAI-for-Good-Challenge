"""SEPA LiDAR tile loaders and calculators: study polygons, DSM-DTM grid, point records.

Conventions follow Analysis.md: float64 DSM minus DTM on the native grid, intersection of valid
masks, pixel selected when its centre is on or inside the polygon (hole interiors excluded),
thresholds inclusive, admissible = 0 <= d <= 30 m, percentiles NumPy method="linear", points
selected on or inside the polygon (hole interiors excluded).
"""
import csv
import json
import re
from functools import lru_cache
from pathlib import Path

import laspy
import numpy as np
import rasterio
import shapely
from shapely.geometry import shape

from ..core import DATA, manifest, norm

GEOJSON, LAZ, DSM, DTM = "StudyAreas.geojson", "survey.laz", "surface.tif", "terrain.tif"
ANALYSIS, META, COSTS = "Analysis.md", "publisher_metadata.json", "AuditCosts.csv"
MARKERS = {ANALYSIS: ("DSM", "StudyAreas"), META: ("SEPA", "lidar")}


def family_sid(name, S=None):
    """Source id of a family file: from the question's sources, else the manifest (guide files)."""
    if S is not None and S.has(name):
        return S.sid(name)
    rows = [s for s, r in manifest().items() if r["Original_File"] == name]
    marks = MARKERS.get(name)
    if marks:
        rows = [s for s in rows if all(m.lower() in path(s).read_text(errors="replace").lower() for m in marks)]
    return rows[0] if rows else None


def path(sid) -> Path:
    return DATA / manifest()[sid]["File"]


# ---------- study areas ----------

@lru_cache(maxsize=None)
def studies(sid):
    """[(feature_id, name, polygon, property dict)] in file order, plus the crs member."""
    d = json.loads(path(sid).read_text(encoding="utf-8"))
    crs = d.get("crs", {}).get("properties", {}).get("name", "")
    return crs, tuple((f.get("id"), f["properties"].get("name", ""), shape(f["geometry"]), f["properties"])
                      for f in d["features"])


def _key(name):
    return re.sub(r"[\s\-_]+", " ", norm(name)).replace(" study", "").strip()


def find_studies(text, sid):
    """Studies named in text, ordered by first mention ('North quay' finds 'North quay study')."""
    t = re.sub(r"[\s\-_]+", " ", norm(text))
    hits = []
    for st in studies(sid)[1]:
        m = re.search(r"\b" + re.escape(_key(st[1])) + r"\b", t)
        if m:
            hits.append((m.start(), st))
    return [st for _, st in sorted(hits, key=lambda h: h[0])]


# ---------- rasters ----------

@lru_cache(maxsize=2)
def grid(dsm_sid, dtm_sid):
    """(diff float64 with NaN outside the valid intersection, transform, info dict)."""
    with rasterio.open(path(dsm_sid)) as a, rasterio.open(path(dtm_sid)) as b:
        assert a.transform == b.transform and a.shape == b.shape and a.crs == b.crs, "grids differ"
        s, t = a.read(1).astype("float64"), b.read(1).astype("float64")
        info = dict(crs=str(a.crs), res=a.res, shape=a.shape, bounds=tuple(a.bounds), nodata_s=a.nodata,
                    nodata_t=b.nodata, dtype=a.dtypes[0], area_or_point=a.tags().get("AREA_OR_POINT"),
                    units=a.crs.linear_units if a.crs else "")
        valid = np.ones(s.shape, bool)
        for arr, nd in ((s, a.nodata), (t, b.nodata)):
            valid &= np.isfinite(arr) & ((arr != nd) if nd is not None else True)
        info["valid_s"] = int(np.sum(s != a.nodata)) if a.nodata is not None else s.size
        info["valid_t"] = int(np.sum(t != b.nodata)) if b.nodata is not None else t.size
        info["dsm_max"], info["dtm_max"] = float(s[valid].max()), float(t[valid].max())
        d = np.where(valid, s - t, np.nan)
        return d, a.transform, info


def pixel_area(transform):
    return abs(transform.a) * abs(transform.e)


def _window(poly, transform, shp):
    """Row/col slice covering the polygon bounds (with one pixel margin)."""
    x0, y0, x1, y1 = poly.bounds
    inv = ~transform
    ca, ra = inv * (x0, y1)
    cb, rb = inv * (x1, y0)
    r0, c0 = max(int(np.floor(min(ra, rb))) - 1, 0), max(int(np.floor(min(ca, cb))) - 1, 0)
    r1, c1 = min(int(np.ceil(max(ra, rb))) + 2, shp[0]), min(int(np.ceil(max(ca, cb))) + 2, shp[1])
    return r0, r1, c0, c1


def centre_mask(poly, transform, shp):
    """Full-grid bool mask: pixel centre on or inside poly (hole interiors excluded)."""
    r0, r1, c0, c1 = _window(poly, transform, shp)
    cols, rows = np.meshgrid(np.arange(c0, c1) + 0.5, np.arange(r0, r1) + 0.5)
    xs, ys = transform * (cols, rows)
    m = np.zeros(shp, bool)
    m[r0:r1, c0:c1] = shapely.intersects_xy(poly, xs, ys)  # intersects = interior or boundary
    return m


def gdal_centre_mask(poly, transform, shp):
    """Second method: rasterio/GDAL centre-in rasterisation (all_touched=False)."""
    from rasterio.features import geometry_mask
    return geometry_mask([poly], out_shape=shp, transform=transform, invert=True, all_touched=False)


@lru_cache(maxsize=None)
def study_mask(geo_sid, fid, dsm_sid, dtm_sid, fill_holes=False):
    d, tr, _ = grid(dsm_sid, dtm_sid)
    poly = next(p for i, _, p, _ in studies(geo_sid)[1] if i == fid)
    if fill_holes:
        poly = shapely.Polygon(poly.exterior)
    return centre_mask(poly, tr, d.shape) & ~np.isnan(d)


def raster_stats(d, mask, pa, thr=6.0, lo=0.0, hi=30.0):
    v = d[mask]
    adm = v[(v >= lo) & (v <= hi)]
    n, k = v.size, int(np.sum(v >= thr))
    return dict(n=n, area=n * pa, n_thr=k, area_thr=k * pa, pct_thr=(k / n * 100) if n else float("nan"),
                mean=float(v.mean()) if n else float("nan"), max=float(v.max()) if n else float("nan"),
                min=float(v.min()) if n else float("nan"),
                p95=float(np.percentile(v, 95, method="linear")) if n else float("nan"),
                n_adm=adm.size, n_fail=n - adm.size, n_neg=int(np.sum(v < lo)), n_hi=int(np.sum(v > hi)),
                adm_mean=float(adm.mean()) if adm.size else float("nan"),
                adm_p95=float(np.percentile(adm, 95, method="linear")) if adm.size else float("nan"))


@lru_cache(maxsize=None)
def study_stats(geo_sid, fid, dsm_sid, dtm_sid, thr, fill_holes=False):
    d, tr, _ = grid(dsm_sid, dtm_sid)
    m = study_mask(geo_sid, fid, dsm_sid, dtm_sid, fill_holes)
    st = raster_stats(d, m, pixel_area(tr), thr)
    rows, cols = np.flatnonzero(m.any(1)), np.flatnonzero(m.any(0))
    st["window"] = (int(rows[0]), int(rows[-1]), int(cols[0]), int(cols[-1])) if rows.size else None
    return st


def union_thr(geo_sid, fids, dsm_sid, dtm_sid, thr):
    """(selected pixels, pixels >= thr) of the union of several study selections; each pixel once."""
    d, _, _ = grid(dsm_sid, dtm_sid)
    m = np.zeros(d.shape, bool)
    for f in fids:
        m |= study_mask(geo_sid, f, dsm_sid, dtm_sid)
    return int(m.sum()), int(np.sum(d[m] >= thr))


# ---------- points ----------

@lru_cache(maxsize=1)
def las_header(sid):
    with laspy.open(path(sid)) as r:
        h = r.header
        try:
            crs = h.parse_crs()
        except Exception:  # noqa: BLE001 - a broken CRS VLR still means no usable embedded CRS
            crs = None
        return dict(version=str(h.version), point_format=h.point_format.id, count=int(h.point_count),
                    mins=[float(v) for v in h.mins], maxs=[float(v) for v in h.maxs],
                    scales=[float(v) for v in h.scales], offsets=[float(v) for v in h.offsets],
                    creation_date=h.creation_date, software=h.generating_software.strip("\x00 "),
                    system_id=h.system_identifier.strip("\x00 "), crs=crs,
                    vlrs=[f"{v.user_id.strip(chr(0))}/{v.record_id}: {v.description.strip(chr(0))}" for v in h.vlrs],
                    by_return=[int(v) for v in h.number_of_points_by_return if v],
                    gps_encoding=int(h.global_encoding.gps_time_type))


@lru_cache(maxsize=1)
def las_points(sid):
    """Raw int32 X, Y, Z, uint8 classification, gps_time, the header scale/offset, point_source_id."""
    las = laspy.read(path(sid))
    h = las.header
    return (np.asarray(las.X), np.asarray(las.Y), np.asarray(las.Z), np.asarray(las.classification),
            np.asarray(las.gps_time), tuple(h.scales), tuple(h.offsets), np.asarray(las.point_source_id))


def class_counts(sid):
    c = las_points(sid)[3]
    k, n = np.unique(c, return_counts=True)
    return {int(a): int(b) for a, b in zip(k, n)}


def tile_point_extras(sid):
    """Distinct point_source_id values (flight lines) and gps_time range of all records."""
    P, G = las_points(sid)[7], las_points(sid)[4]
    return dict(sources=[int(v) for v in np.unique(P)], gps_min=float(G.min()), gps_max=float(G.max()))


def max_z_record(sid):
    X, Y, Z, C, _, sc, of, _ = las_points(sid)
    i = int(np.argmax(Z))
    return dict(x=X[i] * sc[0] + of[0], y=Y[i] * sc[1] + of[1], z=Z[i] * sc[2] + of[2], cls=int(C[i]),
                n_cls=int(np.sum(C == C[i])))


@lru_cache(maxsize=None)
def study_points(las_sid, geo_sid, fid):
    """(classification array, Z metres array) of point records on or inside the study polygon."""
    X, Y, Z, C, _, sc, of, _ = las_points(las_sid)
    poly = next(p for i, _, p, _ in studies(geo_sid)[1] if i == fid)
    x0, y0, x1, y1 = poly.bounds
    pre = ((X >= np.floor((x0 - of[0]) / sc[0])) & (X <= np.ceil((x1 - of[0]) / sc[0]))
           & (Y >= np.floor((y0 - of[1]) / sc[1])) & (Y <= np.ceil((y1 - of[1]) / sc[1])))
    idx = np.flatnonzero(pre)
    xs, ys = X[idx] * sc[0] + of[0], Y[idx] * sc[1] + of[1]
    keep = idx[shapely.intersects_xy(poly, xs, ys)]
    return C[keep], Z[keep] * sc[2] + of[2]


# ---------- audit costs ----------

def audit_costs(sid):
    with open(path(sid), encoding="utf-8-sig", newline="") as f:
        return [(r["feature_id"], r["study_name"], float(r["hypothetical_audit_cost_units"])) for r in csv.DictReader(f)]
