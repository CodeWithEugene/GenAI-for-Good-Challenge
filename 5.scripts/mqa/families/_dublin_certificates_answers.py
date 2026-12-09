"""Composed final answers (R.answer) for the dublin_certificates family.

Each composer recognises one question type by wording, recomputes from the loaded files and returns
without answering when it cannot compute every part (the model fallback then handles the question).
"""
import json
import re

from ..core import fmt, has, norm, numbers, pct_change
from . import _dublin_certificates_data as D

KIND = {"heat": "heating", "elec": "electricity", "both": "heating-plus-electricity"}
MONTHLY = "historic-monthly.csv"


def _pct(x) -> str:
    return ("+" if x > 0 else "") + fmt(x) + "%"


def _n(x) -> str:
    return f"{x:,.0f}" if x == int(x) else fmt(x)


def _join(items) -> str:
    items = list(items)
    return items[0] if len(items) == 1 else ", ".join(items[:-1]) + " and " + items[-1]


def _month(label) -> str:
    i = D.month_index(label)
    return D.MONTHS[i].title() if i >= 0 else label


def _val(v) -> str:
    x = D.num(v)
    return f"{x:,.0f}" if x is not None and x == int(x) and abs(x) >= 1000 else str(v).strip()


def _dir(x, up="rose", down="fell") -> str:
    return up if x > 0 else down if x < 0 else "stayed level"


# ---------------------------------------------------------------- historic-monthly.csv

