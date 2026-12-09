"""SEPA LiDAR: question context and study-area topics (raster selections, point selections, audit)."""
import itertools
import re

import numpy as np
import shapely

from ..core import fmt, has, manifest, norm
from . import _sepa_lidar_data as D

WORDNUM = {"zero": 0, "one": 1, "two": 2, "three": 3, "four": 4, "five": 5, "six": 6}
DEFAULT_THR = 6.0  # only used when neither question nor context states a height threshold


def _num(s):
    return float(s.replace(",", ""))


class Ctx:
    def __init__(self, q, S, R):
        self.q, self.S, self.R = q, S, R
        self.t = norm(q.question).replace("≥", ">=")
        self.ctx = norm(q.context).replace("≥", ">=")
        self.sid = {n: D.family_sid(n, S) for n in (D.GEOJSON, D.LAZ, D.DSM, D.DTM, D.ANALYSIS, D.META, D.COSTS)}
        m = re.search(r"\b(\d+|" + "|".join(WORDNUM) + r")\s+decimal", self.t)
        self.nd = (int(m.group(1)) if m.group(1).isdigit() else WORDNUM[m.group(1)]) if m else 2
        thr = re.compile(r"(?:>=|at or above|at least|above|over)\s*(\d+(?:\.\d+)?)\s*m\b")
        m = thr.search(self.t) or thr.search(self.ctx)
        self.thr = float(m.group(1)) if m else DEFAULT_THR
        geo = self.sid[D.GEOJSON]
        self.studies = D.find_studies(q.question, geo) if geo else []
        self.raster = bool(self.sid[D.DSM] and self.sid[D.DTM])

    def fname(self, sid):
        return manifest()[sid]["Original_File"]

    def thr_s(self):
        return f">= {fmt(self.thr, 2).rstrip('0').rstrip('.')} m"

    def grid(self):
        return D.grid(self.sid[D.DSM], self.sid[D.DTM])

    def pa(self):
        return D.pixel_area(self.grid()[1])

    def stats(self, st, fill=False):
        return D.study_stats(self.sid[D.GEOJSON], st[0], self.sid[D.DSM], self.sid[D.DTM], self.thr, fill)

    def ev_feature(self, st, claim=None):
        return self.R.ev(self.sid[D.GEOJSON], f"feature id={st[0]} (properties.name={st[1]})",
                         claim or f"{st[1]} polygon geometry, EPSG:27700")

    def ev_grid(self, st, claim):
        w = self.stats(st)["window"]
        loc = f"band 1, rows {w[0]}-{w[1]}, cols {w[2]}-{w[3]} (pixels centred in {st[1]})" if w else "band 1"
        a = self.R.ev(self.sid[D.DSM], loc, claim)
        b = self.R.ev(self.sid[D.DTM], loc, f"terrain values subtracted for {st[1]}")
        return f"{a}][{b}"

    def ev_an(self, word, claim):
        """Evidence for the Analysis.md paragraph containing word."""
        sid = self.sid[D.ANALYSIS]
        if not sid:
            return None
        paras = [p for p in re.split(r"\n\s*\n", D.path(sid).read_text(encoding="utf-8")) if not p.startswith("#")]
        i = next((k for k, p in enumerate(paras) if word.lower() in p.lower()), 0)
        return self.R.ev(sid, f"paragraph {i + 1} ('{' '.join(paras[i].split()[:4])}...')", claim)

    def an_note(self, word, text):
        tag = self.ev_an(word, text[:85])
        self.R.note(f"Analysis.md: {text}" + (f" [{tag}]" if tag else ""))


def area_s(px, pa, with_px=False, plain=False):
    """'19,654.38 m² (exact 19,654.375 m²)' for a pixel count; with_px adds ', N pixels'; plain drops the bracket."""
    a = px * pa
    exact = f"{a:,.6f}".rstrip("0").rstrip(".")
    if plain:
        return f"{fmt(a, 2)} m²"
    inner = [f"exactly {exact} m²"] if exact != fmt(a, 2) else []
    inner += [f"{px:,} pixels"] if with_px else []
    return f"{fmt(a, 2)} m²" + (f" ({', '.join(inner)})" if inner else "")


