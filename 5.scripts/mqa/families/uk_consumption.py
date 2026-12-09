"""UK NEED headline consumption workbooks: England and Wales, and Scotland (XLSX + ODS) and SourceGuide.

Routing is by question wording; categories (property types, floor-area bands), years, counts,
percentages and prices are parsed from the question at run time. Values come from the XLSX
stored cells (full precision); the XLSX number format and the ODS displayed text give what the
publication shows. The ODS copy is an alternative representation, never a second observation.
"""
from __future__ import annotations

import re

from ..core import Question, Retrieval, Sources, fmt, has, norm
from . import _uk_consumption_data as D
from . import _uk_consumption_text as A
from ._uk_consumption_data import GEOS, GUIDE  # noqa: F401
from ._uk_consumption_text import guide_note as _guide_note, method_notes as _method_notes, table_notes as _table_notes
DIMS = (("floor area", r"m²|m2\b|sq(uare)? ?m|floor area|size band|over 200|over 250"),
        ("number of bedrooms", r"bedroom"), ("property age", r"property age|built before|construction"),
        ("tenure", r"tenure|owner|rent"), ("household income", r"income"), ("number of adults", r"adults"),
        ("country and region", r"region\b"), ("energy performance certificate", r"\bepc\b"))


def match(q: Question) -> bool:
    S = Sources(q.source_ids)
    return any(S.has(x) or S.has(o) for x, o, _ in GEOS.values())


class Ctx:
    def __init__(self, q, S, R):
        self.q, self.S, self.R, self.t = q, S, R, norm(q.question)
        self.geos = [g for g, (x, _, _) in GEOS.items() if S.has(x)]
        scot, ew = has(self.t, r"scotland|scottish"), has(self.t, r"england|wales")
        want = (["EW"] if ew or not scot else []) + (["SC"] if scot else [])
        self.geos = [g for g in want if g in self.geos] or self.geos
        yq = r"\b(20[0-4]\d|199\d)\b"
        years = [int(y) for y in re.findall(yq, q.question)] or [int(y) for y in re.findall(yq, q.context)]
        self.years = sorted(set(years)) or [None]
        self.year = max(y for y in self.years if y) if any(self.years) else None
        self.fuel = "electricity" if has(self.t, r"electric") and not has(self.t, r"\bgas\b") else "gas"

    def path(self, g):
        return str(self.S.path(GEOS[g][0]))

    def sid(self, g):
        return self.S.sid(GEOS[g][0])

    def table(self, g, fuel=None, dim=None):
        if dim is None:
            dim = next((d for d, p in DIMS if re.search(p, self.t)), "property type")
        t = D.find_table(self.path(g), fuel or self.fuel, dim)
        return t or D.find_table(self.path(g), fuel or self.fuel, "property type")

    def year_of(self, t):
        return self.year if self.year in t.years else max(t.years)

    def cats(self, t):
        labels = list(t.groups.get("count", {}))
        found = [lab for _, lab in D.label_matches(self.q.question, labels)]
        found += [b for b in D.bands_in(self.q.question, labels) if b not in found]
        return found

    def get(self, g, t, metric, label, year):
        """(value, address, displayed) and the ODS displayed text check, or None."""
        return D.value(self.path(g), t, metric, label, year)

    def ev(self, g, t, addrs, claim):
        return self.R.ev(self.sid(g), f"sheet {t.sheet}, cell{'s' if len(addrs) > 1 else ''} {', '.join(addrs)}", claim)

    def ods_check(self, g, t, addr_list):
        """Sentence confirming the ODS copy holds the same stored values (or naming the mismatch)."""
        if not self.S.has(GEOS[g][1]):
            return ""
        op = str(self.S.path(GEOS[g][1]))
        bad = []
        for a in addr_list:
            m = re.match(r"([A-Z]+)(\d+)", a)
            from ..core import col_index
            r0, c0 = int(m.group(2)) - 1, col_index(m.group(1))
            xv = D.cells(self.path(g))[t.sheet][r0][c0][0]
            od = D.ods_display(op, t.sheet, r0, c0)
            if od is None or not (od[0] == xv or (isinstance(xv, (int, float)) and isinstance(od[0], float) and abs(od[0] - xv) < 1e-9)):
                bad.append(a)
        if bad:
            return f" The ODS copy differs at {', '.join(bad)}; check before use."
        return f" The ODS copy (sheet {D.ods_sheet(t.sheet)}) holds the same stored values; it is the same table, not a second observation."


