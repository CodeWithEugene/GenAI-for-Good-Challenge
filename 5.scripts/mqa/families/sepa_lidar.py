"""SEPA Outer Hebrides 2019 LiDAR tile (Test family): survey.laz, surface.tif (DSM), terrain.tif (DTM),
StudyAreas.geojson (organiser study polygons), publisher_metadata.json, Analysis.md, AuditCosts.csv.

Routes by question wording: study-area raster statistics (threshold area/share, means, p95, maxima,
admissibility, holes, polygon vs support area, unions, ranking), point selections by class, the
two-area audit optimisation, and tile-level header / class / density / date / pixel questions.
"""
import json
import re

import numpy as np

from ..core import Question, Sources, fmt, has
from . import _sepa_lidar_data as D
from ._sepa_lidar_study import (Ctx, do_areas, do_audit, do_hole, do_max, do_mean, do_p95, do_points, do_rank,
                                do_threshold, do_union)

# survey.laz is lowercase here (another family ships Survey.laz); StudyAreas.geojson is unique to this packet
OWN = (D.GEOJSON, D.LAZ, D.DSM, D.DTM)


def match(q: Question) -> bool:
    S = Sources(q.source_ids)
    return any(S.has(f) for f in OWN)


def _meta(c):
    sid = c.sid[D.META]
    return (sid, json.loads(D.path(sid).read_text(encoding="utf-8"))["result"]) if sid else (None, {})


def _notes_sentence(c, pattern):
    sid, meta = _meta(c)
    sent = next((s.strip() for s in re.split(r"(?<=\.)\s+", meta.get("notes", "")) if re.search(pattern, s, re.I)), None)
    return sid, sent


# ---------- tile topics ----------

def do_negative(c):
    d, _, info = c.grid()
    v = d[~np.isnan(d)]
    neg = int(np.sum(v < 0))
    tag = c.R.ev(c.sid[D.DSM], "band 1, full 4000x4000 grid, minus terrain.tif band 1", f"{neg:,} of {v.size:,} pairs < 0 m")
    c.R.fact(f"Valid paired pixels (DSM and DTM both not nodata {info['nodata_s']}) = {v.size:,}; pixels with DSM-DTM < 0 m = "
             f"{neg:,} = {fmt(neg / v.size * 100, c.nd)}% of the valid pairs (unrounded {neg / v.size * 100:.7f}%); most "
             f"negative value = {fmt(v.min(), 4)} m [{tag}].")
    c.an_note("retain negative", "raw height differences retain negative and extreme values (they are kept, not set to zero); "
              "only an admissible statistic filters to 0 <= d <= 30 m, without clipping or replacement.")


def do_header(c):
    h = D.las_header(c.sid[D.LAZ])
    tag = c.R.ev(c.sid[D.LAZ], "LAS header: number of point records; VLR list", f"{h['count']:,} point records declared")
    crs = "no embedded CRS (no GeoTIFF GeoKey or WKT VLR)" if h["crs"] is None else f"embedded CRS {h['crs']}"
    c.R.fact(f"survey.laz header (LAS {h['version']}, point format {h['point_format']}) declares {h['count']:,} point records "
             f"[{tag}]. Its VLRs are: {'; '.join(h['vlrs']) or 'none'}, so the header has {crs}.")
    if h["crs"] is None:
        c.an_note("does not embed a CRS", "the LAZ header does not embed a CRS; for this exercise its supplied EPSG:27700 "
                  "download provenance assigns the point XY to EPSG:27700 (an assignment, not a header field).")


