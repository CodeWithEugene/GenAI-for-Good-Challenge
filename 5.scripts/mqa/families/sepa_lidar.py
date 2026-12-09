"""SEPA Outer Hebrides 2019 LiDAR tile (Test family): survey.laz, surface.tif (DSM), terrain.tif (DTM),
StudyAreas.geojson (organiser study polygons), publisher_metadata.json, Analysis.md, AuditCosts.csv.

Routes by question wording: study-area raster statistics (threshold area/share, means, p95, maxima,
admissibility, holes, polygon vs support area, unions, ranking), point selections by class, the
two-area audit optimisation, and tile-level header / class / density / date / pixel questions.
"""
import json
import re
from datetime import date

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
    sent = next((s.strip() for s in re.split(r"(?<=\.)\s+(?=[A-Z])", meta.get("notes", "")) if re.search(pattern, s, re.I)), None)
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
    c.R.answer(f"{neg:,} paired valid pixels have a negative DSM-minus-DTM value, which is {fmt(neg / v.size * 100, c.nd)}% "
               f"of the tile's {v.size:,} valid pairs.")
    if neg:
        c.R.answer(f"They are kept as negative raw differences (down to {fmt(v.min(), 2)} m), not set to zero, as Analysis.md "
                   f"requires raw height differences to retain negative and extreme values.")
    c.an_note("retain negative", "raw height differences retain negative and extreme values (they are kept, not set to zero); "
              "only an admissible statistic filters to 0 <= d <= 30 m, without clipping or replacement.")