def compose_monthly(q, S, R):
    mon = D.load_monthly(str(S.path(MONTHLY)))
    text = norm(q.question)
    years = sorted({int(y) for y in re.findall(r"\b(19\d\d|20\d\d)\b", text)} & set(mon["years"]))
    summ = {y: D.year_summary(mon, y) for y in mon["years"]}
    meta = json.loads(S.text("legacy-metadata.json"))["result"] if S.has("legacy-metadata.json") else None
    mnames = "|".join(D.MONTHS)
    rng = re.search(rf"({mnames})\s+(?:through|to|until|-)\s+({mnames})", text)

    if has(text, r"co2|carbon|emission|tonne") and len(years) == 1:
        s = summ[years[0]]
        total = s["totals_row"] if s["totals_row"] is not None else None
        if total is None:
            return
        cat = ("; the catalogue (legacy-metadata.json) says the dataset contains gas and electricity readings, "
               "with electricity split between blocks" if meta and re.search(r"gas and electricity", meta["notes"])
               else "")
        R.answer(f"No. The {years[0]} total in {MONTHLY} ({_n(total)}) carries no unit, no energy carrier (gas or "
                 f"electricity) and no meter or block label{cat}.")
        R.answer("Before converting we would need the unit of the values, which carrier and meter the figures "
                 "cover, and an emission factor for that carrier and year, none of which the supplied sources give; "
                 "Analysis.md says not to infer missing units from a file's title.")
        return

    if rng and len(years) == 2:
        lo, hi = D.MONTHS.index(rng.group(1)), D.MONTHS.index(rng.group(2))
        rows = [v for lab, _, v in mon["months"] if lo <= D.month_index(lab) <= hi]
        if len(rows) != hi - lo + 1 or any(v[y] is None for v in rows for y in years):
            return
        a, b = years
        sa, sb = sum(v[a] for v in rows), sum(v[b] for v in rows)
        label = f"{D.MONTHS[lo].title()} to {D.MONTHS[hi].title()}"
        R.answer(f"In {MONTHLY}, the {label} subtotal is {_n(sa)} for {a} and {_n(sb)} for {b}, a change of "
                 f"{_n(sb - sa)}, or {_pct(pct_change(sb, sa))} relative to {a}.")
        return

    if has(text, r"highest|peak") and len(years) == 2:
        pks = [summ[y]["peak"] for y in years]
        if any(p is None for p in pks):
            return
        same = D.month_index(pks[0][0]) == D.month_index(pks[1][0])
        R.answer(("Yes, the peak stayed in the same month: " if same else "No, the peak month moved: ")
                 + f"the highest monthly entry in {years[0]} was {_month(pks[0][0])} ({_n(pks[0][2])}) and in "
                 f"{years[1]} it was {_month(pks[1][0])} ({_n(pks[1][2])}).")
        return

    m = re.search(r"full (\d{4}) column", text)
    if m and int(m.group(1)) in summ:
        y = int(m.group(1))
        s = summ[y]
        full = not s["blank"]
        cat = ""
        if meta:
            f = re.search(r"available monthly from ([A-Z][a-z]+ \d{4})", re.sub(r"\s+", " ", meta["notes"]))
            if f:
                cat = (f"Although the catalogue (legacy-metadata.json) says monthly readings are available from "
                       f"{f.group(1)} (Date Range {meta.get('Date Range')}), ")
        start = ("Yes. " if full else "No. ") + (cat or "The file ")
        body = (f"{MONTHLY} has a {'full' if full else 'partial'} {y} column: {len(s['populated'])} of 12 months are "
                f"populated, totalling {_n(s['sum'])}")
        if s["totals_row"] is not None:
            body += (", which matches the Totals row" if s["totals_row"] == s["sum"]
                     else f", while the Totals row shows {_n(s['totals_row'])}")
        body += "."
        R.answer(start + body)
        R.answer("The supplied sources do not explain why the dates differ.")
        return

    partial = [y for y in years if summ[y]["blank"] and summ[y]["populated"]]
    if partial and has(text, r"populated|blank"):
        y = partial[0]
        s = summ[y]
        pop = [_month(lab) for lab, _, _ in s["populated"]]
        R.answer(f"In {MONTHLY}, {y} has {len(pop)} populated months ({_join(pop)}), summing to {_n(s['sum'])}; "
                 f"{_join([_month(b) for b in s['blank']])} are blank"
                 + (" and the Totals cell is empty." if s["totals_row"] is None else "."))
        refs = [z for z in years if z != y and not summ[z]["blank"]]
        if refs and has(text, r"full[- ]year|against|reduction|compare"):
            z = refs[0]
            idx = {D.month_index(lab) for lab, _, _ in s["populated"]}
            same = sum(v[z] for lab, _, v in mon["months"] if D.month_index(lab) in idx)
            c = pct_change(s["sum"], same)
            R.answer(f"No, its sum cannot be reported as a full-year reduction against {z} ({_n(summ[z]['sum'])}), "
                     f"because it covers only {len(pop)} months; over the same months {z} totalled {_n(same)}, so {y} "
                     f"was {fmt(abs(c))}% {'lower' if c < 0 else 'higher'} than {z} on a like-for-like basis.")
        return

    if len(years) == 1 and has(text, r"total") and has(text, r"add|recomput|check"):
        y = years[0]
        s = summ[y]
        if s["totals_row"] is None or s["blank"]:
            return
        agree = s["totals_row"] == s["sum"]
        R.answer(f"{'Yes' if agree else 'No'}. Adding the twelve monthly values for {y} in {MONTHLY} gives {_n(s['sum'])}, which "
                 + (f"agrees exactly with the Totals row ({_n(s['totals_row'])})." if agree else
                    f"does not agree with the Totals row ({_n(s['totals_row'])}); the difference is "
                    f"{_n(s['sum'] - s['totals_row'])}."))


# ---------------------------------------------------------------- GeoJSON

def compose_geo(q, S, R, files):
    if not has(q.question, r"map|locat|geometr"):
        return
    gs = [(n, D.load_geojson(str(S.path(n)))) for n in files]
    parts = _join([f"{n} has {g['n']} features" for n, g in gs])
    if all(g["geoms"] == 0 for _, g in gs):
        R.answer(f"No. {parts[0].upper() + parts[1:]}, but none of them has a usable geometry (every geometry is null, "
                 f"0 usable in each file) and no CRS is declared, so the buildings cannot be located on a map from "
                 f"these files.")
        R.answer("Analysis.md warns not to infer missing geometries from a file extension; coordinates or addresses "
                 "from another source would be needed.")
    elif all(g["geoms"] == g["n"] for _, g in gs):
        R.answer(f"Yes. {parts[0].upper() + parts[1:]}, and every feature has a geometry.")