def do_maxz(c):
    h = D.las_header(c.sid[D.LAZ])
    r = D.max_z_record(c.sid[D.LAZ])
    tag = c.R.ev(c.sid[D.LAZ], "LAS header Max Z; point record with largest Z", f"max Z {fmt(r['z'], 3)} m, class {r['cls']}")
    c.R.fact(f"Header Max Z = {fmt(h['maxs'][2], 3)} m; actual largest recorded point Z = {fmt(r['z'], 3)} m at "
             f"E {fmt(r['x'], 3)}, N {fmt(r['y'], 3)}, classification code {r['cls']} ({r['n_cls']:,} records carry that code); "
             f"header Min Z = {fmt(h['mins'][2], 3)} m [{tag}].")
    if c.raster:
        d, _, info = c.grid()
        tg = c.R.ev(c.sid[D.DSM], "band 1, full grid maximum", f"DSM max {fmt(info['dsm_max'], 2)} m")
        c.R.fact(f"For comparison: DSM maximum = {fmt(info['dsm_max'], 2)} m, DTM maximum = {fmt(info['dtm_max'], 2)} m, "
                 f"largest raw DSM-DTM in the tile = {fmt(np.nanmax(d), 2)} m, far above the admissible 30 m limit [{tg}].")
    c.R.note("No: point Z is an elevation of a single return above the vertical datum (publisher metadata: Newlyn datum), "
             "not a building height above ground. The maximum belongs to a classification-code record that the packet does "
             "not explain (the ASPRS LAS 1.2 specification reserves code 7 for low point / noise), and it exceeds every "
             "plausible surface in the DSM, so it is an outlier, not a building.")
    c.an_note("Preserve source elevations", "preserve source elevations and distinguish point Z from surface-minus-terrain height.")


def do_pixel(c):
    _, tr, info = c.grid()
    pa = D.pixel_area(tr)
    tag = c.R.ev(c.sid[D.DSM], "GeoTIFF geotransform (pixel size) and CRS", f"pixel {abs(tr.a)} x {abs(tr.e)} {info['units']}, "
                 f"{info['crs']}")
    c.R.ev(c.sid[D.DTM], "GeoTIFF geotransform (pixel size) and CRS", "same 0.25 m grid as surface.tif")
    c.R.fact(f"Both grids use pixel width {abs(tr.a)} m x height {abs(tr.e)} m in {info['crs']} ({info['units']}), so one "
             f"pixel represents exactly {pa} m² of projected grid area; the {info['shape'][0]:,} x {info['shape'][1]:,} grid "
             f"covers {fmt(pa * info['shape'][0] * info['shape'][1], 0)} m² [{tag}].")
    c.an_note("native raster grid", "the native raster grid is EPSG:27700 with 0.25 m cells; support area is calculated "
              "from pixel count and the native pixel width and height in grid units.")


def do_flight(c):
    h = D.las_header(c.sid[D.LAZ])
    sid, meta = _meta(c)
    msid, sent = _notes_sentence(c, r"carried out|flown|between")
    tags = []
    if sid:
        tags.append(c.R.ev(sid, "result.temporal_coverage-from / temporal_coverage-to",
                           f"coverage {meta.get('temporal_coverage-from')} to {meta.get('temporal_coverage-to')}"))
        if sent:
            tags.append(c.R.ev(sid, "result.notes", sent[:85]))
    c.R.fact(f"Publisher metadata: temporal coverage {', '.join(meta.get('temporal_coverage-from', []))} to "
             f"{', '.join(meta.get('temporal_coverage-to', []))}; notes: \"{sent}\" [{']['.join(tags)}].")
    ht = c.R.ev(c.sid[D.LAZ], "LAS header File Creation Day of Year / Year", f"file creation date {h['creation_date']}")
    c.R.fact(f"The LAZ header date {h['creation_date']} is the File Creation Day/Year field (software {h['software']}), i.e. "
             f"when the file was written, after the flying window; it is not a flight date [{ht}].")
    x = D.tile_point_extras(c.sid[D.LAZ])
    c.R.note(f"The packet gives no exact flight day for this tile: only the survey window. Point gps_time values span "
             f"{fmt(x['gps_min'], 0)}-{fmt(x['gps_max'], 0)} s, which carry no usable calendar date without a GPS week. "
             f"Cite the flight as June-September 2019 (coverage dates above), not 22 November 2019.")