def exact_s(x):
    """Exact decimal for values built from 0.1 m coordinates and 0.0625 m² pixels: 0.23499999812 -> '0.235'."""
    return f"{round(x, 6):,.6f}".rstrip("0").rstrip(".")


def money(x):
    return fmt(x, 0) if float(x).is_integer() else fmt(x, 2)


# ---------- raster topics ----------

def do_threshold(c, sts=None):
    for st in sts or c.studies:
        s = c.stats(st)
        tag = c.ev_grid(st, f"{st[1]}: {s['n_thr']:,} of {s['n']:,} selected pixels {c.thr_s()}")
        holes = len(st[2].interiors) if st[2].geom_type == "Polygon" else 0
        c.R.fact(f"{st[1]}: selected raster support = {s['n']:,} pixels x {c.pa()} m² = {area_s(s['n'], c.pa())}"
                 f"{f', hole interior excluded ({holes} hole)' if holes else ''}; pixels with raw DSM-DTM {c.thr_s()} = "
                 f"{s['n_thr']:,} = {area_s(s['n_thr'], c.pa())} = {fmt(s['pct_thr'], c.nd)}% of the selected support "
                 f"(unrounded {s['pct_thr']:.6f}%) [{c.ev_feature(st)}][{tag}].")
    if len(sts or c.studies) >= 2:
        r = sorted(((c.stats(st)["n_thr"], st[1]) for st in sts or c.studies), reverse=True)
        c.R.fact(f"Larger raw {c.thr_s()} area: {r[0][1]} ({area_s(r[0][0], c.pa())} vs {r[1][1]} {area_s(r[1][0], c.pa())}).")
        if r[0][0] != r[1][0]:
            c.R.answer(f"{r[0][1]} has the larger raw DSM-DTM {c.thr_s()} area: {area_s(r[0][0], c.pa())}, against "
                       f"{area_s(r[1][0], c.pa())} for {r[1][1]}.")
    else:
        for st in sts or c.studies:
            s = c.stats(st)
            hole = " with its hole interior excluded" if st[2].geom_type == "Polygon" and st[2].interiors else ""
            c.R.answer(f"In the {st[1]}{hole}, {s['n_thr']:,} of the {s['n']:,} selected pixels of {c.pa()} m² each "
                       f"({fmt(s['area'], 2)} m² of selected raster support) have a raw DSM-DTM height difference "
                       f"{c.thr_s()}, which is {area_s(s['n_thr'], c.pa())} and {fmt(s['pct_thr'], c.nd)}% of the "
                       f"selected support.")
    c.an_note("centre is on or inside", "pixels are selected when their centre is on or inside the polygon, hole interiors "
              "excluded; support area = selected pixel count x native pixel width x height; thresholds are inclusive >=; "
              "raw differences keep negative and extreme values.")


def do_union(c):
    sts = c.studies
    pa = c.pa()
    singles = [c.stats(st) for st in sts]
    n_u, k_u = D.union_thr(c.sid[D.GEOJSON], tuple(st[0] for st in sts), c.sid[D.DSM], c.sid[D.DTM], c.thr)
    naive = sum(s["n_thr"] for s in singles)
    parts = "; ".join(f"{st[1]} {c.thr_s()} area = {area_s(s['n_thr'], pa)} ({s['n_thr']:,} px)"
                      for st, s in zip(sts, singles))
    tags = "][".join(c.ev_feature(st) for st in sts)
    c.R.fact(f"{parts} [{tags}].")
    claim = f"union selection: {k_u:,} px {c.thr_s()}"
    gtags = "][".join(c.ev_grid(st, claim) for st in sts)
    c.R.fact(f"Naive sum = {area_s(naive, pa)}; correct union (each pixel counted once) = {area_s(k_u, pa)} "
             f"({k_u:,} px); double counting = {area_s(naive - k_u, pa)} ({naive - k_u:,} px) from the overlap of the studies. "
             f"So the two areas cannot simply be added [{gtags}].")
    sum_s = " + ".join(area_s(s["n_thr"], pa).split(" (")[0] for s in singles)
    names = " and ".join(st[1] for st in sts)
    if naive > k_u:
        c.R.answer(f"No, the {names} areas cannot simply be added: the naive sum of their raw DSM-DTM {c.thr_s()} areas is "
                   f"{sum_s} = {area_s(naive, pa)}, but the correct union, counting each overlapping pixel once, is "
                   f"{area_s(k_u, pa)}, so {area_s(naive - k_u, pa, with_px=True)} would be double counted.")
    else:
        c.R.answer(f"Yes, here the {names} selections share no qualifying pixels, so the naive sum {sum_s} = "
                   f"{area_s(naive, pa)} equals the union and nothing is double counted.")
    c.an_note("union the selection", "for combined areas union the selection before counting pixels.")


