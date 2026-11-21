"""UK DfT annual bus statistics (bus01..bus08 ODS workbooks, quality report, SourceGuide).

Generic flow: index every data sheet (_dft_bus_data.tables), rank sheets against the question wording,
pick the rows/columns it names (area, year ending March N, breakdown), report displayed and stored values,
derive ratios / % of base year / % change / shares / distance per journey, and attach the sheet's
shorthand definitions, referenced Notes and the matching quality-report paragraph.
"""
from __future__ import annotations

import re

from ..core import Question, Retrieval, Sources, fmt, has, norm
from . import _dft_bus_data as D

ODS = ("bus01.ods", "bus02_mi.ods", "bus02_km.ods", "bus03.ods", "bus04i.ods", "bus04ii.ods", "bus05i.ods",
       "bus05ii.ods", "bus06.ods", "bus08.ods", "bus08_policy.ods")
GUIDE, QUALITY = "SourceGuide.txt", "dft-bus-quality.html"

# (canonical, question pattern, header pattern); order = consumption order (longest phrases first)
AREAS = [
    ("England outside London", r"england (outside|excluding|excl\.?|except) london|outside (of )?london|rest of england"
                               r"|(?<!great )britain outside london", r"^england (outside|excluding) london"),
    ("Great Britain outside London", r"great britain outside london|gb outside london", r"^great britain outside london"),
    ("East of England", r"east of england", r"^east of england"),
    ("English non-metropolitan areas", r"non-? ?metropolitan|non-met\b", r"^english non-metropolitan"),
    ("English metropolitan areas", r"metropolitan|\bmet areas?\b|combined authorit", r"^english metropolitan"),
    ("Other predominantly urban areas", r"predominantly urban", r"^other predominantly urban"),
    ("Urban with Significant Rural", r"significant rural", r"^urban with significant rural"),
    ("Largely or Mainly Rural", r"(largely|mainly) rural", r"^largely or mainly rural"),
    ("North East", r"north[- ]east", r"^north east$"), ("North West", r"north[- ]west", r"^north west$"),
    ("Yorkshire and the Humber", r"yorkshire", r"^yorkshire"), ("East Midlands", r"east midlands", r"^east midlands"),
    ("West Midlands", r"west midlands", r"^west midlands"), ("South East", r"south[- ]east", r"^south east$"),
    ("South West", r"south[- ]west", r"^south west$"),
    ("London", r"london", r"^london$"), ("Great Britain", r"great britain|\bgb\b|britain", r"^great britain$"),
    ("Scotland", r"scotland|scottish", r"^scotland$"), ("Wales", r"wales|welsh", r"^wales$"),
    ("England", r"england|english", r"^england$"),
]
PARENT = {"Scotland": "Great Britain", "Wales": "Great Britain", "England": "Great Britain"}
CALC = {"billion", "million", "thousand", "people", "different", "many", "number", "percentage", "percent", "total", "compare", "comparison", "ratio", "share", "change", "closer", "estimate",
        "rest", "each", "both", "which", "higher", "lower", "difference", "proportion"}
BREAKDOWN = {"metropolitan", "area", "statu", "region", "country", "urban", "rural", "authority", "classification",
             "england", "scotland", "wales", "note", "all", "million", "billion", "thousand", "pence"}
SCALE = {"thousand": 1e3, "million": 1e6, "billion": 1e9}


def match(q: Question) -> bool:
    S = Sources(q.source_ids)
    return any(S.has(f) for f in ODS) or S.has(QUALITY)


def parse_areas(text: str) -> list[str]:
    t, found = norm(text), []
    for canon, pat, _ in AREAS:
        m = re.search(pat, t)
        if m:
            found.append((m.start(), canon))
            t = re.sub(pat, lambda x: "#" * len(x.group()), t)
    return [c for _, c in sorted(found)]


def parse_years(text: str) -> list[int]:
    return sorted({int(y) for y in re.findall(r"\b((?:19|20)\d\d)\b", text)})


def area_col(T, canon):
    hp = next(h for c, _, h in AREAS if c == canon)
    return next((c for c in T.value_cols() if re.search(hp, T.label(c).lower())), None)