def _kwh(v):
    return f"{fmt(v, 1)} kWh"


def _stats(c: Ctx, g, t, labels, year, metrics=("count", "mean", "median")):
    """{label: {metric: (value, addr, disp)}} for the labels present."""
    out = {}
    for lab in labels:
        out[lab] = {m: c.get(g, t, m, lab, year) for m in metrics}
    return out


def _desc(c, g, t, lab, m, val):
    v, a, disp = val
    if not isinstance(v, (int, float)):
        return f"{lab} {m}: {v} (cell {a})"
    if m == "count":
        return f"{lab} dwellings in sample: {fmt(v, 0)} (cell {a})"
    fuel = "electricity" if "electricity" in t.title.lower() else "gas"
    return f"{lab} {m} {fuel} consumption: {_kwh(v)} (stored {v!r}; displayed {disp}; cell {a})"


def _cat_lines(c: Ctx, g, t, labels, year, metrics=("count", "mean", "median")):
    st = _stats(c, g, t, labels, year, metrics)
    addrs = [x[1] for lab in st for x in st[lab].values() if x]
    claim = "; ".join(f"{lab} " + ", ".join(f"{m} {fmt(x[0], 1 if m != 'count' else 0) if isinstance(x[0], (int, float)) else x[0]}"
                                            for m, x in st[lab].items() if x) for lab in st)[:130]
    tag = c.ev(g, t, addrs, f"{year} {claim}") if addrs else None
    lines = [f"{GEOS[g][2]}, {year}, {t.sheet} ({t.title.split('[')[0].strip()}): " +
             "; ".join(_desc(c, g, t, lab, m, x) for lab in st for m, x in st[lab].items() if x) + (f" [{tag}]" if tag else "")]
    return st, lines, addrs


def _num(x):
    return x[0] if x and isinstance(x[0], (int, float)) else None


# ---------------------------------------------------------------- skills
def sk_lookup(c: Ctx, labels=None, metrics=("count", "mean", "median")):
    for g in c.geos:
        t = c.table(g)
        ys = [y for y in c.years if y in t.years] or [c.year_of(t)]
        labs = labels or c.cats(t) or ["All dwellings"]
        sts = {}
        for y in ys:
            sts[y], lines, addrs = _cat_lines(c, g, t, labs, y, metrics)
            for ln in lines:
                c.R.fact(ln + c.ods_check(g, t, addrs[:3]))
        if len(ys) == 2:
            for lab in labs:
                for m in ("mean", "median"):
                    a, b = _num(sts[ys[0]][lab].get(m)), _num(sts[ys[1]][lab].get(m))
                    if a and b:
                        c.R.fact(f"{GEOS[g][2]} {lab} {m}: {ys[0]} {_kwh(a)} -> {ys[1]} {_kwh(b)}, change {fmt(b - a, 1)} kWh "
                                 f"({fmt((b - a) / a * 100, 2)}%, {ys[0]} baseline).")
        _table_notes(c, g, t)


