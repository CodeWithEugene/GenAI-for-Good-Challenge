"""Dublin City Council display energy certificate snapshots (certificates-YYYY.csv / .geojson),
the legacy Civic Offices monthly table (historic-monthly.csv), CKAN metadata and Analysis.md conventions.

Analysis.md conventions: cohorts by exact building name; annualised proxy = floor area x intensity;
weighted electricity mean = sum(area x elec)/sum(area); percentage change on the earlier period;
compute before rounding, report two decimals; Valid Until = 1899-12-30 + serial days (analysis assumption).
"""
import json
import re

from ..core import Question, Retrieval, Sources, fmt, has, norm, numbers, pct_change
from . import _dublin_certificates_data as D
from ._dublin_certificates_monthly import monthly
from ._dublin_certificates_answers import compose_certs, compose_geo, compose_monthly

CERT = re.compile(r"^certificates-(\d{4})\.csv$")
GEO = re.compile(r"^certificates-(\d{4})\.geojson$")
KIND = {"heat": "heating", "elec": "electricity", "both": "heating-plus-electricity"}


def match(q: Question) -> bool:
    return any(CERT.match(n) or GEO.match(n) or n == "historic-monthly.csv" for n in Sources(q.source_ids).names())


def pct(x) -> str:
    return ("+" if x > 0 else "") + fmt(x) + "%"


def guide(S, R, pattern):
    """(sentence, tag) quoted from Analysis.md for the first sentence matching pattern, else (None, None)."""
    if not S.has("Analysis.md"):
        return None, None
    text = re.sub(r"(?<=[a-z'=])(?=\d)", " ", S.text("Analysis.md"))
    paras = [p.strip() for p in text.split("\n\n") if p.strip() and not p.startswith("#")]
    for i, p in enumerate(paras, 1):
        for j, s in enumerate(re.split(r"(?<=\.)\s+", p), 1):
            if re.search(pattern, s, re.I):
                claim = s if len(s) <= 90 else s[:89].rsplit(" ", 1)[0] + "…"
                return s, R.ev(S.sid("Analysis.md"), f"paragraph {i}, sentence {j}", claim)
    return None, None


def gnote(S, R, pattern, prefix="Analysis.md"):
    s, t = guide(S, R, pattern)
    if s:
        R.note(f"{prefix}: \"{s}\" [{t}]")


def snapshots(S) -> dict:
    out = {}
    for n in S.names():
        m = CERT.match(n)
        if m:
            out[int(m.group(1))] = (n, S.sid(n), D.load_certs(str(S.path(n))))
    return out


def row_ev(R, snap, row, cols, claim):
    name, sid, _ = snap
    return R.ev(sid, f"Building={row['Building']} (line {row['_line']}), {cols}", claim)


def retrieve(q: Question, S: Sources, R: Retrieval) -> None:
    did = False
    if S.has("historic-monthly.csv"):
        monthly(q, S, R, gnote, pct)
        compose_monthly(q, S, R)
        did = True
    if any(GEO.match(n) for n in S.names()):
        geo(q, S, R)
        if not R.answers:
            compose_geo(q, S, R, [n for n in S.names() if GEO.match(n)])
        did = True
    snaps = snapshots(S)
    if snaps:
        certs(q, S, R, snaps, overview=not did)


def geo(q, S, R):
    for n in S.names():
        m = GEO.match(n)
        if not m:
            continue
        g = D.load_geojson(str(S.path(n)))
        t = R.ev(S.sid(n), f"features[*].geometry (FeatureCollection '{g['name']}')",
                 f"{g['n']} features, {g['geoms']} with geometry, {g['null']} geometry null")
        R.fact(f"{n}: {g['n']} features; usable (non-null) geometries = {g['geoms']}; features with "
               f"\"geometry\": null = {g['null']}; CRS member: {'present' if g['crs'] else 'none'} [{t}].")
    if all(D.load_geojson(str(S.path(n)))["geoms"] == 0 for n in S.names() if GEO.match(n)):
        R.fact("Verdict: No. Neither GeoJSON file contains a single usable geometry, so the buildings cannot be "
               "placed on a map from these files; the features hold only attribute properties (ID, Building, "
               "ratings, intensities). Locating them would need coordinates or addresses from another source, "
               "which is not supplied.")
    gnote(S, R, r"geometries")