def do_rank(c):
    pa, rows = c.pa(), []
    for st in D.studies(c.sid[D.GEOJSON])[1]:
        rows.append((c.stats(st), st))
    rows.sort(key=lambda r: -r[0]["pct_thr"])
    lines = [f"{i + 1}. {st[1]}: {fmt(s['pct_thr'], c.nd)}% ({s['n_thr']:,} of {s['n']:,} px; {c.thr_s()} area "
             f"{area_s(s['n_thr'], pa)}; support {fmt(s['area'], 2)} m²)" for i, (s, st) in enumerate(rows)]
    top_s, top = rows[0]
    big = max(rows, key=lambda r: r[0]["n_thr"])
    c.R.fact(f"Highest share of raw DSM-DTM {c.thr_s()}: {top[1]} with {fmt(top_s['pct_thr'], c.nd)}% of its selected "
             f"support and a qualifying area of {area_s(top_s['n_thr'], pa)} [{c.ev_feature(top)}][{c.ev_grid(top, 'qualifying pixels')}]."
             + (f" The largest qualifying area is a different study ({big[1][1]}, {area_s(big[0]['n_thr'], pa)}), so "
                f"ranking by share and by area disagree." if big[1][0] != top[0] else ""))
    c.R.fact(f"Ranking of all {len(rows)} studies by share {c.thr_s()}:\n  " + "\n  ".join(lines))
    c.R.answer(f"Ranked by share, the {top[1]} has the highest share of raw DSM-DTM differences {c.thr_s()}: "
               f"{fmt(top_s['pct_thr'], c.nd)}% of its selected raster support, a qualifying area of "
               f"{area_s(top_s['n_thr'], pa)}.")
    if len(rows) > 1:
        sec_s, sec = rows[1]
        c.R.answer(f"The next highest is the {sec[1]} at {fmt(sec_s['pct_thr'], c.nd)}%"
                   + (f", while the largest qualifying area belongs to the {big[1][1]} ({area_s(big[0]['n_thr'], pa, plain=True)}), "
                      f"so ranking by area would give a different answer." if big[1][0] != top[0] else "."))


def do_mean(c):
    nd = max(c.nd, 4) if has(c.q.question, r"four|4 decimals") else c.nd
    for st in c.studies:
        s = c.stats(st)
        diff = s["mean"] - s["adm_mean"]
        c.R.fact(f"{st[1]}: mean raw DSM-DTM = {fmt(s['mean'], nd)} m over {s['n']:,} selected pixels; mean after the "
                 f"admissibility filter (0 <= d <= 30 m) = {fmt(s['adm_mean'], nd)} m over {s['n_adm']:,} pixels "
                 f"({s['n_fail']:,} excluded: {s['n_neg']:,} negative, {s['n_hi']:,} above 30 m); raw minus admissible, "
                 f"computed before rounding = {fmt(diff, nd)} m (unrounded raw {s['mean']:.8f}, admissible "
                 f"{s['adm_mean']:.8f}, difference {diff:.8f}) [{c.ev_feature(st)}][{c.ev_grid(st, 'raw DSM-DTM values')}].")
        c.R.answer(f"For the {st[1]}, the mean raw DSM-DTM height difference is {fmt(s['mean'], nd)} m over {s['n']:,} "
                   f"selected pixels, and the mean after the admissibility filter (0 to 30 m inclusive, {s['n_adm']:,} pixels) "
                   f"is {fmt(s['adm_mean'], nd)} m.")
        hi_lo = "admissible mean is higher than the raw mean" if diff < 0 else "raw mean is higher than the admissible mean"
        c.R.answer(f"Their difference, computed before rounding, is {fmt(abs(diff), nd)} m (the {hi_lo}; raw minus "
                   f"admissible = {fmt(diff, nd)} m).")
    c.an_note("admissible statistic", "only when a question asks for the admissible statistic, retain 0 <= DSM-DTM <= 30 m "
              "inclusive, with no clipping or replacement; raw differences retain negative and extreme values.")