def all_tables(S: Sources) -> list:
    return [T for f in ODS if S.has(f) for T in D.tables(str(S.path(f)), f)]


def rank_tables(q, tabs, areas, years):
    docs = [set(D.tokens(D.strip_notes(T.title) + " " + T.unit)) for T in tabs]
    idf = D.idf(docs)
    qs = set(D.tokens(q.question)) - CALC
    text = norm(q.question)
    out = []
    for T, ts in zip(tabs, docs):
        s = sum(idf[t] for t in qs & ts) - 0.25 * sum(idf[t] for t in ts - qs - BREAKDOWN)
        if re.search(rf"\b{re.escape(T.sheet.lower())}\b", text):
            s += 20
        hits = sum(area_col(T, a) is not None for a in areas)
        if hits:
            s += 0.6 * min(hits, 3) + (0.4 if T.year_col is not None and years else 0)
        elif not areas and T.year_col is None and _row_hits(T, text):
            s += 1.5
        if re.search(r"mile|kilomet", T.title.lower()) and not re.search(r"mile|kilomet|\bkm\b|distance", text):
            s -= 1
        if "constant" in T.title.lower():  # tie-break: real-terms series unless the question asks otherwise
            s += 1 if re.search(r"constant|real terms|inflation|deflat", text) else 0.1
        out.append((s, T))
    out.sort(key=lambda x: -x[0])
    return out


def _row_hits(T, text):
    return [r for r in T.rows for k in T.key_cols
            if len(v := D.strip_notes(T.text(r, k)).lower()) >= 4 and re.search(rf"(?<![a-z]){re.escape(v)}(?![a-z])", text)]


def _key_filter(T, rows, text):
    """Narrow rows on breakdown columns (Service type, Metric, Type, Area...) the question names."""
    for c in T.key_cols:
        if c == T.year_col:
            continue
        vals = {D.strip_notes(T.text(r, c)).lower() for r in rows} - {""}
        hit = {v for v in vals if len(v) >= 4 and re.search(rf"(?<![a-z]){re.escape(v)}(?![a-z])", text)}
        hit = {v for v in hit if not any(v != w and v in w for w in hit)}
        if not hit:
            hit = {v for v in vals if re.match(r"(all|total)\b", v)}
        if hit:
            rows = [r for r in rows if D.strip_notes(T.text(r, c)).lower() in hit]
    return rows


def select(T, q, areas, years):
    """[(r, c, row_desc, col_desc)] cells the question names, capped."""
    text = norm(q.question)
    out = []
    if T.year_col is not None:
        by_year = {}
        for r in T.rows:
            m = re.match(r"((?:19|20)\d\d)", T.text(r, T.year_col))
            if m:
                by_year.setdefault(int(m.group(1)), []).append(r)
        ys = [y for y in years if y in by_year] or ([max(by_year)] if by_year else [])
        cols = [c for c in (area_col(T, a) for a in areas) if c is not None]
        if not cols:
            cols = [c for c in T.value_cols() if T.label(c).lower() in ("england", "great britain")] or T.value_cols()[:4]
        for y in ys:
            for r in _key_filter(T, by_year[y], text):
                extra = ", ".join(D.strip_notes(T.text(r, k)) for k in T.key_cols if k != T.year_col)
                for c in cols:
                    out.append((r, c, f"{T.period()} {y}" + (f", {extra}" if extra else ""), T.label(c)))
    else:
        rows, best = [], 0
        for r in T.rows:
            for k in T.key_cols:
                v = D.strip_notes(T.text(r, k)).lower()
                if len(v) >= 4 and re.search(rf"(?<![a-z]){re.escape(v)}(?![a-z])", text):
                    if len(v) > best:
                        rows, best = [r], len(v)
                    elif len(v) == best:
                        rows.append(r)
        rows = _key_filter(T, rows, text) if rows else []
        ycols = [c for c in T.value_cols() if re.match(r"((?:19|20)\d\d)", T.cols[c])]
        cols = [c for c in ycols if int(T.cols[c][:4]) in years]
        cols = cols or [c for c in (area_col(T, a) for a in areas) if c is not None]
        cols = cols or (ycols[-1:] if ycols else T.value_cols()[:6])
        period = "year ending March" if re.search(r"year ending march", T.unit.lower()) else "year"
        for r in rows:
            desc = ", ".join(x for x in (D.strip_notes(T.text(r, k)) for k in T.key_cols) if x)
            for c in cols:
                if c in ycols:  # series = the row (an LA or region), period = the year column
                    out.append((r, c, f"{period} {T.label(c)}", desc))
                else:
                    out.append((r, c, desc, T.label(c)))
    return out[:24]