def certs(q, S, R, snaps, overview):
    text = norm(q.question)
    years_all = sorted(snaps)
    asked = sorted({int(y) for y in re.findall(r"\b(20\d\d)\b", text)} & set(years_all)) or years_all
    names = sorted({r["Building"] for y in years_all for r in snaps[y][2]
                    if re.search(r"(?<!\w)" + re.escape(norm(r["Building"])) + r"(?!\w)", text)},
                   key=lambda n: text.find(norm(n)))
    common = D.common_names({y: snaps[y][2] for y in years_all})
    kind = ("both" if has(text, r"heating[- ]?(plus|and|\+)[- ]?electric") else
            "heat" if has(text, r"heating") and not has(text, r"electric") else
            "elec" if has(text, r"electric") else "both")
    n0 = len(R.facts)

    if has(text, r"\bids?\b|\bjoin"):
        id_join(R, snaps, names)
    else:
        for nm in names:
            profile(R, snaps, nm, asked)
    if has(text, r"valid until|serial|calendar date|expir"):
        valid_until(S, R, snaps, text)
    if has(text, r"previous rating"):
        previous_blank(R, snaps, asked)
    if has(text, r"how many|count|twice|longer|listed in each|number of buildings"):
        counts(S, R, snaps, common)
    if has(text, r"\d+(\.\d+)?\s*%") and has(text, r"\bcut|reduc|sav"):
        cut(R, snaps, asked[-1], text)
    elif has(text, r"average|mean|weighted"):
        means(R, snaps, asked, common, text)
    elif has(text, r"proxy|annuali[sz]ed") and (not names or has(text, r"every|cohort|all three|listed row")):
        totals(S, R, snaps, asked, common, kind, text)
    if has(text, r"\btops?\b|highest|largest|rank"):
        ranking(R, snaps, asked[-1], kind if kind != "both" else "heat")
    if has(text, r"co2|tonne|emission"):
        co2_note(S, R, snaps, names, asked[-1])
    if has(text, r"rating alone|rating.*(energy|amount)"):
        rating_note(S, R, snaps, names, asked[-1])
    if has(text, r"retrofit|demonstrat|prove"):
        R.note("The certificate snapshots list a floor area and heating/electricity intensities per building; they "
               "contain no record of works carried out, intervention dates, metering, or weather/occupancy "
               "normalisation. A fall between two snapshots is a change in certificate-reported values, not a "
               "measured or demonstrated retrofit saving.")
        gnote(S, R, r"hypothetical")
    if len(R.facts) == n0 and overview:
        counts(S, R, snaps, common)
    if not R.answers:
        compose_certs(q, S, R, snaps, names, asked, common, kind)
    if has(text, r"common|cohort|all three|\bids?\b|\bjoin|listed"):
        gnote(S, R, r"exact unique strings")
    if has(text, r"proxy|annuali|cut|reduc"):
        gnote(S, R, r"multiply the listed floor area")
    if has(text, r"weighted"):
        gnote(S, R, r"floor-area-weighted")
    if has(text, r"percent"):
        gnote(S, R, r"percentage change uses")


def fmt_val(v: str) -> str:
    x = D.num(v)
    return f"{x:,.0f}" if x is not None and x == int(x) and abs(x) >= 1000 else str(v).strip()