def do_max(c):
    for st in c.studies:
        s = c.stats(st)
        tag = c.ev_grid(st, f"raw max {fmt(s['max'], 2)} m; {s['n_fail']:,} pixels outside 0-30 m")
        c.R.fact(f"{st[1]}: raw maximum DSM-DTM = {fmt(s['max'], 2)} m (unrounded {s['max']:.6f}); pixels failing the "
                 f"admissibility rule 0 <= d <= 30 m = {s['n_fail']:,} of {s['n']:,} ({s['n_neg']:,} below 0 m and "
                 f"{s['n_hi']:,} above 30 m); raw minimum = {fmt(s['min'], 2)} m [{c.ev_feature(st)}][{tag}].")
        c.R.answer(f"The raw maximum DSM-DTM difference in the {st[1]} is {fmt(s['max'], 2)} m, and {s['n_fail']:,} of its "
                   f"{s['n']:,} selected pixels fail the 0-30 m admissibility rule ({s['n_neg']:,} below 0 m and "
                   f"{s['n_hi']:,} above 30 m).")
    c.an_note("admissible statistic", "admissible statistics retain 0 <= DSM-DTM <= 30 m inclusive, with no clipping or "
              "replacement; failing pixels are dropped, not set to a limit.")


def do_p95(c, points=False):
    for st in c.studies:
        s = c.stats(st)
        c.R.fact(f"{st[1]}: admissible 95th percentile of DSM-DTM (0 <= d <= 30 m, {s['n_adm']:,} pixels, NumPy linear) = "
                 f"{fmt(s['adm_p95'], c.nd)} m (unrounded {s['adm_p95']:.6f}); raw p95 without the filter = "
                 f"{fmt(s['p95'], c.nd)} m [{c.ev_feature(st)}][{c.ev_grid(st, 'DSM-DTM values for p95')}].")
    if len(c.studies) >= 2:
        r = sorted(((c.stats(st)["adm_p95"], st[1]) for st in c.studies), reverse=True)
        c.R.fact(f"Higher admissible p95: {r[0][1]} ({fmt(r[0][0], c.nd)} m vs {r[1][1]} {fmt(r[1][0], c.nd)} m).")
        if r[0][0] != r[1][0]:
            c.R.answer(f"{r[0][1]} has the higher admissible 95th percentile of DSM-DTM (0-30 m, NumPy linear): "
                       f"{fmt(r[0][0], c.nd)} m, against {fmt(r[1][0], c.nd)} m for {r[1][1]}.")
    elif not points:
        for st in c.studies:
            s = c.stats(st)
            lead = "after that filter, the admissible" if has(c.t, r"fail|filter") else "the admissible"
            c.R.answer(f"For the {st[1]}, {lead} 95th percentile of DSM-DTM (0 to 30 m inclusive, {s['n_adm']:,} pixels, "
                       f"NumPy linear) is {fmt(s['adm_p95'], c.nd)} m.")
    if points and c.sid[D.LAZ]:
        codes = [int(x) for x in re.findall(r"code[- ]?(\d+)", c.t)] or [2]
        for st in c.studies:
            cl, z = D.study_points(c.sid[D.LAZ], c.sid[D.GEOJSON], st[0])
            for k in codes:
                zz = z[cl == k]
                if zz.size:
                    tag = c.R.ev(c.sid[D.LAZ], f"point records, fields Z and classification={k}, inside {st[1]}",
                                 f"{zz.size:,} code-{k} records; p95 Z {fmt(np.percentile(zz, 95), 3)} m")
                    c.R.fact(f"{st[1]}: 95th percentile of point Z for classification code {k} = "
                             f"{fmt(np.percentile(zz, 95, method='linear'), c.nd)} m (unrounded "
                             f"{np.percentile(zz, 95, method='linear'):.4f}; {zz.size:,} records selected on or inside the "
                             f"polygon). This is an elevation above the vertical datum, not a height above ground [{tag}].")
                    if len(c.studies) == 1:
                        s = c.stats(st)
                        zp = np.percentile(zz, 95, method="linear")
                        c.R.answer(f"For the {st[1]}, the 95th percentile of Z for the {zz.size:,} classification-code-{k} "
                                   f"point records is {fmt(zp, c.nd)} m ({fmt(zp, 3)} m), and the admissible 95th percentile "
                                   f"of the raster DSM-DTM height difference (0 to 30 m) is {fmt(s['adm_p95'], c.nd)} m.")
        if has(c.t, r"height above ground|both|same"):
            meta = D.path(c.sid[D.META]).read_text(encoding="utf-8", errors="replace") if c.sid[D.META] else ""
            m = re.search(r"([A-Z]\w+) datum", meta)
            datum = f" ({m.group(1)} datum in the publisher metadata)" if m else ""
            c.R.answer("No, they are not both heights above ground: point Z is the recorded elevation of each return above "
                       f"the vertical datum{datum}, whereas only DSM minus DTM measures "
                       "surface height above the terrain, and Analysis.md asks to keep point Z and surface-minus-terrain "
                       "height distinct.")
        c.R.note("Not the same kind of measure: point Z is the recorded elevation of each return relative to the vertical "
                 "datum (publisher metadata: Newlyn datum, OSGM15 geoid), so the p95 of code-2 point Z is an elevation, not a "
                 "height above ground; only DSM minus DTM is a surface-above-terrain height. The packet does not define code 2.")
        c.an_note("Preserve source elevations", "preserve source elevations and distinguish point Z from surface-minus-terrain height.")