def sk_mean_median(c: Ctx):
    for g in c.geos:
        t = c.table(g)
        y = c.year_of(t)
        for lab in c.cats(t) or ["All dwellings"]:
            n, mean, med = (c.get(g, t, m, lab, y) for m in ("count", "mean", "median"))
            if not (_num(mean) and _num(med)):
                continue
            tag = c.ev(g, t, [mean[1], med[1]] + ([n[1]] if n else []), f"{y} {lab} {c.fuel}: mean {fmt(mean[0], 1)}, median {fmt(med[0], 1)} kWh")
            pct = (mean[0] / med[0] - 1) * 100
            c.R.fact(f"{GEOS[g][2]} {y} {c.fuel} sample, {lab} ({fmt(n[0], 0) if _num(n) else '?'} dwellings): mean = {_kwh(mean[0])}, "
                     f"median = {_kwh(med[0])}; the mean is {fmt(mean[0] - med[0], 1)} kWh higher, i.e. {fmt(pct, 2)}% above the median "
                     f"(mean/median = {fmt(mean[0] / med[0], 4)}) [{tag}].")
            if len(c.cats(t) or ["All dwellings"]) == 1:
                A.ans_mean_median(c, g, y, lab, _num(n), mean[0], med[0])
        c.R.fact("Interpretation: a mean above the median shows a right-skewed distribution (a minority of high users pull the mean up), "
                 "so the median is the better description of 'typical' use; the mean is the figure to multiply by dwelling counts for totals.")
    _guide_note(c, r"means, medians")


def sk_compare_cats(c: Ctx):
    metric = "median" if has(c.t, r"median") and not has(c.t, r"mean|average") else "mean"
    for g in c.geos:
        t = c.table(g)
        y = c.year_of(t)
        labs = c.cats(t)
        if len(labs) < 2:
            continue
        a, b = labs[0], labs[1]
        va, vb = c.get(g, t, metric, a, y), c.get(g, t, metric, b, y)
        if not (_num(va) and _num(vb)):
            continue
        tag = c.ev(g, t, [va[1], vb[1]], f"{y} {metric} {c.fuel}: {a} {fmt(va[0], 1)}, {b} {fmt(vb[0], 1)} kWh")
        c.R.fact(f"{GEOS[g][2]} {y} {c.fuel} sample {metric}s: {a} = {_kwh(va[0])} (displayed {va[2]}), {b} = {_kwh(vb[0])} (displayed {vb[2]}) [{tag}]. "
                 f"Difference {a} minus {b} = {fmt(va[0] - vb[0], 1)} kWh; ratio {a}/{b} = {fmt(va[0] / vb[0], 2)} "
                 f"(unrounded {va[0] / vb[0]:.4f}); {a} is {fmt((va[0] / vb[0] - 1) * 100, 2)}% higher.")
        if len(labs) == 2:
            A.ans_compare_cats(c, g, t, y, metric, a, va[0], b, vb[0])
        _table_notes(c, g, t)


def sk_compare_geo(c: Ctx):
    metric = "median" if has(c.t, r"median") and not has(c.t, r"mean|average") else "mean"
    base = "SC" if re.search(r"(against|versus|vs\.?|relative to|compared (?:with|to)|baseline)\s+(the\s+)?scot", c.t) else "EW"
    vals, info = {}, {}
    for g in ("EW", "SC"):
        if g not in c.geos:
            return
        t = c.table(g)
        y = c.year_of(t)
        labs = c.cats(t) or ["All dwellings"]
        v = c.get(g, t, metric, labs[0], y)
        n = c.get(g, t, "count", labs[0], y)
        if not _num(v):
            return
        tag = c.ev(g, t, [v[1]] + ([n[1]] if n else []), f"{GEOS[g][2]} {y} {labs[0]} {metric} {c.fuel} {fmt(v[0], 1)} kWh")
        vals[g], info[g] = v[0], (labs[0], y, v[0])
        c.R.fact(f"{GEOS[g][2]} {y} {c.fuel} sample, '{labs[0]}' {metric} = {_kwh(v[0])} (displayed {v[2]}; "
                 f"{fmt(n[0], 0) if _num(n) else '?'} dwellings; {t.sheet} cell {v[1]}) [{tag}].")
        cats = [lab for lab in t.groups.get("count", {}) if lab not in ("Unknown",)]
        c.R.note(f"{GEOS[g][2]} property-type columns ({t.sheet}): {', '.join(cats)}.")
    other = "SC" if base == "EW" else "EW"
    d = vals[other] - vals[base]
    c.R.fact(f"{GEOS[other][2]} minus {GEOS[base][2]} = {fmt(d, 1)} kWh; {GEOS[other][2]} is {fmt(d / vals[base] * 100, 2)}% "
             f"{'higher' if d > 0 else 'lower'} than {GEOS[base][2]} (baseline {GEOS[base][2]}).")
    A.ans_compare_geo(c, metric, base, other, info)
    c.R.note("Comparability: the two workbooks are separate geographic publications with different property-type categories "
             "(listed above) and different population bases (Cover sheet, Methodology): category boundaries are not identical.")
    for g in ("EW", "SC"):
        hit = D.find_text(c.path(g), "Cover sheet", r"used as the population")
        if hit:
            tag = c.R.ev(c.sid(g), f"sheet Cover sheet, cell {hit[0]}", f"{GEOS[g][2]} population base: {hit[1][:75]}")
            c.R.note(f"{GEOS[g][2]} methodology (Cover sheet {hit[0]}) [{tag}]: {hit[1][:260]}")
    _guide_note(c, r"separate geographic")