def profile(R, snaps, nm, years):
    lines, rows = [], {}
    for y in years:
        name, _, rr = snaps[y]
        r = D.by_name(rr).get(nm)
        if not r:
            lines.append(f"{y}: not listed in {name}")
            continue
        rows[y] = r
        t = row_ev(R, snaps[y], r, "Current Rating, Total m², Heating, Electricity, kgCO2 indicator",
                   f"{nm} {y}: {r['Current Rating']}, {fmt_val(r[D.AREA])} m², heat {r[D.HEAT]}, "
                   f"elec {r[D.ELEC]}")
        lines.append(
            f"{y} ({name}, ID {r['ID']}): Current Rating {r['Current Rating']}, Previous Rating "
            f"{r['Previous Rating'].strip() or '(blank)'}; Total m² {fmt_val(r[D.AREA])}; heating {r[D.HEAT]} and "
            f"electricity {r[D.ELEC]} kWh/m²/yr; kgCO2 indicator {r['kgCO2 indicator']}; Valid Until "
            f"{r['Valid Until']}. Annualised proxies: heating {fmt(D.proxy(r, 'heat'))}, electricity "
            f"{fmt(D.proxy(r, 'elec'))}, heating-plus-electricity {fmt(D.proxy(r, 'both'))} kWh/yr [{t}]")
    R.fact(f"{nm}:\n  " + "\n  ".join(lines))
    ys = sorted(rows)
    if len(ys) >= 2:
        a, b = rows[ys[0]], rows[ys[-1]]
        de, dh = D.num(b[D.ELEC]) - D.num(a[D.ELEC]), D.num(b[D.HEAT]) - D.num(a[D.HEAT])
        pa, pb = D.proxy(a, "both"), D.proxy(b, "both")
        same_area = D.num(a[D.AREA]) == D.num(b[D.AREA])
        R.fact(f"{nm}, {ys[0]} -> {ys[-1]}: Current Rating {a['Current Rating']} -> {b['Current Rating']}; "
               f"electricity intensity {a[D.ELEC]} -> {b[D.ELEC]} kWh/m²/yr, change {fmt(de)} kWh/m²/yr "
               f"({pct(pct_change(D.num(b[D.ELEC]), D.num(a[D.ELEC])))}); heating intensity {a[D.HEAT]} -> "
               f"{b[D.HEAT]}, change {fmt(dh)} kWh/m²/yr ({pct(pct_change(D.num(b[D.HEAT]), D.num(a[D.HEAT])))}); "
               f"heating-plus-electricity proxy {fmt(pa)} -> {fmt(pb)} kWh/yr, change {fmt(pb - pa)} kWh/yr "
               f"({pct(pct_change(pb, pa))}, denominator {ys[0]})."
               + (" Listed floor area is identical in both, so the change comes entirely from the listed "
                  "intensities." if same_area else ""))


def id_join(R, snaps, names):
    years = sorted(snaps)
    for nm in names:
        ids = {y: D.by_name(snaps[y][2]).get(nm) for y in years}
        parts = []
        for y in years:
            r = ids[y]
            if r:
                t = row_ev(R, snaps[y], r, "column ID and SEAI Number", f"{nm} {y}: ID {r['ID']}, SEAI {r['SEAI Number'].strip()}")
                parts.append(f"{y}: ID {r['ID']} (SEAI Number {r['SEAI Number'].strip()}) [{t}]")
            else:
                parts.append(f"{y}: not listed")
        R.fact(f"{nm} IDs by snapshot: " + "; ".join(parts) + ".")
        clashes = []
        for i in sorted({r["ID"] for r in ids.values() if r}):
            for y in years:
                holder = next((r["Building"] for r in snaps[y][2] if r["ID"] == i), None)
                clashes.append(f"ID {i} in {y}: {holder or 'no row'}")
        other = [c for c in clashes if not c.endswith(nm) and not c.endswith("no row")]
        R.fact(f"Joining on ID: " + "; ".join(clashes) + ". "
               + ("No snapshot gives any of these IDs to a different building, so an ID join cannot legitimately turn "
                  f"{nm} into another building; it instead leaves the snapshot with the different ID unmatched."
                  if not other else "IDs reused by another building: " + "; ".join(other) + "."))
    moved = [f"{n} ({', '.join(f'{y}: {D.by_name(snaps[y][2])[n]["ID"]}' for y in years)})"
             for n in D.common_names({y: snaps[y][2] for y in years})
             if len({D.by_name(snaps[y][2])[n]["ID"] for y in years}) > 1]
    R.fact(f"Across the {len(years)} snapshots, buildings whose ID is not constant: {len(moved)}"
           + (": " + "; ".join(moved) if moved else "") + ". SEAI Number changes in every snapshot (a per-certificate "
           "number, not a building key).")
    R.note("The ID column is therefore not a stable building key across snapshots; join on the exact Building name, "
           "which Analysis.md defines as unique within each snapshot and as the basis of the common cohort.")