# ---------------------------------------------------------------- certificate CSVs

def compose_certs(q, S, R, snaps, names, asked, common, kind):
    text = norm(q.question)
    years = sorted(snaps)
    fname = {y: snaps[y][0] for y in years}
    rows = {y: D.by_name(snaps[y][2]) for y in years}

    if has(text, r"\bids?\b|\bjoin") and len(names) == 1:
        return _ids(S, R, snaps, names[0])
    if has(text, r"co2|tonne|emission") and len(names) == 1 and len(asked) == 1:
        return _co2(R, rows, asked[0], names[0], text)
    if has(text, r"previous rating") and len(asked) == 1:
        return _prev(R, snaps, asked[0])
    if has(text, r"valid until|serial|calendar date|expir") and len(asked) == 1:
        return _valid(R, snaps, asked[0], text)
    if has(text, r"\d+(\.\d+)?\s*%") and has(text, r"\bcut|reduc") and len(asked) == 1:
        return _cut(R, snaps, asked[0], text)
    if has(text, r"average|mean") and len(asked) == 2:
        return _means(R, snaps, asked, common, text)
    if has(text, r"how many") and has(text, r"all three|appear in all|common|in every"):
        return _counts(S, R, snaps, common, text)
    if has(text, r"proxy|annuali") and has(text, r"every|listed row") and has(text, r"all three|common|present in all"):
        return _totals(R, snaps, asked, common, kind, text)
    if len(names) == 2 and len(asked) == 1 and has(text, r"proxy|annuali") and kind != "both":
        return _pair(R, snaps, asked[0], names, kind)
    if len(names) == 1 and len(asked) == 2 and all(names[0] in rows[y] for y in asked):
        if has(text, r"proxy|annuali"):
            return _change_proxy(S, R, snaps, asked, names[0], kind, text)
        if has(text, r"rating") and has(text, r"electric"):
            return _change_rating(R, snaps, asked, names[0], text)


def _ids(S, R, snaps, nm):
    years = sorted(snaps)
    rr = {y: D.by_name(snaps[y][2]).get(nm) for y in years}
    if any(r is None for r in rr.values()):
        return
    ids = {y: rr[y]["ID"] for y in years}
    if len(set(ids.values())) == 1:
        return
    R.answer(f"{nm} has ID " + _join([f"{ids[y]} in {snaps[y][0]}" for y in years]) + ".")
    others = sorted({(r["ID"], r["Building"], snaps[y][0]) for y in years for r in snaps[y][2]
                     if r["ID"] in set(ids.values()) and r["Building"] != nm})
    common_id = max(set(ids.values()), key=list(ids.values()).count)
    odd = [y for y in years if ids[y] != common_id]
    moved = [n for n in D.common_names({y: snaps[y][2] for y in years})
             if len({D.by_name(snaps[y][2])[n]["ID"] for y in years}) > 1]
    only = f", and {nm} is the only building whose ID changes" if moved == [nm] else ""
    if others:
        R.answer("The ID column is not a stable building key across snapshots: "
                 + _join([f"ID {i} belongs to {b} in {f}" for i, b, f in others])
                 + f", so joining on ID pairs {nm} with a different building.")
    else:
        R.answer(f"The ID column is not a stable building key across snapshots{only}: no snapshot gives these IDs to "
                 f"any other building, so an ID join fails to link the {_join([str(y) for y in odd])} {nm} row to the "
                 "other years, and any other building that appears in its place is an artefact of the join, not of "
                 "the data.")
    R.answer("Join on the exact Building name instead"
             + (", which Analysis.md defines as unique within each snapshot and uses for the common cohort."
                if S.has("Analysis.md") else "."))


