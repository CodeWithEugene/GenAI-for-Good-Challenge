"""historic-monthly.csv (legacy Civic Offices monthly table) checks, with legacy-metadata.json notes."""
import json
import re

from ..core import fmt, has, norm, pct_change
from . import _dublin_certificates_data as D

FILE = "historic-monthly.csv"


def _n(x) -> str:
    return f"{x:,.0f}" if x == int(x) else fmt(x)


def monthly(q, S, R, gnote, pct):
    sid, mon = S.sid(FILE), D.load_monthly(str(S.path(FILE)))
    text = norm(q.question)
    years = sorted({int(y) for y in re.findall(r"\b(19\d\d|20\d\d)\b", text)} & set(mon["years"])) or mon["years"]
    summ = {y: D.year_summary(mon, y) for y in mon["years"]}
    for y in years:
        s = summ[y]
        t = R.ev(sid, f"column {y}, rows January-December (lines {s['first_line']}-{s['last_line']})",
                 f"{y}: {len(s['populated'])} populated months, sum {_n(s['sum'])}")
        tt = R.ev(sid, f"row Totals (line {s['totals_line']}), column {y}",
                  f"{y} Totals = {_n(s['totals_row']) if s['totals_row'] is not None else 'blank'}")
        tot = "blank" if s["totals_row"] is None else _n(s["totals_row"])
        agree = ("" if s["totals_row"] is None else
                 "; agrees with the Totals row" if s["totals_row"] == s["sum"] else
                 f"; does NOT agree (difference {_n(s['sum'] - s['totals_row'])})")
        pk = s["peak"]
        R.fact(f"{y} column: {len(s['populated'])} of 12 months populated"
               + (f", blank months: {', '.join(s['blank'])}" if s["blank"] else " (a full column)")
               + f"; sum of populated months = {_n(s['sum'])}; Totals row = {tot}{agree}"
               + (f"; highest month: {pk[0]} = {_n(pk[2])}" if pk else "") + f" [{t}][{tt}].")
    if has(text, r"highest|peak|largest") and len(years) >= 2:
        pks = [summ[y]["peak"] for y in years]
        same = len({D.month_index(p[0]) for p in pks}) == 1
        for y, p in zip(years, pks):
            R.ev(sid, f"column {y}, row {p[0]} (line {p[1]})", f"{y} peak month {p[0]} = {_n(p[2])}")
        R.fact(("Same peak month: " if same else "No, the peak month moved: ")
               + "; ".join(f"{y} peak {p[0]} = {_n(p[2])}" for y, p in zip(years, pks)) + ".")
    m = re.search(r"(" + "|".join(D.MONTHS) + r")\s+(?:through|to|until|-)\s+(" + "|".join(D.MONTHS) + r")", text)
    partial = [y for y in years if summ[y]["blank"] and summ[y]["populated"]]
    if m:
        lo, hi = D.MONTHS.index(m.group(1)), D.MONTHS.index(m.group(2))
        _subtotals(R, sid, mon, years, lo, hi, pct)
    elif partial:
        for y in partial:
            idx = [D.month_index(lab) for lab, _, _ in summ[y]["populated"]]
            others = [z for z in years if z != y and not summ[z]["blank"]]
            if idx == list(range(min(idx), max(idx) + 1)) and others:
                _subtotals(R, sid, mon, sorted(others + [y]), min(idx), max(idx), pct)
            R.fact(f"{y} is a partial year ({len(summ[y]['populated'])} months, Totals row "
                   f"{'blank' if summ[y]['totals_row'] is None else _n(summ[y]['totals_row'])}), so its sum cannot be "
                   "reported as a full-year figure or as a full-year reduction against a 12-month year; only the same "
                   "months can be compared.")
    if S.has("legacy-metadata.json"):
        meta = json.loads(S.text("legacy-metadata.json"))["result"]
        notes = re.sub(r"\s+", " ", meta["notes"])
        first = re.search(r"The readings are available monthly[^.]*\.", notes)
        if has(text, r"catalog|november|2008|date"):
            t = R.ev(S.sid("legacy-metadata.json"), "result.notes and result['Date Range']",
                     f"monthly from November 2009; Date Range {meta.get('Date Range')}")
            R.note(f"Catalogue (legacy-metadata.json): \"{first.group(0) if first else notes[:200]}\" Date Range: "
                   f"{meta.get('Date Range')} [{t}]. The CSV nevertheless contains year columns "
                   f"{', '.join(map(str, mon['years']))}; the sources do not explain the mismatch, so no reason "
                   "should be guessed.")
        if has(text, r"co2|carbon|emission|tonne"):
            t = R.ev(S.sid("legacy-metadata.json"), "result.notes",
                     "dataset contains gas and electricity readings, electricity split by block")
            R.note(f"Catalogue (legacy-metadata.json): \"{notes[:330].strip()}...\" [{t}]")
    hdr = R.ev(sid, "header row (line 1) and row labels", "only year labels and month names; no unit or carrier")
    R.note(f"{FILE} has no title, unit or energy-carrier label: the header holds only year numbers and the rows only "
           f"month names (February is spelled 'Febuary') plus 'Totals' [{hdr}].")
    if has(text, r"co2|carbon|emission|tonne"):
        R.fact("No: the 2010 total cannot be converted straight to tonnes of CO2. Needed first: the unit of the "
               "values (e.g. kWh), which energy carrier they are (gas or electricity), which meter/blocks they cover, "
               "and an emission factor for that carrier and year. None of these is in the CSV, and no emission "
               "factor is supplied in these sources.")
        gnote(S, R, r"do not infer missing units")


def _subtotals(R, sid, mon, years, lo, hi, pct):
    rows = [(lab, line, v) for lab, line, v in mon["months"] if lo <= D.month_index(lab) <= hi]
    label = f"{D.MONTHS[lo].title()}-{D.MONTHS[hi].title()}"
    sub = {}
    for y in years:
        vals = [v[y] for _, _, v in rows]
        if any(x is None for x in vals):
            continue
        sub[y] = sum(vals)
        t = R.ev(sid, f"column {y}, rows {rows[0][0]}-{rows[-1][0]} (lines {rows[0][1]}-{rows[-1][1]})",
                 f"{label} {y} subtotal = {_n(sub[y])}")
        R.fact(f"{label} {y} subtotal = " + " + ".join(_n(v[y]) for _, _, v in rows) + f" = {_n(sub[y])} [{t}].")
    ys = sorted(sub)
    if len(ys) >= 2:
        a, b = ys[0], ys[-1]
        R.fact(f"{label} change {a} -> {b}: {_n(sub[b] - sub[a])} ({pct(pct_change(sub[b], sub[a]))} relative to {a}).")