def do_hole(c):
    for st in c.studies:
        if st[2].geom_type != "Polygon" or not st[2].interiors:
            c.R.fact(f"{st[1]} has no hole (interior ring) in StudyAreas.geojson [{c.ev_feature(st)}].")
            continue
        hole_area = sum(shapely.Polygon(r).area for r in st[2].interiors)
        s, f = c.stats(st), c.stats(st, fill=True)
        tag = c.ev_feature(st, f"{st[1]} interior ring (hole), area {fmt(hole_area, 2)} m²")
        c.R.fact(f"{st[1]}: geometric area of the excluded hole (interior ring, EPSG:27700) = {fmt(hole_area, 2)} m² [{tag}]; "
                 f"pixels centred in the hole = {f['n'] - s['n']:,} = {area_s(f['n'] - s['n'], c.pa())}.")
        c.R.fact(f"{c.thr_s()} raw-difference area: with the hole respected = {area_s(s['n_thr'], c.pa())}; with the hole filled "
                 f"= {area_s(f['n_thr'], c.pa())}; filling overstates the result by {area_s(f['n_thr'] - s['n_thr'], c.pa())} "
                 f"({f['n_thr'] - s['n_thr']:,} px). The hole's geometric area and the overstatement are different numbers "
                 f"because only hole pixels with DSM-DTM {c.thr_s()} add to the result "
                 f"[{c.ev_grid(st, 'raw DSM-DTM values incl. hole pixels')}].")
        f_n = f["n_thr"] - s["n_thr"]
        if has(c.t, r"\bfill|overstat"):
            c.R.answer(f"The excluded hole in the {st[1]} has a geometric area of {fmt(hole_area, 2)} m² (interior ring, "
                       f"EPSG:27700).")
            c.R.answer(f"Filling it would raise the raw DSM-DTM {c.thr_s()} area from {area_s(s['n_thr'], c.pa())} to "
                       f"{area_s(f['n_thr'], c.pa())}, overstating the result by {area_s(f_n, c.pa(), with_px=True)}, because only hole pixels whose height difference is {c.thr_s()} add to it.")
        else:
            c.R.answer(f"With its excluded hole respected, the {st[1]} has {area_s(s['n_thr'], c.pa())} of raw DSM-DTM "
                       f"height difference {c.thr_s()} ({s['n_thr']:,} centre-selected pixels of {c.pa()} m², "
                       f"{fmt(s['pct_thr'], c.nd)}% of its {fmt(s['area'], 2)} m² selected support).")
    c.an_note("hole interiors", "include a pixel when its centre is on or inside the selected polygon, excluding hole interiors.")