def _co2(R, rows, y, nm, text):
    r = rows[y].get(nm)
    if not r or D.num(r["kgCO2 indicator"]) is None:
        return
    v = D.num(r["kgCO2 indicator"])
    quoted = [float(x) for x in re.findall(r"\d+\.\d+", text)]
    if quoted and not any(abs(x - v) < 1e-9 for x in quoted):
        return  # the question quotes a different value than the file holds
    R.answer(f"No. The {y} value for {nm} ({r['kgCO2 indicator']}) sits in a column labelled only \"kgCO2 indicator\", "
             f"so it is a kilogram-based indicator, not {r['kgCO2 indicator']} tonnes, and neither the file nor the "
             "metadata states its denominator, period or definition.")
    R.answer(f"Multiplying it by the {_val(r[D.AREA])} m² floor area would assume an undocumented kgCO2 per m² per "
             "year basis; what is missing is a published definition of the indicator (its unit basis, period and "
             "calculation method or emission factors), and Analysis.md says not to infer missing units or field "
             "definitions.")


def _prev(R, snaps, y):
    name, _, rr = snaps[y]
    blank = [r for r in rr if not r["Previous Rating"].strip()]
    if not blank:
        return
    desc = _join([f"{r['Building']} (ID {r['ID']}, current rating {r['Current Rating']})" for r in blank])
    R.answer(f"{desc} {'is the only' if len(blank) == 1 else 'are the'} {y} "
             f"entr{'y' if len(blank) == 1 else 'ies'} in {name} with an empty Previous Rating cell.")
    earlier = [z for z in sorted(snaps) if z < y]
    unseen = all(r["Building"] not in D.by_name(snaps[z][2]) for r in blank for z in earlier)
    tail = (f", and absence from {_join([snaps[z][0] for z in earlier])} only means it was not listed there"
            if earlier and unseen else "")
    R.answer("No, that establishes neither a first certificate nor a new building: a blank cell only shows the value "
             "is missing, and the files carry no data dictionary and no construction or first-certification dates"
             + tail + ".")


def _valid(R, snaps, y, text):
    serials = [x for x in numbers(text) if 20000 <= x <= 80000]
    if len(serials) != 1:
        return
    s = serials[0]
    if not any(D.num(r["Valid Until"]) == s for r in snaps[y][2]):
        return
    d = D.excel_date(s)
    ds = f"{d.day} {d:%B %Y}"
    R.answer(f"Under Analysis.md's Excel 1900-system convention (1899-12-30 plus the serial number of days, an explicit "
             f"analysis assumption rather than a publisher data dictionary), Valid Until {s:g} is {ds} ({d.isoformat()}).")
    if has(text, r"year") and d.year != y:
        R.answer(f"No, the certificate year is not itself the expiry date: {y} labels the snapshot ({snaps[y][0]}), "
                 f"while its Valid Until value converts to {ds}.")


def _cut(R, snaps, y, text):
    p = float(re.search(r"(\d+(?:\.\d+)?)\s*%", text).group(1))
    name, _, rr = snaps[y]
    top = max(rr, key=lambda r: D.proxy(r, "elec"))
    hi = max(rr, key=lambda r: D.num(r[D.ELEC]))
    pt = D.proxy(top, "elec")
    R.answer(f"Under a hypothetical {p:g}% electricity cut, {top['Building']} offers the largest annualised reduction in "
             f"{name}: {_val(top[D.AREA])} m² x {top[D.ELEC]} kWh/m²/yr = {fmt(pt)} kWh/yr, so {p:g}% is "
             f"{fmt(pt * p / 100)} kWh/yr.")
    if hi["Building"] == top["Building"]:
        R.answer(f"Yes, it is also the highest-intensity building, at {hi[D.ELEC]} kWh/m²/yr.")
    else:
        R.answer(f"No, it is not the highest-intensity building: {hi['Building']} has the highest electricity intensity "
                 f"at {hi[D.ELEC]} kWh/m²/yr, but its {_val(hi[D.AREA])} m² floor area gives a {p:g}% reduction of only "
                 f"{fmt(D.proxy(hi, 'elec') * p / 100)} kWh/yr.")