def valid_until(S, R, snaps, text):
    serials = [x for x in numbers(text) if 20000 <= x <= 80000]
    for s in serials:
        hold = [y for y in sorted(snaps) if any(D.num(r["Valid Until"]) == s for r in snaps[y][2])]
        d = D.excel_date(s)
        tags = [R.ev(snaps[y][1], "column Valid Until (all rows)", f"Valid Until = {s:g} = {d.isoformat()} (1899-12-30 + {s:g} days)")
                for y in hold]
        R.fact(f"Valid Until {s:g} -> 1899-12-30 + {s:g} days = {d.isoformat()} ({d.day} {d:%B %Y})"
               + (f"; this value appears in {', '.join(snaps[y][0] for y in hold)} "
                  + " ".join(f"[{t}]" for t in tags) if hold else "") + ".")
        for y in hold:
            if d.year != y:
                R.fact(f"The {y} in the file name labels the certificate snapshot; its Valid Until converts to "
                       f"{d.isoformat()}, so the snapshot/certificate year {y} is not itself the expiry date.")
    vals = [f"{snaps[y][0]}: " + ", ".join(f"{v} -> {D.excel_date(float(v)).isoformat()}"
            for v in sorted({r["Valid Until"].strip() for r in snaps[y][2]})) for y in sorted(snaps)]
    R.fact("Distinct Valid Until values per snapshot: " + "; ".join(vals) + ".")
    gnote(S, R, r"1899-12-30")
    gnote(S, R, r"explicit analysis assumption")


def previous_blank(R, snaps, years):
    for y in years:
        name, sid, rr = snaps[y]
        blank = [r for r in rr if not r["Previous Rating"].strip()]
        for r in blank:
            t = row_ev(R, snaps[y], r, "column Previous Rating (empty)", f"{r['Building']}: Previous Rating blank")
            seen = [str(z) for z in sorted(snaps) if z != y and r["Building"] in D.by_name(snaps[z][2])]
            R.fact(f"{name}: {r['Building']} (ID {r['ID']}, Current Rating {r['Current Rating']}) has an empty Previous "
                   f"Rating cell [{t}]; it is {'listed in ' + ', '.join(seen) if seen else 'not listed in the other supplied snapshots'}.")
        R.fact(f"{name}: {len(blank)} of {len(rr)} rows have an empty Previous Rating.")
    R.note("An empty cell only shows the value is missing in this file. The files have no data dictionary saying "
           "why it is blank, and contain no construction or first-certification dates, so a blank Previous Rating "
           "establishes neither a first certificate nor a new building; absence from earlier snapshots only means it "
           "was not listed in those files.")


def counts(S, R, snaps, common):
    years = sorted(snaps)
    for y in years:
        name, sid, rr = snaps[y]
        t = R.ev(sid, f"data rows (lines 2-{len(rr) + 1}), column Building", f"{len(rr)} buildings listed")
        R.fact(f"{name}: {len(rr)} data rows, {len({r['Building'] for r in rr})} distinct building names [{t}].")
    R.fact(f"Common cohort (exact names present in all {len(years)} snapshots): {len(common)} buildings.")
    last = years[-1]
    earlier = set().union(*(D.by_name(snaps[y][2]) for y in years[:-1])) if len(years) > 1 else set()
    extra = [r for r in snaps[last][2] if r["Building"] not in earlier]
    if len(years) > 1:
        with_prev = [r for r in extra if r["Previous Rating"].strip()]
        R.ev(snaps[last][1], f"column Building, exact names matched across all {len(years)} files",
             f"{len(common)} names in all {len(years)} files; {len(extra)} {last} names not in earlier files")
        R.ev(snaps[last][1], f"column Previous Rating, the {len(extra)} {last} rows not in earlier files",
             f"{len(with_prev)} of {len(extra)} have a Previous Rating; {len(extra) - len(with_prev)} blank")
        R.fact(f"{snaps[last][0]} lists {len(extra)} buildings not in any earlier snapshot; {len(with_prev)} of them "
               f"carry a Previous Rating value (an earlier certificate rating), "
               f"{len(extra) - len(with_prev)} have it blank. Extra entries: " + ", ".join(r["Building"] for r in extra) + ".")
        dropped = [n for n in earlier if n not in D.by_name(snaps[last][2])]
        R.fact(f"Buildings in earlier snapshots missing from {snaps[last][0]}: {len(dropped)}.")
        R.note("The extra rows only show that more buildings were listed in the later snapshot. The files hold no "
               "construction, acquisition or opening dates, and most extra rows carry a Previous Rating, so they "
               "cannot be called newly built council properties.")
    if S.has("certificate-metadata.json"):
        m = json.loads(S.text("certificate-metadata.json"))["result"]
        t = R.ev(S.sid("certificate-metadata.json"), "result.notes", m["notes"][:88])
        R.note(f"Dataset description (certificate-metadata.json): \"{m['notes']}\" [{t}].")