def do_density(c):
    h = D.las_header(c.sid[D.LAZ])
    if c.raster:
        b = c.grid()[2]["bounds"]
        area = (b[2] - b[0]) * (b[3] - b[1])
    else:
        area = (h["maxs"][0] - h["mins"][0]) * (h["maxs"][1] - h["mins"][1])
    x = D.tile_point_extras(c.sid[D.LAZ])
    tag = c.R.ev(c.sid[D.LAZ], "LAS header number of point records and number of points by return",
                 f"{h['count']:,} records; {h['by_return'][0]:,} first returns")
    c.R.fact(f"Point-record density over the {fmt(area, 0)} m² (1 km²) tile = {h['count']:,} / {fmt(area, 0)} = "
             f"{fmt(h['count'] / area, c.nd)} records per m² (unrounded {h['count'] / area:.6f}); first returns only = "
             f"{fmt(h['by_return'][0] / area, c.nd)} per m²; records by return number: {', '.join(f'{v:,}' for v in h['by_return'])} [{tag}].")
    msid, sent = _notes_sentence(c, r"points per square|ppm")
    mt = c.R.ev(msid, "result.notes", sent[:85]) if msid and sent else None
    c.R.note(f"Does not prove the 16 ppm specification wrong: the publisher figure is the nominal capture specification for "
             f"the whole survey (\"{sent}\"{f' [{mt}]' if mt else ''}). One tile's record count includes multiple returns per "
             f"pulse, noise records and overlapping flight strips ({len(x['sources'])} point_source_id values in this tile), "
             f"so a higher record density in one tile is expected and is not a test of the specification.")
    c.an_note("actual point records", "count actual point records, not unique ground locations or objects.")


def do_classes(c):
    cc = D.class_counts(c.sid[D.LAZ])
    total = sum(cc.values())
    codes = list(dict.fromkeys(int(x) for x in re.findall(r"(?:code|class|labell?ed)[- ]?(\d+)", c.t))) or list(cc)
    tag = c.R.ev(c.sid[D.LAZ], "point records, classification field (all records)", f"{total:,} records; codes {list(cc)}")
    parts = [f"code {k}: {cc.get(k, 0):,} records = {fmt(cc.get(k, 0) / total * 100, c.nd)}% of all records "
             f"(unrounded {cc.get(k, 0) / total * 100:.4f}%)" for k in codes]
    c.R.fact(f"Complete survey.laz file, {total:,} point records: " + "; ".join(parts) + f" [{tag}].")
    c.R.fact("All classification codes present: " + ", ".join(f"{k}: {v:,}" for k, v in cc.items()) + ".")
    if has(c.q.question, r"rename|tree|label|semantic|mean"):
        c.R.note("Cannot confidently rename it: the packet (Analysis.md, publisher metadata) gives no definition of these "
                 "classification codes, and code 21 is not a standard class in the ASPRS LAS 1.2 specification (13-31 are "
                 "reserved), so calling it 'trees' would be an inference, not a sourced label.")
    c.an_note("semantic label", "do not infer a semantic label for an unexplained classification code; count actual point records.")


def overview(c):
    if c.sid[D.LAZ]:
        h = D.las_header(c.sid[D.LAZ])
        c.R.fact(f"survey.laz: {h['count']:,} point records, X {h['mins'][0]}-{h['maxs'][0]}, Y {h['mins'][1]}-{h['maxs'][1]}, "
                 f"Z {h['mins'][2]}-{h['maxs'][2]} m; header CRS {'absent' if h['crs'] is None else h['crs']}; "
                 f"file creation date {h['creation_date']}.")
    if c.raster and c.sid[D.GEOJSON]:
        lines = []
        for st in D.studies(c.sid[D.GEOJSON])[1]:
            s = c.stats(st)
            lines.append(f"{st[1]}: polygon {fmt(st[2].area, 2)} m², support {fmt(s['area'], 2)} m², {c.thr_s()} "
                         f"{fmt(s['area_thr'], 2)} m² ({fmt(s['pct_thr'], 2)}%), admissible p95 {fmt(s['adm_p95'], 2)} m")
        c.R.fact("Study areas (raw DSM-DTM, centre-selected pixels):\n  " + "\n  ".join(lines))
    c.an_note("raster analysis", "float64 DSM minus DTM on the native grid, valid-mask intersection, centre-in pixel "
              "selection excluding holes, inclusive thresholds, NumPy linear percentiles.")