def _means(R, snaps, years, common, text):
    if has(text, r"common|all three|present in all|same buildings"):
        names, label = common, f"the {len(common)} buildings common to all {len(snaps)} files"
    elif has(text, r"every|all (listed )?rows"):
        names, label = None, "all listed rows"
    else:
        return
    a, b = years
    res = {}
    for y in years:
        rr = [D.by_name(snaps[y][2])[n] for n in names] if names else list(snaps[y][2])
        res[y] = (D.simple_mean(rr), D.weighted_mean(rr))
    ds, dw = res[b][0] - res[a][0], res[b][1] - res[a][1]
    R.answer(f"For {label}, the simple average electricity intensity {_dir(ds)} from {fmt(res[a][0])} kWh/m²/yr in {a} "
             f"to {fmt(res[b][0])} in {b} ({_pct(pct_change(res[b][0], res[a][0]))}), while the floor-area-weighted "
             f"average {_dir(dw)} from {fmt(res[a][1])} to {fmt(res[b][1])} kWh/m²/yr "
             f"({_pct(pct_change(res[b][1], res[a][1]))}).")
    if (ds > 0) == (dw > 0):
        R.answer("Yes, both averages tell the same story.")
    else:
        R.answer("No, they do not tell the same story: the simple mean gives each building one weight, whereas the "
                 "weighted mean is dominated by the largest floor areas, so the claim depends on which average is used.")


def _counts(S, R, snaps, common, text):
    years = sorted(snaps)
    n = {y: len({r["Building"] for r in snaps[y][2]}) for y in years}
    R.answer(_join([f"{snaps[y][0]} lists {n[y]} buildings" for y in years])
             + f", and {len(common)} buildings appear in all {len(years)}.")
    if not has(text, r"new"):
        return
    last = years[-1]
    earlier = set().union(*(D.by_name(snaps[y][2]) for y in years[:-1]))
    extra = [r for r in snaps[last][2] if r["Building"] not in earlier]
    if not extra:
        return
    prev = sum(1 for r in extra if r["Previous Rating"].strip())
    reasons = ["the files hold no construction, acquisition or opening dates"]
    if prev:
        reasons.append(f"{prev} of the {len(extra)} carry a Previous Rating (an earlier certificate rating)")
    if S.has("certificate-metadata.json"):
        notes = json.loads(S.text("certificate-metadata.json"))["result"]["notes"]
        m = re.search(r"for all [^.]*", notes)
        if m:
            reasons.append(f"the metadata describes the certificates as \"{m.group(0).strip()}\"")
    R.answer(f"No, the {len(extra)} extra {last} entries cannot be called newly built council properties: "
             + _join(reasons) + ".")


def _totals(R, snaps, years, common, kind, text):
    if len(years) != 2:
        return
    a, b = years
    tot = {}
    for label, names in (("all", None), ("common", common)):
        for y in years:
            rr = [D.by_name(snaps[y][2])[n] for n in names] if names else list(snaps[y][2])
            tot[label, y] = D.total_proxy(rr, kind)
    ca, cc = pct_change(tot["all", b], tot["all", a]), pct_change(tot["common", b], tot["common", a])
    extra = [r for r in snaps[b][2] if r["Building"] not in D.by_name(snaps[a][2])]
    verdict = ""
    if has(text, r"gone up|go up|increase|risen|rise"):
        verdict = ("Yes. " if cc > 0 and ca > 0 else "Only the raw all-rows total went up; like for like it did not. " if cc <= 0 < ca else
                   "Yes, like for like. " if ca <= 0 < cc else "No. ")
    R.answer(f"{verdict}Using every listed row, the {KIND[kind]} proxy went from {fmt(tot['all', a])} kWh/yr "
             f"({len(snaps[a][2])} rows, {a}) to {fmt(tot['all', b])} kWh/yr ({len(snaps[b][2])} rows, {b}), "
             f"{_pct(ca)}; using only the {len(common)} buildings present in all {len(snaps)} files it went from "
             f"{fmt(tot['common', a])} to {fmt(tot['common', b])} kWh/yr, {_pct(cc)}.")
    R.answer(f"The difference arises because the {b} file lists {len(extra)} buildings absent from the {a} file, "
             f"adding {fmt(D.total_proxy(extra, kind))} kWh/yr, so the all-rows comparison mixes in newly listed "
             "buildings, while the common cohort is the like-for-like comparison.")