def sk_weighted_mean(c: Ctx):
    for g in c.geos:
        t = c.table(g)
        y = c.year_of(t)
        labs = c.cats(t)
        if len(labs) < 2:
            continue
        rows = [(lab, c.get(g, t, "count", lab, y), c.get(g, t, "mean", lab, y)) for lab in labs]
        if not all(_num(n) and _num(m) for _, n, m in rows):
            c.R.fact(f"Some groups have no data for {y}: " + ", ".join(f"{lab} count {n and n[0]}, mean {m and m[0]}" for lab, n, m in rows))
            continue
        tag = c.ev(g, t, [x[1] for _, n, m in rows for x in (n, m)],
                   f"{y} {c.fuel} counts and means for " + ", ".join(labs))
        N = sum(n[0] for _, n, _ in rows)
        E = sum(n[0] * m[0] for _, n, m in rows)
        parts = "; ".join(f"{lab}: {fmt(n[0], 0)} dwellings x {_kwh(m[0])} = {fmt(n[0] * m[0], 0)} kWh" for lab, n, m in rows)
        c.R.fact(f"{GEOS[g][2]} {y} {c.fuel} sample, count-weighted combined mean of {' + '.join(labs)}: {parts} [{tag}]. "
                 f"Combined: {fmt(E, 0)} kWh / {fmt(N, 0)} dwellings = {_kwh(E / N)} (unrounded {E / N:.4f}); it represents {fmt(N, 0)} dwellings.")
        A.ans_weighted_mean(c, g, t, y, [(lab, n[0], m[0]) for lab, n, m in rows], E, N)
        c.R.note("A dwelling-count-weighted average of group means is the exact mean of the combined group; "
                 "the same weighting does not give a combined median.")
        _table_notes(c, g, t)