def cut(R, snaps, y, text):
    p = float(re.search(r"(\d+(?:\.\d+)?)\s*%", text).group(1))
    name, sid, rr = snaps[y]
    ranked = sorted(rr, key=lambda r: -D.proxy(r, "elec"))
    lines = []
    for r in ranked[:3]:
        t = row_ev(R, snaps[y], r, "Total m² and Electricity kWh/m²/yr", f"{r['Building']}: {fmt_val(r[D.AREA])} m² x {r[D.ELEC]}")
        lines.append(f"{r['Building']}: {fmt_val(r[D.AREA])} m² x {r[D.ELEC]} kWh/m²/yr = {fmt(D.proxy(r, 'elec'))} kWh/yr; "
                     f"{p:g}% cut = {fmt(D.proxy(r, 'elec') * p / 100)} kWh/yr [{t}]")
    R.fact(f"{name}, hypothetical {p:g}% electricity cut, largest annualised reductions:\n  " + "\n  ".join(lines))
    hi = max(rr, key=lambda r: D.num(r[D.ELEC]))
    t = row_ev(R, snaps[y], hi, "Electricity kWh/m²/yr", f"{hi['Building']}: electricity {hi[D.ELEC]} kWh/m²/yr (highest)")
    same = hi["Building"] == ranked[0]["Building"]
    R.fact(f"Largest reduction: {ranked[0]['Building']}, {fmt(D.proxy(ranked[0], 'elec') * p / 100)} kWh/yr. "
           f"Highest electricity intensity in {name}: {hi['Building']}, {hi[D.ELEC]} kWh/m²/yr "
           f"({fmt_val(hi[D.AREA])} m², proxy {fmt(D.proxy(hi, 'elec'))} kWh/yr, {p:g}% = "
           f"{fmt(D.proxy(hi, 'elec') * p / 100)} kWh/yr) [{t}]. "
           + ("Same building." if same else "Not the same building: the reduction scales with floor area x intensity, "
              "so a large building with moderate intensity beats a small high-intensity one."))


def means(R, snaps, years, common, text):
    cohorts = ([("common cohort", common)] if has(text, r"common|all three|present in all|same buildings") else
               [("all listed rows", None)] if has(text, r"every|all (listed )?rows") else
               [("common cohort", common), ("all listed rows", None)])
    for label, names in cohorts:
        res = {}
        for y in years:
            name, sid, rr = snaps[y]
            rows = [D.by_name(rr)[n] for n in names] if names else list(rr)
            res[y] = (D.simple_mean(rows), D.weighted_mean(rows))
            t = R.ev(sid, f"columns Total m² and Electricity kWh/m²/yr ({label}, {len(rows)} rows)",
                     f"{y}: simple {fmt(res[y][0])}, weighted {fmt(res[y][1])} kWh/m²/yr")
            R.fact(f"{y}, {label} ({len(rows)} buildings): simple mean electricity intensity = {fmt(res[y][0])} "
                   f"kWh/m²/yr; floor-area-weighted mean = {fmt(res[y][1])} kWh/m²/yr [{t}].")
        if len(years) >= 2:
            a, b = years[0], years[-1]
            ds, dw = res[b][0] - res[a][0], res[b][1] - res[a][1]
            story = ("the same direction" if (ds > 0) == (dw > 0) else
                     "opposite directions, so they do not tell the same story")
            R.fact(f"{label}, {a} -> {b}: simple mean {fmt(ds)} kWh/m²/yr ({pct(pct_change(res[b][0], res[a][0]))}); "
                   f"weighted mean {fmt(dw)} kWh/m²/yr ({pct(pct_change(res[b][1], res[a][1]))}). They move in {story}.")
    R.note("A simple mean gives each building one weight, so small buildings with big intensity swings move it; "
           "the floor-area-weighted mean is dominated by the largest floor areas.")