def retrieve(q, S, R):
    c = Ctx(q, S, R)
    t, done = c.t, False
    if c.sid[D.COSTS] and has(t + " " + c.ctx, r"audit|budget") and c.raster:
        do_audit(c)
        return
    if c.studies and c.raster:
        if has(t, r"\bhole\b|\bfill"):
            do_hole(c); done = True
        if has(t, r"polygon area|pixel area|projection"):
            do_areas(c); done = True
        if has(t, r"\bmean\b|average"):
            do_mean(c); done = True
        if has(t, r"maximum|\bmax\b") and not has(t, r"point"):
            do_max(c); done = True
        if has(t, r"p95|95th|percentile"):
            do_p95(c, points=has(t, r"point|code")); done = True
        if len(c.studies) >= 2 and has(t, r"union|either|double|naive|\badd\b"):
            do_union(c); done = True
        elif has(t, r">= ?\d|at or above|at least|\d m\b") and not has(t, r"\bhole\b|\bfill") and (
                not done or has(t, r"area")):
            do_threshold(c); done = True
    if has(t, r"which of the|highest share|\brank") and c.raster and c.sid[D.GEOJSON]:
        do_rank(c); done = True
    if c.studies and c.sid[D.LAZ] and has(t, r"point records?|records|code[- ]?\d") and not has(t, r"p95|95th|percentile"):
        do_points(c); done = True
    if not c.studies:
        if c.raster and has(t, r"negative"):
            do_negative(c); done = True
        if c.sid[D.LAZ] and has(t, r"header") and has(t, r"declare|how many point|coordinate|\bcrs\b"):
            do_header(c); done = True
        if c.sid[D.LAZ] and has(t, r"max(imum)? z|tallest|highest point"):
            do_maxz(c); done = True
        if c.raster and has(t, r"pixel") and has(t, r"area|ground|25 cm"):
            do_pixel(c); done = True
        if c.sid[D.LAZ] and has(t, r"flown|flight|survey date|when was"):
            do_flight(c); done = True
        if c.sid[D.LAZ] and has(t, r"density|ppm|per square met"):
            do_density(c); done = True
        if c.sid[D.LAZ] and has(t, r"\bcode\b|\bclass|records labell?ed"):
            do_classes(c); done = True
    if not done:
        overview(c)
    _caveats(c)


def _caveats(c):
    t = c.t
    if has(t, r"canopy|tree cover"):
        c.R.note("Not tree-canopy cover: a raw DSM-DTM value >= the threshold marks any raised surface (buildings, quay "
                 "structures, vessels, vegetation or noise/outliers); the rasters carry no land-cover class, and the "
                 "study area is organiser-authored hypothetical geometry. It is a raw height-difference share only.")
    if has(t, r"obstruct|bus|route|clearance"):
        c.R.note("Not enough to say the route is obstructed: the DSM is the top surface, so a >= threshold difference does not "
                 "show whether there is clearance beneath (overhangs, bridges, canopy) or whether it lies in a carriageway; raw "
                 "values include outliers; and the corridor is organiser-authored hypothetical geometry, not an official road "
                 "alignment (StudyAreas properties.scope).")
    if has(t, r"square-?met|m² estimate|m2 estimate"):
        c.R.note("Point counts are numbers of point records, not areas: density varies with flight-strip overlap and returns, "
                 "so a record count cannot be turned into a square-metre estimate.")
    if has(t, r"substitute|rather than using one"):
        c.R.note("p95 height and qualifying area are different metrics: a study can have the higher admissible p95 but the "
                 "smaller >= threshold area. Report both values separately.")