def sk_median_combine(c: Ctx):
    for g in c.geos:
        t = c.table(g)
        y = c.year_of(t)
        labs = c.cats(t)
        if len(labs) < 2:
            continue
        rows = [(lab, *(c.get(g, t, m, lab, y) for m in ("count", "mean", "median"))) for lab in labs]
        if not all(_num(n) and _num(md) for _, n, _, md in rows):
            continue
        tag = c.ev(g, t, [x[1] for r in rows for x in r[1:]], f"{y} {c.fuel} counts, means, medians: " + ", ".join(labs))
        N = sum(r[1][0] for r in rows)
        wmed = sum(r[1][0] * r[3][0] for r in rows) / N
        wmean = sum(r[1][0] * r[2][0] for r in rows) / N
        lo, hi = min(r[3][0] for r in rows), max(r[3][0] for r in rows)
        c.R.fact(f"{GEOS[g][2]} {y} {c.fuel} sample: " + "; ".join(
            f"{lab}: {fmt(n[0], 0)} dwellings, mean {_kwh(mn[0])}, median {_kwh(md[0])}" for lab, n, mn, md in rows) + f" [{tag}].")
        c.R.fact(f"Verdict: No. Weighting the published medians by dwelling counts gives {_kwh(wmed)}, but that is only a weighted "
                 f"average of medians, not the median of the {fmt(N, 0)} combined dwellings. The exact combined median needs the "
                 f"underlying distribution (dwelling-level consumption, or a fine frequency distribution), which these headline tables do not publish.")
        c.R.fact(f"What the tables do support: the combined median must lie between the two group medians ({_kwh(lo)} to {_kwh(hi)}); "
                 f"and the exact combined MEAN is the count-weighted mean of the means = {_kwh(wmean)}.")
        A.ans_median_combine(c, g, t, y, [(lab, n[0], mn[0], md[0]) for lab, n, mn, md in rows], N, wmed, wmean, lo, hi)
        hit = D.find_text(c.path(g), "Cover sheet", r"property level")
        if hit:
            c.R.note(f"Cover sheet {hit[0]} lists a separate NEED product: '{hit[1]}' (not supplied here).")
    _guide_note(c, r"means, medians")


def sk_sample_energy(c: Ctx):
    for g in c.geos:
        t = c.table(g)
        y = c.year_of(t)
        lab = (c.cats(t) or ["All dwellings"])[0]
        n, m = c.get(g, t, "count", lab, y), c.get(g, t, "mean", lab, y)
        if not (_num(n) and _num(m)):
            continue
        tag = c.ev(g, t, [n[1], m[1]], f"{y} {lab}: {fmt(n[0], 0)} dwellings, mean {fmt(m[0], 1)} kWh {c.fuel}")
        E = n[0] * m[0]
        c.R.fact(f"{GEOS[g][2]} {y} {c.fuel} sample ({lab}): {fmt(n[0], 0)} dwellings x mean {_kwh(m[0])} = {fmt(E, 0)} kWh "
                 f"= {fmt(E / 1e6, 2)} GWh = {fmt(E / 1e9, 2)} TWh [{tag}].")
        A.ans_sample_energy(c, g, y, lab, n[0], m[0])
    if "SC" not in c.geos and c.S.has(GEOS["SC"][0]):
        c.R.note("The England and Wales workbook is used; Scotland is a separate geographic workbook and is not added in.")
    c.R.note("Scope: this is consumption represented by the matched, filtered sample only, not total domestic consumption of "
             "the country; the sample is a count of matched dwellings, not a population total.")
    _method_notes(c)


def sk_retrofit(c: Ctx):
    g = c.geos[0]
    t = c.table(g)
    y = c.year_of(t)
    labels = list(t.groups.get("count", {}))
    hits = D.label_matches(c.q.question, labels)
    pct = re.search(r"(\d+(?:\.\d+)?)\s*(?:%|per ?cent)", c.t)
    price = re.search(r"£\s*(\d+(?:\.\d+)?)\s*(?:per|/|a)\s*kwh", c.t)
    pence = re.search(r"(\d+(?:\.\d+)?)\s*p(?:ence)?\s*(?:per|/|a)\s*kwh", c.t)
    rows = []
    for pos, lab in hits:
        m = re.search(r"(\d[\d,]*)\s+(?:[a-z-]+\s+){0,2}$", c.t[:pos])
        mv = c.get(g, t, "mean", lab, y)
        if m and _num(mv):
            rows.append((lab, int(m.group(1).replace(",", "")), mv))
    if not rows:
        return sk_lookup(c)
    tag = c.ev(g, t, [mv[1] for _, _, mv in rows], f"{y} {c.fuel} means: " + ", ".join(f"{lab} {fmt(mv[0], 1)}" for lab, _, mv in rows))
    base = sum(k * mv[0] for _, k, mv in rows)
    c.R.fact(f"Published {GEOS[g][2]} {y} {c.fuel} means [{tag}]: " + "; ".join(
        f"{lab} {_kwh(mv[0])} (displayed {mv[2]}) x {k} homes = {fmt(k * mv[0], 1)} kWh" for lab, k, mv in rows)
        + f". Baseline total = {fmt(base, 1)} kWh = {fmt(base / 1000, 2)} MWh.")
    rate = float(price.group(1)) if price else (float(pence.group(1)) / 100 if pence else None)
    if pct and len(rows) == len(hits) and (rate is not None or not has(c.t, r"£|per kwh|pence")):
        A.ans_retrofit(c, g, t, y, [(lab, k, mv[0]) for lab, k, mv in rows], base, pct.group(1), float(pct.group(1)) / 100, rate)
    if pct:
        p = float(pct.group(1)) / 100
        sav = base * p
        line = f"A {pct.group(1)}% reduction saves {fmt(sav, 1)} kWh = {fmt(sav / 1000, 2)} MWh"
        if rate is not None:
            line += f"; at £{rate:g} per kWh that is £{fmt(sav * rate, 2)} (energy charge only)"
        c.R.fact(line + ".")
    c.R.note("Hypothetical estimate: applying published group means to a set of homes assumes each home uses the group mean; "
             "the means are sample statistics for the gas year, and standing charges and other costs are excluded.")