def _nd(q, default=2):
    m = re.search(r"\b(one|two|three|four|\d) decimal", norm(q.question + " " + q.context))
    return {"one": 1, "two": 2, "three": 3, "four": 4}.get(m.group(1), int(m.group(1)) if m and m.group(1).isdigit() else default) if m else default


def _use_stored(q):
    return has(q.context + q.question, r"stored|full precision|unrounded cell") and not has(q.context, r"visibly formatted|displayed")


def _val(T, r, c, stored):
    txt, v = T.cells.get((r, c), ("", None))
    return (v if stored and v is not None else D.num(txt)), txt, v


def _scale(unit):
    m = re.search(r"(thousand|million|billion)", unit.lower())
    return SCALE[m.group(1)] if m else 1.0


def report_cells(q, S, R, T, cells, stored, nd):
    sid = S.sid(T.file)
    R.fact(f"Table {T.sheet} ({T.file}): {D.strip_notes(T.title)}. Unit: {T.unit or 'see title'}. "
           f"Values below are as displayed in the workbook{' (stored cell value in parentheses)' if not stored else ''}.")
    by_series = {}
    for r, c, rd, cd in cells:
        by_series.setdefault(cd, []).append((r, c, rd))
    series = {}
    for cd, items in by_series.items():
        parts, vals = [], []
        for r, c, rd in items:
            v, txt, sv = _val(T, r, c, stored)
            if D.MARKER.match(txt) or len(R.evidence) >= 8:  # markers get one grouped locator in report_markers
                tag = f"cell {D.addr(r, c)}"
            else:
                tag = R.ev(sid, f"sheet {T.sheet}, cell {D.addr(r, c)}", f"{cd}, {rd} = {txt}")
            extra = f" (stored {sv:.6g})" if sv is not None and not stored and D.num(txt) != sv else ""
            parts.append(f"{rd}: {txt}{extra} [{tag}]")
            vals.append((rd, v, txt))
        line = f"{cd}: " + "; ".join(parts)
        vals = [x for x in vals if x[1] is not None]
        num = [(rd, v) for rd, v, _ in vals]
        if len(num) >= 2 and num[0][1]:
            (b_rd, b), (l_rd, lv) = num[0], num[-1]
            dec = max(len(t.split(".")[1]) if "." in t else 0 for _, _, t in vals)
            series[cd] = (lv / b * 100, b_rd, l_rd)
            line += (f". {l_rd} as % of {b_rd} = {vals[-1][2] if not stored else lv}/{vals[0][2] if not stored else b} = {fmt(lv / b * 100, nd)}%; "
                     f"change = {fmt(lv - b, dec)} ({fmt((lv - b) / b * 100, nd)}%)")
        R.fact(line)
    if len(series) >= 2:
        ranked = sorted(series.items(), key=lambda x: -x[1][0])
        _, (_, b_rd, l_rd) = ranked[0]
        R.fact(f"Comparison of {l_rd} against {b_rd} (displayed values): " + ", ".join(
            f"{a} {fmt(p, nd)}%" for a, (p, _, _) in ranked) + f". Closest to (or furthest above) its {b_rd} level: "
            f"{ranked[0][0]} ({fmt(ranked[0][1][0], nd)}%); furthest below: {ranked[-1][0]} ({fmt(ranked[-1][1][0], nd)}%).")


