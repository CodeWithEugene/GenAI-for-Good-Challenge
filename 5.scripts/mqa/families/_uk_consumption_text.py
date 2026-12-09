"""Source notes and composed final answers for uk_consumption.

Every value reaches these functions computed from the workbooks at run time; the templates are
general per question type. A composer returns without answering when the shape is not the one it
was written for, so the model fallback handles it.
"""
from __future__ import annotations

import re

from ..core import fmt, norm
from . import _uk_consumption_data as D
from ._uk_consumption_data import GEOS, GUIDE


def kwh(v):
    return f"{fmt(v, 1)} kWh"


def _geo(g):
    return GEOS[g][2]


def _q(lab, t=None):
    return f"'{lab}{' m²' if t is not None and D.band_bounds(lab) else ''}'"


def _join(xs):
    xs = list(xs)
    return xs[0] if len(xs) == 1 else ", ".join(xs[:-1]) + " and " + xs[-1]


def _one(c):
    return len(c.geos) == 1


def table_notes(c, g, t, force=False):
    nts = D.notes(c.path(g))
    for ref in re.findall(r"\[(note \d+)\]", norm(t.title)):
        key = ref.title()
        if key in nts:
            loc, txt = nts[key]
            tag = c.R.ev(c.sid(g), f"sheet {loc}", f"{key}: {txt[:130]}")
            c.R.note(f"{GEOS[g][2]} {t.sheet} cites {key} [{tag}]: {txt}")
    if t.coverage and force:
        c.R.note(f"{t.sheet} {t.coverage}.")


def method_notes(c):
    g = c.geos[0]
    for pat in (r"only properties to which", r"range of 100 kwh"):
        hit = D.find_text(c.path(g), "Cover sheet", pat)
        if hit:
            gr = re.search(r"gas consumption in the range of ([\d,]+ ?kWh to [\d,]+ ?kWh)", hit[1], re.I)
            er = re.search(r"electricity the permitted range is ([\d,]+ ?kWh to [\d,]+ ?kWh)", hit[1], re.I)
            claim = f"Permitted annual range: gas {gr.group(1)}; electricity {er.group(1)}" if gr and er else hit[1][:88]
            tag = c.R.ev(c.sid(g), f"sheet Cover sheet, cell {hit[0]}", claim)
            c.R.note(f"{GEOS[g][2]} methodology [{tag}]: {hit[1]}")


def guide_note(c, pat):
    if not c.S.has(GUIDE):
        return
    txt = re.sub(r"\s+", " ", c.S.text(GUIDE))
    sent = [s.strip() for s in re.split(r"(?<=\.)\s+", txt) if re.search(pat, norm(s))]
    if sent:
        raw = c.S.text(GUIDE)
        m = re.search(r"\s+".join(map(re.escape, sent[0].split()[:4])), raw)
        ln = raw[:m.start()].count("\n") + 1 if m else None
        tag = c.R.ev(c.S.sid(GUIDE), f"line {ln}" if ln else "text", sent[0][:88])
        c.R.note(f"SourceGuide [{tag}]: {' '.join(sent)}")


# ---------------------------------------------------------------- composed answers
def ans_mean_median(c, g, y, lab, n, mean, med):
    if not _one(c) or not mean > med:
        return
    who = f"{_q(lab)}, {fmt(n, 0)} dwellings" if n else _q(lab)
    c.R.answer(f"Typical use is best described by the median: in the {y} {_geo(g)} {c.fuel} sample ({who}) "
               f"the median is {kwh(med)} and the mean is {kwh(mean)}.")
    c.R.answer(f"The mean is {fmt(mean - med, 1)} kWh higher, i.e. {fmt((mean / med - 1) * 100, 2)}% above the median, "
               f"because a minority of high users pulls the mean up (a right-skewed distribution).")


def ans_compare_cats(c, g, t, y, metric, a, va, b, vb):
    if not _one(c):
        return
    d = va - vb
    how = "on average" if metric == "mean" else "at the median"
    c.R.answer(f"In the {y} {_geo(g)} {c.fuel} sample, the {metric} for {_q(a, t)} was {kwh(va)} against {kwh(vb)} for "
               f"{_q(b, t)}, so {_q(a, t)} used {fmt(abs(d), 1)} kWh {'more' if d > 0 else 'less'} {how}.")
    c.R.answer(f"{_q(a, t)} divided by {_q(b, t)} gives a ratio of {fmt(va / vb, 2)}.")