def sk_periods(c: Ctx):
    g = c.geos[0]
    p = c.path(g)
    for pat in (r"gas years? from", r"electricity years"):
        hit = D.find_text(p, "Cover sheet", pat)
        if hit:
            ex = re.search(r"the (?:gas|electricity) year .*", hit[1], re.I)  # claim states the dated period
            tag = c.R.ev(c.sid(g), f"sheet Cover sheet, cell {hit[0]}", (ex.group(0) if ex else hit[1])[:110])
            c.R.fact(f"{hit[1]} [{tag}]")
    hit = D.find_text(p, "Cover sheet", r"earlier gas years")
    if hit:
        older = [tx for a, tx in D.text_rows(p, "Cover sheet") if tx.startswith("- ")]
        c.R.note(f"Earlier gas years (Cover sheet, from {hit[0]}): " + " ".join(older))
    c.R.fact("So neither series is a calendar year: the gas year runs mid-May to mid-May and the electricity year February to January.")
    A.ans_periods(c, g)


def sk_rounding(c: Ctx):
    for g in c.geos:
        p = c.path(g)
        for pat in (r"consumption values up to", r"sample sizes up to"):
            hit = D.find_text(p, "Cover sheet", pat)
            if hit:
                ex = re.search(r"(?:consumption values|sample sizes) up to .*", hit[1], re.I)  # claim states the rule
                tag = c.R.ev(c.sid(g), f"sheet Cover sheet, cell {hit[0]}", (ex.group(0) if ex else hit[1])[:120])
                m = re.search(r"up to (\d{4}).*from (\d{4})", hit[1])
                c.R.fact(f"{GEOS[g][2]} rule: {hit[1]} [{tag}]" + (f" (rounded through {m.group(1)}; unrounded from {m.group(2)})" if m else ""))
        t = c.table(g)
        ys = [y for y in c.years if y and y in t.years] or [min(t.years), max(t.years)]
        vals = {}
        for y in ys:
            m = c.get(g, t, "mean", "All dwellings", y)
            if m and _num(m):
                vals[y] = (m[0], m[2])
                tag = c.ev(g, t, [m[1]], f"{y} all-dwellings mean {c.fuel} stored {m[0]!r}"[:88])
                c.R.fact(f"{GEOS[g][2]} {y} All dwellings mean {c.fuel}: stored {m[0]!r}, displayed {m[2]} [{tag}].")
        A.ans_rounding(c, g, vals)
    if not has(c.t, r"scotland|scottish|england|wales") and "SC" not in c.geos and c.S.has(GEOS["SC"][0]):
        hit = D.find_text(str(c.S.path(GEOS["SC"][0])), "Cover sheet", r"consumption values up to")
        if hit:
            c.R.note(f"The Scotland workbook states its own rule (Cover sheet {hit[0]}): {hit[1]}")
    c.R.fact("Verdict: showing both years with the same long decimals would imply false precision for the rounded years; "
             "the rounded-year values are only accurate to the rounding unit stated in the rule above.")