def report_markers(q, S, R, T, cells):
    sh = T.shorthand
    marks = [(r, c, rd, cd, T.text(r, c)) for r, c, rd, cd in cells if D.MARKER.match(T.text(r, c))]
    if not marks:
        return False
    sid = S.sid(T.file)
    locs = ", ".join(D.addr(r, c) for r, c, *_ in marks)
    codes = sorted({m[4] for m in marks})
    means = "; ".join(f"{k} = {sh[k][0]}" for k in codes if k in sh)
    srow = next((sh[k][1] for k in codes if k in sh), None)
    tag = R.ev(sid, f"sheet {T.sheet}, row {srow} (shorthand) and cells {locs}" if srow else f"sheet {T.sheet}, cells {locs}",
               f"{'/'.join(codes)} in {locs}; {means}"[:90])
    R.fact("Cells showing a shorthand marker instead of a number: " + "; ".join(
        f"{cd}, {rd} = {m} (cell {D.addr(r, c)})" for r, c, rd, cd, m in marks) +
        f". Meaning per the sheet's shorthand line: {means or 'not defined on the sheet'} [{tag}].")
    if "[z]" in codes or "[x]" in codes:
        R.fact("Verdict: a marker such as [z] (not applicable) or [x] (not available) is not a measured zero; the "
               "workbook gives no figure for these cells, so they cannot be published as 0 and no share, ratio or "
               "change can be computed from them.")
    return True


def report_share(q, R, T, cells, stored, nd):
    lines = []
    for r, c, rd, cd in cells:
        parent = PARENT.get(cd, "England" if cd not in ("England", "Great Britain") else None)
        pc = area_col(T, parent) if parent else None
        if pc is None or pc == c:
            continue
        v, txt, _ = _val(T, r, c, stored)
        pv, ptxt, _ = _val(T, r, pc, stored)
        if v is None or not pv:
            lines.append(f"{cd} share of {parent}, {rd}: cannot be computed ({cd} = {txt}, {parent} = {ptxt})")
        else:
            lines.append(f"{cd} share of {parent}, {rd} = {txt}/{ptxt} = {fmt(v / pv * 100, nd)}% (cells {D.addr(r, c)}, {D.addr(r, pc)})")
    if lines:
        R.fact("Shares: " + "; ".join(lines) + ".")


def per_journey(q, S, R, tabs, areas, years, stored, nd):
    """Distance per passenger journey = passenger km (or miles) / passenger journeys, scaled by the unit rows."""
    unit = "mile" if has(q.question, r"\bmile") else "kilometre"
    numt = next((T for T in tabs if re.match(rf"passenger {unit}", T.unit.lower())), None)
    dent = next((T for T in tabs if re.match(r"passenger journeys \(", T.unit.lower()) and T.year_col is not None
                 and area_col(T, "England") is not None and len(T.key_cols) == 1), None)
    if not numt or not dent:
        return
    for a in areas or ["England"]:
        cn, cd = area_col(numt, a), area_col(dent, a)
        if cn is None or cd is None:
            continue
        for y in years[-1:] or [None]:
            rn = next((r for r in numt.rows if y is None or numt.text(r, 0).startswith(str(y))), None)
            rd = next((r for r in dent.rows if dent.text(r, 0).startswith(numt.text(rn, 0)[:4])), None) if rn else None
            if rd is None:
                continue
            vn, tn, sn = _val(numt, rn, cn, stored)
            vd, td, sd = _val(dent, rd, cd, stored)
            if vn is None or not vd:
                R.fact(f"{a}, {numt.text(rn, 0)}: distance per journey cannot be computed ({tn} / {td}).")
                continue
            k = vn * _scale(numt.unit) / (vd * _scale(dent.unit))
            e1 = R.ev(S.sid(numt.file), f"sheet {numt.sheet}, cell {D.addr(rn, cn)}", f"{a} {numt.unit}, YE March {numt.text(rn, 0)} = {tn}")
            e2 = R.ev(S.sid(dent.file), f"sheet {dent.sheet}, cell {D.addr(rd, cd)}", f"{a} {dent.unit}, YE March {dent.text(rd, 0)} = {td}")
            alt = sn * _scale(numt.unit) / (sd * _scale(dent.unit)) if sn and sd else None
            R.fact(f"{a}, year ending March {numt.text(rn, 0)[:4]}: average distance per passenger journey = "
                   f"{tn} ({numt.unit}) [{e1}] / {td} ({dent.unit}) [{e2}] = {fmt(k, nd)} {unit}s per journey "
                   f"(unrounded {k:.4f}" + (f"; from stored cell values {alt:.4f}" if alt else "") + ").")