def ans_compare_geo(c, metric, base, other, info):
    (lb, yb, vb), (lo, yo, vo) = info[base], info[other]
    if norm(lb) != norm(lo) or yb != yo:
        return
    d = vo - vb
    c.R.answer(f"For the {_q(lo)} group in the {yo} {c.fuel} samples, the {metric} is {kwh(vo)} in {_geo(other)} and "
               f"{kwh(vb)} in {_geo(base)}.")
    c.R.answer(f"{_geo(other)} is therefore {fmt(abs(d) / vb * 100, 2)}% {'higher' if d > 0 else 'lower'} than "
               f"{_geo(base)} ({fmt(abs(d), 1)} kWh), with {_geo(base)} as the baseline.")
    c.R.answer("The two come from separate geographic workbooks with different population bases, so this compares matched "
               "sample means, not all homes.")


def ans_weighted_mean(c, g, t, y, rows, E, N):
    if not _one(c):
        return
    parts = _join(f"{_q(lab, t)} ({fmt(n, 0)} dwellings, mean {kwh(m)})" for lab, n, m in rows)
    c.R.answer(f"Combining {parts} by their dwelling counts gives a mean of {kwh(E / N)} for the {y} {_geo(g)} {c.fuel} sample.")
    c.R.answer(f"That combined mean represents {fmt(N, 0)} homes.")


def ans_median_combine(c, g, t, y, rows, N, wmed, wmean, lo, hi):
    if not _one(c):
        return
    parts = _join(f"{_q(lab, t)} {kwh(md)} for {fmt(n, 0)} dwellings" for lab, n, _, md in rows)
    c.R.answer(f"No. Weighting the published {y} {_geo(g)} {c.fuel} medians ({parts}) by dwelling counts gives {kwh(wmed)}, "
               f"but that is a weighted average of medians, not the median of the {fmt(N, 0)} combined dwellings.")
    c.R.answer(f"The exact combined median needs the underlying dwelling-level consumption distribution, which these headline "
               f"tables do not publish; they only show that it lies between {kwh(lo)} and {kwh(hi)}.")
    c.R.answer(f"By contrast, the combined mean can be computed exactly from the counts and means: {kwh(wmean)}.")


def ans_sample_energy(c, g, y, lab, n, m):
    if not _one(c):
        return
    E = n * m
    who = "" if lab == "All dwellings" else f" for {_q(lab)}"
    c.R.answer(f"The matched {y} {_geo(g)} {c.fuel} sample{who} of {fmt(n, 0)} dwellings with a mean of {kwh(m)} represents "
               f"about {fmt(E / 1e9, 2)} TWh ({fmt(E, 0)} kWh).")
    c.R.answer(f"This estimate covers only that matched, filtered sample, not total domestic {c.fuel} consumption in {_geo(g)}.")


def ans_retrofit(c, g, t, y, rows, base, pct_str, p, rate):
    sav = base * p
    items = _join(f"{k} {_q(lab, t)} homes at {kwh(m)}" for lab, k, m in rows)
    c.R.answer(f"Using the published {y} {_geo(g)} {c.fuel} means, {items} use {fmt(base, 1)} kWh ({fmt(base / 1000, 2)} MWh) in total.")
    s = f"A {pct_str}% reduction would save {fmt(sav / 1000, 2)} MWh ({fmt(sav, 1)} kWh)"
    if rate is not None:
        s += f", worth £{fmt(sav * rate, 2)} at £{rate:g} per kWh, excluding other charges"
    c.R.answer(s + ".")


def ans_periods(c, g):
    found = {}
    for _, tx in D.text_rows(c.path(g), "Cover sheet"):
        if m := re.search(r"\b(gas|electricity) year (\d{4}) refers to the period (.+?)\.?$", tx.strip(), re.I):
            found[m.group(1).lower()] = (int(m.group(2)), m.group(3).strip())
    if set(found) != {"gas", "electricity"} or found["gas"][0] != found["electricity"][0]:
        return
    yr = found["gas"][0]
    if (c.year and c.year != yr) or any(p.lower().startswith("january") for _, p in found.values()):
        return
    c.R.answer(f"They are not calendar-year {yr} figures: the gas year {yr} covers {found['gas'][1]}, and the electricity year "
               f"{yr} covers {found['electricity'][1]}.")