def _pair(R, snaps, y, names, kind):
    rr = D.by_name(snaps[y][2])
    if any(n not in rr for n in names):
        return
    col = D.HEAT if kind == "heat" else D.ELEC
    a, b = (rr[n] for n in names)
    pa, pb = D.proxy(a, kind), D.proxy(b, kind)
    big, small = (a, b) if pa > pb else (b, a)
    R.answer(f"In {snaps[y][0]}, {a['Building']} has a {KIND[kind]} intensity of {a[col]} kWh/m²/yr on "
             f"{_val(a[D.AREA])} m², an annualised {KIND[kind]} proxy of {fmt(pa)} kWh/yr, while {b['Building']} has "
             f"{b[col]} kWh/m²/yr on {_val(b[D.AREA])} m², a proxy of {fmt(pb)} kWh/yr.")
    lower = D.num(big[col]) < D.num(small[col])
    R.answer(f"{big['Building']} therefore has the larger annualised {KIND[kind]} proxy"
             + (" despite its lower intensity, because the proxy multiplies intensity by floor area." if lower else "."))


def _change_proxy(S, R, snaps, years, nm, kind, text):
    a, b = years
    ra, rb = D.by_name(snaps[a][2])[nm], D.by_name(snaps[b][2])[nm]
    pa, pb = D.proxy(ra, kind), D.proxy(rb, kind)
    R.answer(f"{nm}'s {KIND[kind]} annualised proxy was {fmt(pa)} kWh/yr in {a} and {fmt(pb)} kWh/yr in {b} "
             f"(listed floor area x listed intensities), a change of {fmt(pb - pa)} kWh/yr or "
             f"{_pct(pct_change(pb, pa))} relative to {a}.")
    if has(text, r"retrofit|demonstrat|prove"):
        same = D.num(ra[D.AREA]) == D.num(rb[D.AREA])
        R.answer("No, that would not demonstrate a retrofit saving: "
                 + ("the floor area is unchanged, so the change comes only from certificate-listed intensities, and "
                    if same else "")
                 + "the snapshots contain no record of works, intervention dates or weather and occupancy "
                 "normalisation, and Analysis.md's proxies carry no claim of a measured intervention effect.")


def _change_rating(R, snaps, years, nm, text):
    a, b = years
    ra, rb = D.by_name(snaps[a][2])[nm], D.by_name(snaps[b][2])[nm]
    de = D.num(rb[D.ELEC]) - D.num(ra[D.ELEC])
    R.answer(f"{nm}'s current rating went from {ra['Current Rating']} in {a} to {rb['Current Rating']} in {b}, and its "
             f"electricity intensity {_dir(de)} from {ra[D.ELEC]} to {rb[D.ELEC]} kWh/m²/yr, a change of {fmt(de)} "
             f"kWh/m²/yr ({_pct(pct_change(D.num(rb[D.ELEC]), D.num(ra[D.ELEC])))}).")
    if has(text, r"rating alone|rating.*(amount|energy used)"):
        R.answer(f"No, the rating alone cannot tell us the amount of energy used: it is a band label the files do not "
                 f"define, and an amount needs the floor area ({_val(rb[D.AREA])} m²) times the intensities, which gives "
                 f"a heating-plus-electricity proxy of {fmt(D.proxy(ra, 'both'))} kWh/yr in {a} and "
                 f"{fmt(D.proxy(rb, 'both'))} kWh/yr in {b}.")