def do_header(c):
    h = D.las_header(c.sid[D.LAZ])
    tag = c.R.ev(c.sid[D.LAZ], "LAS header: number of point records; VLR list", f"{h['count']:,} point records declared")
    crs = "no embedded CRS (no GeoTIFF GeoKey or WKT VLR)" if h["crs"] is None else f"embedded CRS {h['crs']}"
    c.R.fact(f"survey.laz header (LAS {h['version']}, point format {h['point_format']}) declares {h['count']:,} point records "
             f"[{tag}]. Its VLRs are: {'; '.join(h['vlrs']) or 'none'}, so the header has {crs}.")
    c.R.answer(f"The survey.laz header declares {h['count']:,} point records (LAS {h['version']}, point format "
               f"{h['point_format']}).")
    if has(c.t, r"coordinate|\bcrs\b"):
        vl = ("its only variable-length record is the LASzip compression record"
              if h["vlrs"] and all("laszip" in v.lower() for v in h["vlrs"])
              else f"it has {len(h['vlrs'])} variable-length records, none of them a CRS")
        an = D.path(c.sid[D.ANALYSIS]).read_text(encoding="utf-8") if c.sid[D.ANALYSIS] else ""
        m = re.search(r"EPSG:\d+", an)
        c.R.answer(f"No, the header itself gives no embedded coordinate reference system ({vl}), and Analysis.md says "
                   f"{m.group() if m else 'the CRS'} is assigned from the supplied download provenance rather than read "
                   f"from the header."
                   if h["crs"] is None else f"Yes, the header embeds a coordinate reference system: {h['crs']}.")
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
    spec = " (the ASPRS LAS specification reserves code 7 for low point / noise)" if r["cls"] == 7 else ""
    c.R.note("No: point Z is an elevation of a single return above the vertical datum (publisher metadata: Newlyn datum), "
             f"not a building height above ground. The maximum belongs to a classification code {r['cls']} record that the "
             f"packet does not explain{spec}.")
    above = c.raster and r["z"] > c.grid()[2]["dsm_max"]
    c.R.answer(f"No, the slide cannot call it the height of the tallest building: the actual recorded maximum point Z is "
               f"{fmt(r['z'], 3)} m (header Max Z {fmt(h['maxs'][2], 3)} m), from a single classification code {r['cls']} "
               f"record{spec}, and point Z is an elevation above the vertical datum, not a height above ground.")
    if above:
        c.R.answer(f"It is also far above the DSM maximum of {fmt(c.grid()[2]['dsm_max'], 2)} m, so it is an outlier "
                   f"record rather than a building surface.")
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
    c.R.answer(f"One pixel of both grids is {abs(tr.a)} m x {abs(tr.e)} m in {info['crs']} ({info['units']} units), so it "
               f"represents exactly {pa} m² of ground.")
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
    fr, to, cd = meta.get("temporal_coverage-from") or [], meta.get("temporal_coverage-to") or [], h["creation_date"]
    try:
        d0, d1 = date.fromisoformat(fr[0]), date.fromisoformat(to[-1])
    except (IndexError, ValueError):
        d0 = d1 = None
    if d0 and cd:
        c.R.answer(f"The publisher metadata dates the survey flights to {d0:%B} to {d1:%B %Y} (temporal coverage "
                   f"{d0.isoformat()} to {d1.isoformat()}); the packet gives no exact flight day for this tile.")
        if cd > d1:
            c.R.answer(f"No, the LAZ header date of {cd.day} {cd:%B %Y} is the file creation date, which falls after the "
                       f"flying window, so it records when the file was written, not when the survey was flown.")
        elif d0 <= cd <= d1:
            c.R.answer(f"The LAZ header date of {cd.day} {cd:%B %Y} is the file creation date field; it falls inside the "
                       f"survey window but the header does not label it as a flight date.")
    x = D.tile_point_extras(c.sid[D.LAZ])
    c.R.note(f"The packet gives no exact flight day for this tile: only the survey window. Point gps_time values span "
             f"{fmt(x['gps_min'], 0)}-{fmt(x['gps_max'], 0)} s, which carry no usable calendar date without a GPS week. "
             f"Cite the flight by the metadata coverage dates above, not by the header file creation date {cd}.")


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
    m = re.search(r"(\d+(?:\.\d+)?)\s*points per square met", sent or "", re.I)
    nominal = m.group(1) if m else None
    c.R.answer(f"Using the full {fmt(area / 1e6, 0)} km² tile, the {h['count']:,} point records give a density of "
               f"{fmt(h['count'] / area, c.nd)} point records per m² ({fmt(h['by_return'][0] / area, c.nd)} per m² counting "
               f"first returns only).")
    if nominal:
        c.R.answer(f"No, that alone does not prove the publisher's nominal {nominal} ppm wrong: {nominal} points per m² is "
                   f"the capture specification for the whole survey, while this tile's record count includes multiple "
                   f"returns per pulse, noise records and overlapping flight strips ({len(x['sources'])} point_source_id "
                   f"values), so one tile's record density is not a test of that specification.")
    c.R.note(f"Does not prove the {nominal or 'nominal'} ppm specification wrong: the publisher figure is the nominal capture specification for "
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
    named = [k for k in codes if re.search(r"(?:code|class|labell?ed)[- ]?" + str(k) + r"\b", c.t)]
    if named:
        cnt = " and ".join(f"{cc.get(k, 0):,} records have code {k} ({fmt(cc.get(k, 0) / total * 100, c.nd)}% of "
                           f"{total:,})" for k in named)
        c.R.answer(f"Across the complete point file of {total:,} records, {cnt}.")
        m = re.search(r"(?:percentage|share|proportion)[^?]*?code[- ]?(\d+)", c.t)
        if m and int(m.group(1)) in cc:
            k = int(m.group(1))
            c.R.answer(f"Code {k} is {fmt(cc[k] / total * 100, c.nd)}% of all point records.")
    rename = has(c.q.question, r"rename|call (it|that|them)|label .*tree")
    if named and rename:
        c.R.answer(f"No, you cannot confidently rename code {named[0]} from this packet: neither Analysis.md nor the publisher "
                   f"metadata defines the classification codes, and Analysis.md says not to infer a semantic label for an "
                   f"unexplained classification code; code {named[0]} is also not a standard ASPRS LAS "
                   f"{D.las_header(c.sid[D.LAZ])['version']} class.")
    if has(c.q.question, r"rename|tree|label|semantic|mean"):
        c.R.note("Cannot confidently rename it: the packet (Analysis.md, publisher metadata) gives no definition of these "
                 "classification codes (in the ASPRS LAS 1.2 specification codes 13-31 are reserved, with no standard "
                 "meaning), so a label such as 'trees' would be an inference, not a sourced label.")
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
        if c.R.answers:
            c.R.answer("No, it should not be labelled tree-canopy cover: a raw DSM-DTM difference at or above the threshold "
                       "marks any raised surface (buildings, structures, vessels, vegetation or outliers), the packet carries "
                       "no land-cover classification, and Analysis.md describes the study areas as organiser-authored "
                       "hypothetical geometry, not official parcels, roads or administrative districts.")
        c.an_note("organiser-authored", "StudyAreas is organiser-authored hypothetical geometry, not official parcels, roads "
                  "or administrative districts.")
    if has(t, r"obstruct|bus|route|clearance"):
        c.R.note("Not enough to say the route is obstructed: the DSM is the top surface, so a >= threshold difference does not "
                 "show whether there is clearance beneath (overhangs, bridges, canopy) or whether it lies in a carriageway; raw "
                 "values include outliers; and the corridor is organiser-authored hypothetical geometry, not an official road "
                 "alignment (StudyAreas properties.scope).")
        if c.R.answers:
            c.R.answer("No, that is not enough to tell a bus operator the route is obstructed: the DSM records the top "
                       "surface, so a height difference does not show whether there is clearance underneath or whether the "
                       "raised surface is in the carriageway, raw values include outliers, and the corridor is "
                       "organiser-authored hypothetical geometry, not an official road alignment.")
        c.an_note("organiser-authored", "StudyAreas is organiser-authored hypothetical geometry, not official parcels, roads "
                  "or administrative districts.")
    if has(t, r"square-?met|m² estimate|m2 estimate"):
        c.R.note("Point counts are numbers of point records, not areas: density varies with flight-strip overlap and returns, "
                 "so a record count cannot be turned into a square-metre estimate.")
        if c.R.answers:
            c.R.answer("These are counts of point records, not areas, so they should not be converted into square metres.")
    if has(t, r"substitute|rather than using one"):
        c.R.note("p95 height and qualifying area are different metrics: a study can have the higher admissible p95 but the "
                 "smaller >= threshold area. Report both values separately.")