def do_areas(c):
    crs = D.studies(c.sid[D.GEOJSON])[0] or c.grid()[2]["crs"]
    for st in c.studies:
        s = c.stats(st)
        geo = st[2].area
        c.R.fact(f"{st[1]}: geometric polygon area (EPSG:27700) = {fmt(geo, 2)} m²; centre-selected raster support = "
                 f"{s['n']:,} pixels x {c.pa()} m² = {area_s(s['n'], c.pa())}; difference (support minus polygon) = "
                 f"{exact_s(s['area'] - geo)} m² ({fmt((s['area'] - geo) / geo * 100, 4)}% of the polygon area) "
                 f"[{c.ev_feature(st)}][{c.ev_grid(st, 'selected pixel count')}].")
        dif = s["area"] - geo
        c.R.answer(f"The {st[1]} polygon has a geometric area of {fmt(geo, 2)} m² in {crs}, while its centre-selected "
                   f"raster support is {s['n']:,} pixels x {c.pa()} m² = {area_s(s['n'], c.pa())}, a difference of "
                   f"{exact_s(abs(dif))} m² (the support is {'larger' if dif >= 0 else 'smaller'} than the polygon).")
    if c.studies and has(c.t, r"projection"):
        c.R.answer(f"No, that is not necessarily a projection mistake: both areas are in the same {crs} metre grid, and "
                   "Analysis.md treats a geometric polygon area and a centre-selected raster support area as different "
                   "measurements, because whole boundary pixels are kept or dropped according to their centres.")
    c.R.note("Not necessarily a projection mistake: both areas are in the same EPSG:27700 metre grid. The support area counts "
             "whole 0.25 m pixels whose centres fall in the polygon, so boundary pixels are gained or lost; a small "
             "discretisation difference is expected.")
    c.an_note("different measurements", "a geometric polygon area and centre-selected raster support area are different measurements.")


# ---------- points ----------