def totals(S, R, snaps, years, common, kind, text):
    res = {}
    for label, names in (("all listed rows", None), ("common cohort", common)):
        for y in years:
            name, sid, rr = snaps[y]
            rows = [D.by_name(rr)[n] for n in names] if names else list(rr)
            res[label, y] = D.total_proxy(rows, kind)
            t = R.ev(sid, f"Total m² x heating/electricity columns ({label}, {len(rows)} rows)",
                     f"{y} {label}: {KIND[kind]} proxy {fmt(res[label, y])} kWh/yr")
            R.fact(f"{y}, {label} ({len(rows)} buildings): {KIND[kind]} annualised proxy = {fmt(res[label, y])} kWh/yr [{t}].")
        if len(years) >= 2:
            a, b = years[0], years[-1]
            R.fact(f"{label}, {a} -> {b}: {fmt(res[label, a])} -> {fmt(res[label, b])} kWh/yr, change "
                   f"{fmt(res[label, b] - res[label, a])} kWh/yr ({pct(pct_change(res[label, b], res[label, a]))}).")
    if len(years) >= 2:
        a, b = years[0], years[-1]
        na, nb = len(snaps[a][2]), len(snaps[b][2])
        extra = [r for r in snaps[b][2] if r["Building"] not in D.by_name(snaps[a][2])]
        R.fact(f"Why they differ: the all-rows totals compare {na} rows in {a} with {nb} rows in {b}; the {len(extra)} "
               f"{b} rows not in the {a} file add {fmt(D.total_proxy(extra, kind))} kWh/yr. The common cohort compares "
               f"the same {len(common)} buildings in both years, so only it is a like-for-like change.")


def ranking(R, snaps, y, kind):
    col = D.HEAT if kind == "heat" else D.ELEC
    name, sid, rr = snaps[y]
    by_i = sorted(rr, key=lambda r: -D.num(r[col]))[:3]
    by_p = sorted(rr, key=lambda r: -D.proxy(r, kind))[:3]
    R.fact(f"{name}, top 3 by {KIND[kind]} intensity: " + "; ".join(
        f"{r['Building']} {r[col]} kWh/m²/yr ({fmt_val(r[D.AREA])} m²)" for r in by_i)
        + f". Top 3 by annualised {KIND[kind]} proxy: " + "; ".join(
        f"{r['Building']} {fmt(D.proxy(r, kind))} kWh/yr" for r in by_p) + ".")
    if by_i[0]["Building"] != by_p[0]["Building"]:
        R.fact(f"Intensity and annual-proxy rankings differ: intensity is per m², while the proxy multiplies by "
               f"floor area, so {by_p[0]['Building']} has the larger annual {KIND[kind]} proxy.")


def co2_note(S, R, snaps, names, y):
    name, sid, rr = snaps[y]
    R.note(f"{name} labels the column only \"kgCO2 indicator\": no denominator (per m²?), period or definition is "
           "given in the file, and the dataset metadata has no field dictionary. The value is in kg, not tonnes "
           "(1 t = 1,000 kg), so the listed figure cannot be published as tonnes; multiplying by floor area would assume an "
           "undocumented kgCO2 per m² per year basis. Missing: a published definition of the indicator (unit basis, "
           "period, emission factors/method).")
    for nm in names:
        r = D.by_name(rr).get(nm)
        if r:
            row_ev(R, snaps[y], r, "column kgCO2 indicator (column header has no unit basis or period)",
                   f"{nm} {y}: kgCO2 indicator = {r['kgCO2 indicator']}")
            v = D.num(r["kgCO2 indicator"]) * D.num(r[D.AREA])
            R.note(f"Illustration only, NOT a publishable figure: if the {nm} value {r['kgCO2 indicator']} were "
                   f"kgCO2/m²/yr, x {fmt_val(r[D.AREA])} m² = {fmt(v)} kg = {fmt(v / 1000)} t per year; the sources "
                   "do not confirm that basis.")
    gnote(S, R, r"do not infer missing units")


def rating_note(S, R, snaps, names, y):
    name, sid, rr = snaps[y]
    for nm in names:
        r = D.by_name(rr).get(nm)
        if not r:
            continue
        peers = [p for p in rr if p["Current Rating"] == r["Current Rating"]]
        lo, hi = min(peers, key=lambda p: D.proxy(p, "both")), max(peers, key=lambda p: D.proxy(p, "both"))
        R.fact(f"{name}: {len(peers)} buildings share rating {r['Current Rating']}; their heating-plus-electricity "
               f"proxies range from {fmt(D.proxy(lo, 'both'))} kWh/yr ({lo['Building']}) to {fmt(D.proxy(hi, 'both'))} "
               f"kWh/yr ({hi['Building']}).")
    R.note("No: Current Rating is a band label; the files do not define the scale, and an amount "
           "of energy needs floor area x the listed intensities (the Analysis.md annualised proxy). Equal ratings can "
           "mean very different annual energy.")