def report_notes(q, S, R, T, cells, years, force_ev=False):
    path = str(S.path(T.file))
    nts = D.notes(path)
    refs = D.note_refs(T.title) + [n for _, t in T.pre for n in D.note_refs(t)]
    for r, c, *_ in cells:
        refs += D.note_refs(T.cols.get(c, "")) + [n for k in T.key_cols for n in D.note_refs(T.text(r, k))]
        if T.note_col is not None:
            refs += [(n, D.addr(r, T.note_col)) for n in D.note_refs(T.text(r, T.note_col))]
    year_pat = "|".join(f"march {y}" for y in years) or "#"
    qs = set(D.tokens(q.question))
    mark_refs = {n for r, c, *_ in cells if D.MARKER.match(T.text(r, c)) for n in D.note_refs(T.cols.get(c, ""))}
    picked, missing = {}, []
    for ref in refs:
        n, where = ref if isinstance(ref, tuple) else (ref, None)
        if n in nts:
            picked.setdefault(n, where)
        elif where:
            missing.append((n, where))
    for n, (_, txt) in nts.items():
        if re.search(year_pat, txt.lower()):
            picked.setdefault(n, None)
    scored = []
    for n in picked:
        txt = nts[n][1]
        s = len(qs & set(D.tokens(txt))) + (6 if re.search(year_pat, txt.lower()) or n in mark_refs else 0)
        scored.append((s, n))
    scored.sort(key=lambda x: (-x[0], x[1]))
    for i, (s, n) in enumerate(scored[:4]):
        txt = nts[n][1]
        tag = ""
        if i == 0 and (force_ev or s >= 6):
            tag = " [" + R.ev(S.sid(T.file), f"Notes, note {n}", txt[:85]) + "]"
        R.note(f"{T.file} Notes, note {n}: {txt[:600]}{tag}")
        if force_ev and i == 0 and cells and (re.search(year_pat, txt.lower()) or n in mark_refs):
            R.fact(f"Reason the workbook gives ({T.file} Notes, note {n}): {txt[:400]}{tag}")
        m = re.search(r"year ending march (\d{4}) would be matched with the average stage length for the calendar year (\d{4})", txt.lower())
        if m and years and has(q.question, r"stage length|national travel survey|\bnts\b|calendar year|underl|method|based on"):
            off = int(m.group(2)) - int(m.group(1))
            R.fact(f"Per {T.file} note {n}, passenger distance for year ending March {years[-1]} uses the National Travel "
                   f"Survey average stage length for calendar year {years[-1] + off} (passenger journeys x average stage "
                   f"length; not directly observed trip lengths){tag}.")
    for n, where in dict.fromkeys(missing):
        R.note(f"Cell {T.sheet}!{where} refers to note {n}, which is not listed on the {T.file} Notes sheet "
               f"(it has notes {min(nts)}-{max(nts)}).")
    for r, t in T.cautions:
        R.note(f"{T.sheet} row {r}: {t}")


# question wording -> quality-report section heading (text itself is read from the HTML at run time)
QUALITY_TOPICS = [
    (r"\bpeople\b|individual|unique|different passengers|number of passengers|how many passengers|same person", r"journeys not passengers"),
    (r"purpose|origin|destination|why (people|they)|where (people|they) (go|travel)", r"journey details"),
    (r"\bage\b|gender|who (uses|travels)|demograph|passenger characteristics", r"passenger details"),
    (r"revis", r"^7\.5|revisions"),
    (r"imput|sample|accura|response rate|reliab|uncertain|margin of error", r"accuracy"),
    (r"methodolog(y|ical) (change|improvement)|new system|covid.{0,20}scal", r"methodology improvements"),
    (r"punctual|on time|late", r"bus punctuality"),
]