def sk_band_gap(c: Ctx):
    for g in c.geos:
        t = c.table(g, dim="floor area")
        if not t:
            continue
        y = c.year_of(t)
        labs = c.cats(t)
        st, lines, addrs = _cat_lines(c, g, t, labs or ["All dwellings"], y)
        for ln in lines:
            c.R.fact(ln)
        for lab in labs:
            if not _num(st[lab].get("mean")):
                c.R.fact(f"No separate {y} value for '{lab}': the cell shows {st[lab]['mean'][0] if st[lab]['mean'] else 'nothing'}.")
            b = D.band_bounds(lab)
            if b and b[1] == float("inf"):
                c.R.fact(f"'{lab}' covers every dwelling above {b[0] - 1} m² (no upper limit), so it is not a mean for a narrower band inside it.")
        A.ans_band_gap(c, g, t, y, labs, st)
        _table_notes(c, g, t, force=True)


def sk_sample_diff(c: Ctx):
    for g in c.geos:
        tg, te = c.table(g, "gas"), c.table(g, "electricity")
        y = c.year_of(tg)
        ng, ne = c.get(g, tg, "count", "All dwellings", y), c.get(g, te, "count", "All dwellings", y)
        if not (_num(ng) and _num(ne)):
            continue
        a = c.ev(g, tg, [ng[1]], f"{y} gas sample, all dwellings: {fmt(ng[0], 0)}")
        b = c.ev(g, te, [ne[1]], f"{y} electricity sample, all dwellings: {fmt(ne[0], 0)}")
        c.R.fact(f"{GEOS[g][2]} {y}: electricity sample {fmt(ne[0], 0)} dwellings [{b}] minus gas sample {fmt(ng[0], 0)} [{a}] "
                 f"= {fmt(ne[0] - ng[0], 0)} dwellings ({fmt((ne[0] - ng[0]) / ng[0] * 100, 2)}% more).")
        A.ans_sample_diff(c, g, y, ng[0], ne[0])
    c.R.fact("Verdict: No, the difference is not the number of homes without gas. Both are matched and filtered samples, "
             "not population counts; each fuel has its own matching success, consumption range filter and exclusions.")
    _method_notes(c)
    _guide_note(c, r"sample counts")


def sk_subtotals(c: Ctx):
    for g in c.geos:
        t = c.table(g, dim="property type")
        y = c.year_of(t)
        labels = list(t.groups["count"])
        get = {lab: c.get(g, t, "count", lab, y) for lab in labels}
        num = {lab: v[0] for lab, v in get.items() if _num(v)}
        tot = num.get("All dwellings")
        addrs = [get[lab][1] for lab in labels if get[lab]]
        tag = c.ev(g, t, [get["All dwellings"][1]], f"{y} {c.fuel} sample, All dwellings: {fmt(tot or 0, 0)}")
        subs0 = D.subtotal_structure(labels)
        if subs0:  # one locator per subtotal with its components, so each stated figure has a cell
            for sub, comps in subs0:
                cl = [x for x in [*comps, sub] if get.get(x)]
                c.ev(g, t, [get[x][1] for x in cl], f"{y} {sub} {fmt(num.get(sub, 0), 0)} = " + " + ".join(f"{x} {fmt(num[x], 0)}" for x in comps if x in num))
        c.R.fact(f"{GEOS[g][2]} {y} {c.fuel} sample total (All dwellings, {t.sheet} {get['All dwellings'][1]}) = {fmt(tot, 0)} dwellings [{tag}].")
        subs, sub_info = [], []
        for sub, comps in D.subtotal_structure(labels):
            s = sum(num.get(x, 0) for x in comps)
            subs.append(sub)
            sub_info.append((sub, num.get(sub, 0), [(x, num.get(x, 0)) for x in comps]))
            c.R.fact(f"'{sub}' = {fmt(num.get(sub, 0), 0)} = sum of {' + '.join(f'{x} {fmt(num[x], 0)}' if x in num else f'{x} [{get[x][0]}]' for x in comps)} "
                     f"= {fmt(s, 0)} ({'matches' if abs(s - num.get(sub, 0)) < 0.5 else 'does not match'}).")
        if subs:
            st = sum(num.get(s, 0) for s in subs)
            rest = [lab for lab in labels if lab not in subs and lab != "All dwellings" and not any(lab in cs for _, cs in D.subtotal_structure(labels))]
            c.R.fact(f"{' + '.join(subs)} = {fmt(st, 0)}" + (f"; other columns: " + ", ".join(f"{x} = {get[x][0]}" for x in rest) if rest else "")
                     + f"; All dwellings = {fmt(tot, 0)} ({'equal' if abs(st - tot) < 0.5 else 'difference ' + fmt(tot - st, 0)}).")
            naive = sum(v for lab, v in num.items() if lab != "All dwellings")
            c.R.fact(f"Adding every property-type column including the subtotals gives {fmt(naive, 0)}, which double-counts: "
                     f"the subtotal columns are already sums of the detailed columns (overstated by {fmt(naive - tot, 0)}).")
            if tot:
                A.ans_subtotals(c, g, y, tot, sub_info, [(x, get[x][0] if get[x] else None) for x in rest], naive)
    _guide_note(c, r"nested subtotals")