def do_points(c):
    codes = list(dict.fromkeys(int(x) for x in re.findall(r"(?:code|class(?:ification)?)[- ]?(\d+)", c.t)))
    counts = []
    for st in c.studies:
        cl, _ = D.study_points(c.sid[D.LAZ], c.sid[D.GEOJSON], st[0])
        k, n = np.unique(cl, return_counts=True)
        by = {int(a): int(b) for a, b in zip(k, n)}
        counts.append((st, by, cl.size))
        tag = c.R.ev(c.sid[D.LAZ], f"point records X/Y on or inside {st[1]}, classification field",
                     f"{cl.size:,} records in {st[1]}")
        extra = "".join(f"; code {k_}: {by.get(k_, 0):,} records = {fmt(by.get(k_, 0) / cl.size * 100, c.nd)}% of the "
                        f"selected records" for k_ in codes)
        c.R.fact(f"{st[1]}: selected point records (boundary included, hole interiors excluded) = {cl.size:,}{extra}; "
                 f"all codes: " + ", ".join(f"{a}: {b:,}" for a, b in by.items()) + f" [{c.ev_feature(st)}][{tag}].")
    for k_ in codes:
        if len(counts) >= 2:
            ranked = sorted(counts, key=lambda r: -r[1].get(k_, 0))
            c.R.fact(f"Code {k_} comparison: {ranked[0][0][1]} selects more ({ranked[0][1].get(k_, 0):,} records) than "
                     + ", ".join(f"{r[0][1]} ({r[1].get(k_, 0):,})" for r in ranked[1:]) + "; difference = "
                     f"{ranked[0][1].get(k_, 0) - ranked[1][1].get(k_, 0):,} records.")
            a, b = ranked[0], ranked[1]
            if a[1].get(k_, 0) != b[1].get(k_, 0):
                c.R.answer(f"The {a[0][1]} selects more classification-code-{k_} point records: {a[1].get(k_, 0):,}, "
                           f"against {b[1].get(k_, 0):,} for the {b[0][1]} ({a[1].get(k_, 0) - b[1].get(k_, 0):,} more).")
    if len(counts) == 1:
        st, by, n = counts[0]
        share = "".join(f", of which {by.get(k_, 0):,} ({fmt(by.get(k_, 0) / n * 100, c.nd)}%) have classification code {k_}"
                        for k_ in codes[:1])
        c.R.answer(f"Within the {st[1]}, {n:,} actual point records are selected (polygon boundary included){share}.")
    c.an_note("actual point records", "for point selections include polygon boundaries and exclude hole interiors. Count actual "
              "point records, not unique ground locations or objects. Do not infer a semantic label for an unexplained code.")


# ---------- audit ----------