def quality_note(q, S, R):
    if not S.has(QUALITY):
        return
    paras = D.quality_paras(str(S.path(QUALITY)))
    for qpat, hpat in QUALITY_TOPICS:
        if not has(q.question, qpat):
            continue
        hit = [(h, k, t) for h, k, t in paras if re.search(hpat, h.lower())][:2]
        if hit:
            h, k, t = hit[0]
            tag = R.ev(S.sid(QUALITY), f"section {h}, paragraph {k}", t[:85])
            R.note(f"Quality report, section {h}: " + " ".join(x[2] for x in hit)[:600] + f" [{tag}]")
        return


def guide_note(q, S, R, T):
    if not S.has(GUIDE):
        return
    t = norm(T.title + T.sheet)
    if re.search(r"_km|_mi|mile|kilomet", t):
        R.note("SourceGuide.txt: the miles and kilometre workbooks are alternative distance representations, not additional activity to add together.")
    if re.search(r"price", t):
        R.note("SourceGuide.txt: current-price and constant-price series have different meanings.")


def overview(q, S, R, ranked):
    R.fact("No specific table cell was identified for this question. Most relevant DfT bus tables: " + "; ".join(
        f"{T.sheet} ({T.file}): {D.strip_notes(T.title)[:110]} [{T.unit[:40]}]" for _, T in ranked[:6]) + ".")
    R.note("SourceGuide.txt: use the ODS workbooks with their native sheets, headers, footnotes, periods and units; "
           "miles and kilometre workbooks are alternatives, not additive; current- and constant-price series differ; "
           "the quality report is documentation, not a data table.")


def retrieve(q: Question, S: Sources, R: Retrieval) -> None:
    tabs = all_tables(S)
    areas, years = parse_areas(q.question), parse_years(q.question)
    stored, nd = _use_stored(q), _nd(q)
    ranked = rank_tables(q, tabs, areas, years) if tabs else []
    distance_q = has(q.question, r"per (bus )?(passenger )?journey|each journey|per trip") and \
        has(q.question, r"distance|kilomet|\bkm\b|mile|length|travelled")
    if distance_q:
        per_journey(q, S, R, tabs, areas, years, stored, nd)
        T = next((T for T in tabs if re.match(r"passenger (kilometre|mile)", T.unit.lower())), None)
        if T:
            report_notes(q, S, R, T, [], years, force_ev=True)
            guide_note(q, S, R, T)
        quality_note(q, S, R)
        if R.facts:
            return
    if not ranked or ranked[0][0] <= 0:
        overview(q, S, R, ranked)
        quality_note(q, S, R)
        return
    T = ranked[0][1]
    cells = select(T, q, areas, years)
    if not cells:
        overview(q, S, R, ranked)
        quality_note(q, S, R)
        return
    report_cells(q, S, R, T, cells, stored, nd)
    marked = report_markers(q, S, R, T, cells)
    if has(q.question, r"\bshare\b|proportion of|percentage of|% of"):
        report_share(q, R, T, cells, stored, nd)
    twin = next((T2 for s, T2 in ranked[1:3] if re.sub(r"i+(?=(_|$))", "", T2.sheet) == re.sub(r"i+(?=(_|$))", "", T.sheet)
                 and T2.sheet != T.sheet and ranked[0][0] - s < 1.5), None)
    if twin and not has(q.question, r"current|constant|real terms|inflation|cash|nominal"):
        tc = select(twin, q, areas, years)
        R.note(f"Same table at {'current' if 'current' in twin.title.lower() else 'constant'} prices: {twin.sheet} ({twin.file}): "
               + "; ".join(f"{cd}, {rd} = {twin.text(r, c)} (cell {D.addr(r, c)})" for r, c, rd, cd in tc[:6]))
    report_notes(q, S, R, T, cells, years, force_ev=marked)
    guide_note(q, S, R, T)
    quality_note(q, S, R)