def overview(c: Ctx):
    for g in c.geos:
        for fuel in ("gas", "electricity"):
            t = c.table(g, fuel, "property type")
            if t:
                y = c.year_of(t)
                st, lines, _ = _cat_lines(c, g, t, ["All dwellings"], y)
                c.R.fact(f"[{fuel}] " + lines[0])
    sk_periods(c)
    _method_notes(c)


SKILLS = (
    (lambda t: has(t, r"calendar|what dates|dates? .*cover|which (months|period)"), sk_periods),
    (lambda t: has(t, r"round|precision|decimal"), sk_rounding),
    (lambda t: has(t, r"median", r"weight|combin|together|pool"), sk_median_combine),
    (lambda t: has(t, r"mean|average", r"combin|weight|pool|together") and not has(t, r"median"), sk_weighted_mean),
    (lambda t: has(t, r"\bmean", r"median") and not has(t, r"weight|combin|together"), sk_mean_median),
    (lambda t: has(t, r"hypothetical|retrofit|sav(e|ing)", r"£|per kwh|%|homes"), sk_retrofit),
    (lambda t: has(t, r"\btwh\b|represented by|total (gas |electricity )?consumption"), sk_sample_energy),
    (lambda t: has(t, r"scotland|scottish", r"england|wales"), sk_compare_geo),
    (lambda t: has(t, r"how much more|difference|ratio|divided by|compare|versus") and not has(t, r"scotland|electricity sample|sample is bigger"), sk_compare_cats),
    (lambda t: has(t, r"over 200|over 250|\b201\b|\b250\b"), sk_band_gap),
    (lambda t: has(t, r"electricity sample|gas sample", r"bigger|larger|more|difference|no gas"), sk_sample_diff),
    (lambda t: has(t, r"subtotal|all houses|all flats|adding all|too large|double"), sk_subtotals),
)


def retrieve(q: Question, S: Sources, R: Retrieval) -> None:
    c = Ctx(q, S, R)
    fired = [fn for trig, fn in SKILLS if trig(c.t)]
    if sk_sample_diff in fired and sk_compare_cats in fired:
        fired.remove(sk_compare_cats)
    for fn in fired:
        fn(c)
    if not fired:
        sk_lookup(c) if any(c.cats(c.table(g)) for g in c.geos) else overview(c)
    if len(fired) != 1:  # composed answers only for a single, recognised question type
        R.answers.clear()
    _guide_note(c, r"alternative publisher representations|do not add")