def do_audit(c):
    sid = c.sid[D.COSTS]
    text = c.ctx + " " + c.t
    m = re.search(r"budget[^0-9]{0,20}(\d[\d,]*(?:\.\d+)?)", text)
    budget = _num(m.group(1)) if m else None
    m = re.search(r"exactly (\w+) distinct", text)
    k = (int(m.group(1)) if m.group(1).isdigit() else WORDNUM.get(m.group(1), 2)) if m else 2
    sts = {st[0]: st for st in D.studies(c.sid[D.GEOJSON])[1]}
    costs = {fid: (name, cost) for fid, name, cost in D.audit_costs(sid) if fid in sts}
    pa = c.pa()
    m = re.search(r"(\d[\d,]*(?:\.\d+)?)\s*\+\s*(\d*\.?\d+)\s*per (?:geometric )?m", text)
    if m:
        base, rate = _num(m.group(1)), float(m.group(2))
        bad = [costs[f][0] for f in costs if abs(round(base + rate * sts[f][2].area, 2) - costs[f][1]) > 0.005]
        c.R.note(f"AuditCosts.csv costs {'all equal' if not bad else 'do NOT all equal'} {fmt(base, 0)} + {rate} x geometric "
                 f"polygon area rounded to cents" + (f" (mismatch: {', '.join(bad)})" if bad else "") + ".")

    def pair_line(fids):
        n_u, k_u = D.union_thr(c.sid[D.GEOJSON], fids, c.sid[D.DSM], c.sid[D.DTM], c.thr)
        cost = round(sum(costs[f][1] for f in fids), 2)
        return cost, k_u

    named = len(c.studies) >= 2 and all(st[0] in costs for st in c.studies[:k])
    if named:
        fids = tuple(st[0] for st in c.studies[:k])
        cost, k_u = pair_line(fids)
        if budget is not None:
            parts = " + ".join(fmt(costs[f][1], 2) for f in fids)
            c.R.answer(f"{'Yes' if cost <= budget else 'No'}, the pair {' and '.join(costs[f][0] for f in fids)} costs "
                       f"{parts} = {fmt(cost, 2)} units, which is {fmt(abs(budget - cost), 2)} "
                       f"{'under' if cost <= budget else 'over'} the {money(budget)}-unit audit budget.")
        tags = "][".join(c.R.ev(sid, f"feature_id={f}, hypothetical_audit_cost_units", f"{costs[f][0]} cost "
                                f"{fmt(costs[f][1], 2)}") for f in fids)
        verdict = ("" if budget is None else f"; budget {fmt(budget, 2)} -> " + (
            f"fits, {fmt(budget - cost, 2)} under" if cost <= budget else f"does NOT fit, over by {fmt(cost - budget, 2)}"))
        c.R.fact(f"Named pair {' + '.join(costs[f][0] for f in fids)}: costs "
                 + " + ".join(fmt(costs[f][1], 2) for f in fids) + f" = {fmt(cost, 2)} units{verdict}; distinct "
                 f"{c.thr_s()} area covered = {area_s(k_u, pa)} [{tags}].")
    combos = []
    for fids in itertools.combinations(costs, k):
        cost, k_u = pair_line(fids)
        combos.append((k_u, -cost, fids, cost))
    combos.sort(reverse=True)
    ok = [x for x in combos if budget is None or x[3] <= budget + 1e-9]
    if ok:
        best = ok[0]
        ties = [x for x in ok if x[0] == best[0]]
        tags = "][".join(c.R.ev(sid, f"feature_id={f}, hypothetical_audit_cost_units", f"{costs[f][0]} cost "
                                f"{fmt(costs[f][1], 2)}") for f in best[2])
        if not named:  # the covered area is an answer element only when we pick the pair ourselves
            claim = f"union selection: {best[0]:,} px {c.thr_s()}"
            tags += "][" + "][".join(f"{c.ev_feature(sts[f])}][{c.ev_grid(sts[f], claim)}" for f in best[2])
        c.R.fact(f"Best {k}-area choice within budget {fmt(budget, 2) if budget else '(none stated)'}: "
                 f"{' + '.join(costs[f][0] for f in best[2])}; total cost "
                 + " + ".join(fmt(costs[f][1], 2) for f in best[2]) + f" = {fmt(best[3], 2)} units "
                 f"({fmt(budget - best[3], 2) if budget else 'n/a'} under budget); distinct qualifying ({c.thr_s()}) area covered = "
                 f"{area_s(best[0], pa)} ({best[0]:,} px, overlapping pixels counted once)"
                 + (f"; {len(ties) - 1} other combination(s) tie" if len(ties) > 1 else "") + f" [{tags}].")
        if not named and budget is not None:
            c.R.answer(f"Choose {' and '.join(costs[f][0] for f in best[2])}: their total cost is "
                       + " + ".join(fmt(costs[f][1], 2) for f in best[2]) + f" = {fmt(best[3], 2)} units, within the "
                       f"{money(budget)}-unit budget, and together they cover {area_s(best[0], pa)} of distinct raw "
                       f"DSM-DTM {c.thr_s()} area, with overlapping pixels counted once."
                       + (f" Another affordable combination ties on that area." if len(ties) > 1 else ""))
        runners = [f"{' + '.join(costs[f][0] for f in x[2])}: cost {fmt(x[3], 2)}, area {fmt(x[0] * pa, 2)} m²"
                   for x in ok[1:4]]
        if runners:
            c.R.fact("Next-best affordable combinations: " + "; ".join(runners) + ".")
            if not named and budget is not None and len(ok) > 1:
                nxt = ok[1]
                solo = "; ".join(f"{costs[f][0]} alone covers {area_s(c.stats(sts[f])['n_thr'], pa)}" for f in nxt[2])
                c.R.answer(f"The next-best affordable combination is {' + '.join(costs[f][0] for f in nxt[2])} "
                           f"(cost {' + '.join(fmt(costs[f][1], 2) for f in nxt[2])} = {fmt(nxt[3], 2)} units), covering "
                           f"{area_s(nxt[0], pa)} of distinct raw DSM-DTM {c.thr_s()} area ({nxt[0]:,} px); {solo}.")
        over = [x for x in combos if x not in ok and x[0] > best[0]]
        if over:
            c.R.fact(f"{len(over)} combination(s) would cover more but exceed the budget, e.g. "
                     f"{' + '.join(costs[f][0] for f in over[0][2])} (cost {fmt(over[0][3], 2)}, area {fmt(over[0][0] * pa, 2)} m²).")
    c.an_note("union the selection", "for combined areas union the selection before counting pixels; thresholds are inclusive >=.")