def ans_rounding(c, g, vals):
    if not _one(c):
        return
    p = c.path(g)
    cons, size = D.find_text(p, "Cover sheet", r"consumption values up to"), D.find_text(p, "Cover sheet", r"sample sizes up to")
    m = re.search(r"up to (\d{4}) are rounded to the nearest ([\d,]+) ?kwh and are provided unrounded from (\d{4})", norm(cons[1])) if cons else None
    if not m:
        return
    y1, r, y2 = int(m.group(1)), m.group(2), int(m.group(3))
    early = [y for y in vals if y <= y1]
    late = [y for y in vals if y >= y2]
    if not early or not late:
        return
    ms = re.search(r"rounded to the nearest ([\d,]+)", norm(size[1])) if size else None
    extra = f" (sample sizes up to {y1} are rounded to the nearest {ms.group(1)})" if ms else ""
    ye, yl = min(early), max(late)
    (ve, _), (vl, dl) = vals[ye], vals[yl]
    c.R.answer(f"No: the publication says consumption values up to {y1} are rounded to the nearest {r} kWh and are provided "
               f"unrounded from {y2} onwards{extra}, so the rule changed with the {y2} figures.")
    c.R.answer(f"The {ye} values therefore carry no real decimal precision (the {_geo(g)} all-dwellings mean {c.fuel} for {ye} is "
               f"stored as {fmt(ve, 0)} kWh), whereas {yl} values are stored unrounded (e.g. {kwh(vl)} to one decimal, displayed as {dl}), so "
               f"showing both years with the same long decimals would imply false precision.")


def ans_band_gap(c, g, t, y, labs, st):
    if not _one(c):
        return
    missing = [lab for lab in labs if st[lab].get("mean") and not isinstance(st[lab]["mean"][0], (int, float))]
    if not missing:
        return
    marker = st[missing[0]]["mean"][0]
    c.R.answer(f"No: the {y} {_geo(g)} {c.fuel} floor-area table has no separate value for {_join(_q(x, t) for x in missing)}; "
               f"the cells show {marker}.")
    nts = D.notes(c.path(g))
    for ref in re.findall(r"\[(note \d+)\]", norm(t.title)):
        if ref.title() in nts:
            c.R.answer(f"{ref.title()} of the workbook explains: {nts[ref.title()][1]}")
    for lab in labs:
        b, mv, nv = D.band_bounds(lab), st[lab].get("mean"), st[lab].get("count")
        if b and b[1] == float("inf") and mv and isinstance(mv[0], (int, float)):
            n = f" ({fmt(nv[0], 0)} dwellings)" if nv and isinstance(nv[0], (int, float)) else ""
            c.R.answer(f"The {_q(lab, t)} mean of {kwh(mv[0])}{n} covers every dwelling above {b[0] - 1} m² with no upper limit, "
                       f"so it does not answer the narrower {_join(_q(x, t) for x in missing)} question.")


def ans_sample_diff(c, g, y, ng, ne):
    if not _one(c):
        return
    d = ne - ng
    hit = D.find_text(c.path(g), "Cover sheet", r"range of 100 kwh")
    gr = re.search(r"gas consumption in the range of ([\d,]+ ?kWh to [\d,]+ ?kWh)", hit[1], re.I) if hit else None
    er = re.search(r"electricity the permitted range is ([\d,]+ ?kWh to [\d,]+ ?kWh)", hit[1], re.I) if hit else None
    rng = f" ({gr.group(1)} for gas, {er.group(1)} for electricity)" if gr and er else ""
    c.R.answer(f"The {y} {_geo(g)} electricity sample has {fmt(ne, 0)} dwellings and the gas sample {fmt(ng, 0)}, so the "
               f"electricity sample is {fmt(abs(d), 0)} dwellings {'larger' if d > 0 else 'smaller'}.")
    c.R.answer(f"No, that difference does not tell us how many homes have no gas: both are matched and filtered samples rather than "
               f"counts of all homes, and each fuel has its own meter matching, permitted consumption range{rng} and exclusions "
               f"of imputed or incomplete records.")


def ans_subtotals(c, g, y, tot, subs, rest, naive):
    """subs: [(subtotal label, value, [(component, value)])]; rest: [(label, cell value)] outside the subtotals."""
    if not _one(c) or not subs or any(isinstance(v, (int, float)) and v for _, v in rest):
        return
    if any(abs(v - sum(x for _, x in comps)) > 0.5 for _, v, comps in subs) or abs(sum(v for _, v, _ in subs) - tot) > 0.5:
        return
    c.R.answer(f"The actual {y} {_geo(g)} {c.fuel}-sample total is {fmt(tot, 0)} dwellings, the 'All dwellings' column.")
    c.R.answer("; ".join(f"{_q(s)} ({fmt(v, 0)}) is the sum of {_join(_q(x) for x, _ in comps)}" for s, v, comps in subs) + ".")
    gap = f" (the {_join(_q(x) for x, _ in rest)} column shows {rest[0][1]})" if rest else ""
    c.R.answer(f"Together they make {fmt(sum(v for _, v, _ in subs), 0)}, which equals the total{gap}; adding every column "
               f"including the subtotals counts those dwellings twice and gives {fmt(naive, 0)} instead of {fmt(tot, 0)}.")
