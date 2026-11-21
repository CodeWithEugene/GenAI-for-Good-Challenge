"""Macharia et al. (2021), travel time to urban centres in Kenya: table parsers and question handlers."""
from __future__ import annotations

import re

from ..core import fmt, has, norm, numbers

VAL = r"(\d+(?:\.\d+)?)\[(\d+(?:\.\d+)?)[–-](\d+(?:\.\d+)?)\]"
T1_COLS = ("bicycle", "motorcycle (boda-boda)", "car", "other vehicular", "total")


def county_names(d) -> dict:
    """{id: display name} from the Fig 1 caption list 'Mombasa [1], Kwale [2], ...'."""
    out = {}
    for s, sec, _ in d.sents:
        if sec == "Fig 1":
            for name, i in re.findall(r"([A-Z][A-Za-z’'\-]+(?: [A-Z][A-Za-z’'\-]+)*) ?\[(\d+)\]", s):
                out[int(i)] = name
    return out


def _sq(s):
    return re.sub(r"[^a-z]", "", norm(s))


def table1(d) -> dict:
    """{squashed county: (display, [bicycle, motorcycle, car, other, total], page)} incl. 'national'."""
    out = {}
    for page, ln in d.table_lines(1):
        m = re.match(r"^(?:\d+\s+)?([A-Za-z][A-Za-z’'\- ]*?)\s+((?:\d+(?:\.\d+)?\s+){4}\d+(?:\.\d+)?)$", ln.strip())
        if m:
            out[_sq(m.group(1))] = (m.group(1), [float(x) for x in m.group(2).split()], page)
    return out


def table3(d) -> dict:
    """{squashed county: dict(id, province, name, page, s={scenario: (value, lo, hi)})} from the PDF text layer."""
    names = county_names(d)
    out, province = {}, None
    by_page = {}
    for page, ln in d.table_lines(3):
        by_page.setdefault(page, []).append(ln)
    for page, lines in by_page.items():
        flat = re.sub(r"\s+", "", "".join(lines))
        row, last_end = None, 0
        for m in re.finditer(VAL, flat):
            gap = flat[last_end:m.start()]
            last_end = m.end()
            if re.search(r"[A-Za-z]", gap):
                g = re.search(r"([A-Z][a-z]+(?:[A-Z][a-z]+)?)?(\d{1,2})([A-Z][A-Za-z'’\-]*)$", gap)
                if not g:
                    row = None
                    continue
                province = re.sub(r"(?<=[a-z])(?=[A-Z])", " ", g.group(1)) if g.group(1) else province
                i = int(g.group(2))
                disp = names.get(i) or ("National" if i == len(names) + 1 else g.group(3))
                row = {"id": i, "province": province, "name": disp, "page": page, "s": {}}
                out[_sq(disp)] = row
            if row is not None and len(row["s"]) < 7:
                row["s"][len(row["s"]) + 1] = tuple(float(x) for x in m.groups())
    return out


def scenario_labels(d) -> dict:
    """{n: label} from the Table 3 caption, plus which numbers the paper calls most pragmatic / optimistic."""
    labels = {}
    for s, sec, _ in d.sents:
        if sec == "Table 3":
            for lab, n in re.findall(r"([a-z][a-z ]+?) \(scenario (\d)\)", s):
                labels[int(n)] = re.sub(r"^(and|;)\s*", "", lab.strip())
    roles = {}
    hit = d.find(r"scenario \d as the most pragmatic")
    if hit:
        roles["pragmatic"] = int(re.search(r"scenario (\d) as the most pragmatic", hit[0]).group(1))
    for n, role in re.findall(r"\(scenario (\d)\W+(?:the )?((?:least|most) optimistic)\)",
                              " ".join(s for s, _, _ in d.sents)):
        roles.setdefault(role, int(n))
    return labels, roles


def scenarios_in(text: str, d) -> list:
    t = norm(text)
    labels, roles = scenario_labels(d)
    found = [int(n) for n in re.findall(r"scenario[- ]?(\d)", t)]
    for role, n in roles.items():
        if role in t:
            found.append(n)
    for n, lab in labels.items():
        if re.search(rf"\b{re.escape(lab)}\b", t):
            found.append(n)
    return list(dict.fromkeys(found))


def counties_in(text: str, d) -> list:
    t = norm(text)
    names = county_names(d).values()
    return [n for n in names if re.search(rf"\b{re.escape(norm(n))}\b", t)]


# ---------------------------------------------------------------------------------------------------
def handle(q, d, R) -> bool:
    text = q.question
    done = False
    for fn in (_counties, _national_time, _two_hour_list, _national_pop, _pragmatic_def, _sdg, _printed_pct,
               _scope):
        done = fn(text, d, R) or done
    return done


def _uncertainty_note(d, R):
    hit = d.find(r"varied by more or less than twenty percent")
    if hit:
        R.note(f"Ranges in brackets are the paper's sensitivity bounds, not 95% confidence intervals: \"{hit[0]}\" "
               f"(p. {hit[3]}) [{d.cite(R, hit, 'speeds varied ±20% to define upper and lower uncertainty bounds')}]")


def _counties(text, d, R) -> bool:
    cs = counties_in(text, d)
    if not cs:
        return False
    labels, roles = scenario_labels(d)
    t1, t3 = table1(d), table3(d)
    own = has(text, r"\bown|asset|bicycle|motorcycle owner|car owner")
    if own:
        p = d.table_page(1)
        for c in cs + ["National"]:
            row = t1.get(_sq(c))
            if row:
                vals = ", ".join(f"{k} {fmt(v, 1)}%" for k, v in zip(T1_COLS, row[1]))
                tag = R.ev(d.sid_pdf, f"page {p}, Table 1, row {row[0]}", f"{row[0]} household asset ownership total "
                           f"{fmt(row[1][4], 1)}%")
                R.fact(f"Table 1 (share of households owning each transport asset), {row[0]}: {vals} [{tag}]. "
                       f"This is asset ownership, not an access/travel-time measure.")
        if len(cs) > 1:
            tot = {c: t1[_sq(c)][1][4] for c in cs if _sq(c) in t1}
            lo = min(tot, key=tot.get)
            R.fact(f"Lowest total transport-asset ownership among {', '.join(cs)}: {lo} ({fmt(tot[lo], 1)}%).")
    access = has(text, r"access|within|outside|one-hour|1-hour|hour|qualif|prioriti|share|scenario")
    if not access:
        return own
    sc = scenarios_in(text, d) or [roles.get("pragmatic", 7)]
    outside = has(text, r"outside|beyond|not within|prioriti")
    for s in sc:
        rows = [(c, t3[_sq(c)]) for c in cs if _sq(c) in t3]
        if not rows:
            continue
        lab = labels.get(s, f"scenario {s}")
        role = next((r for r, n in roles.items() if n == s), "")
        page = rows[0][1]["page"]
        tag = R.ev(d.sid_pdf, f"page {page}, Table 3, Scenario {s} column, rows {', '.join(c for c, _ in rows)}",
                   "; ".join(f"{c} {fmt(r['s'][s][0], 2)} [{fmt(r['s'][s][1], 2)}–{fmt(r['s'][s][2], 2)}]"
                             for c, r in rows))
        for c, r in rows:
            v, lo, hi = r["s"][s]
            line = (f"Table 3, scenario {s} ({lab}{', ' + role if role else ''}), {c} ({r['province']} province): "
                    f"{fmt(v, 2)}% of the population within 1 hour of the nearest urban centre, uncertainty range "
                    f"{fmt(lo, 2)}–{fmt(hi, 2)}%")
            if outside:
                line += (f"; outside 1 hour = 100 − {fmt(v, 2)} = {fmt(100 - v, 2)}% (range {fmt(100 - hi, 2)}–"
                         f"{fmt(100 - lo, 2)}%, i.e. 100 minus the upper and lower bounds)")
            R.fact(line + f" [{tag}]")
        if len(rows) > 1:
            key = (lambda x: -(100 - x[1]["s"][s][0])) if outside else (lambda x: x[1]["s"][s][0])
            order = sorted(rows, key=key)
            what = "share outside 1 hour, largest first" if outside else "share within 1 hour, lowest first"
            R.fact(f"Scenario {s} ranking by {what}: " + " > ".join(
                f"{c} ({fmt(100 - r['s'][s][0] if outside else r['s'][s][0], 2)}%)" for c, r in order) + ".")
        m = re.search(r"(below|under|less than|above|over|more than|at least)\s+(\d+(?:\.\d+)?)\s*%", norm(text))
        if m:
            thr, below = float(m.group(2)), m.group(1) in ("below", "under", "less than")
            end = 2 if has(text, r"upper") else 1 if has(text, r"lower end|lower bound") else 0
            which = ("upper bound", "lower bound", "point estimate")[[2, 1, 0].index(end)]
            ok = [c for c, r in rows if (r["s"][s][end] < thr if below else r["s"][s][end] > thr)]
            R.fact(f"Test '{m.group(1)} {fmt(thr, 0)}%' applied to the {which} of the scenario {s} 1-hour share: "
                   + "; ".join(f"{c} {which} {fmt(r['s'][s][end], 2)}% -> "
                               f"{'qualifies' if c in ok else 'does not qualify'}" for c, r in rows)
                   + f". Qualifying: {', '.join(ok) if ok else 'none'}.")
    if own and len(cs) > 1:
        s = sc[0]
        acc = {c: t3[_sq(c)]["s"][s][0] for c in cs if _sq(c) in t3}
        R.fact(f"Lower scenario {s} 1-hour access share: {min(acc, key=acc.get)} ({fmt(min(acc.values()), 2)}%).")
    _uncertainty_note(d, R)
    return True


def _national_time(text, d, R) -> bool:
    if not has(text, r"mean travel time|average travel time") or counties_in(text, d) or has(text, r"join|list"):
        return False
    pats = {1: r"([\d.]+) minutes \[[^\]]*\] for the least optimistic scenario",
            4: r"([\d.]+) minutes \[[^\]]*\] for the most optimistic scenario",
            7: r"pragmatic scenario[^.]*?was ([\d.]+) minutes"}
    labels, roles = scenario_labels(d)
    vals = {}
    for n, p in pats.items():
        hit = d.find(p)
        if hit:
            vals[n] = (float(re.search(p, hit[0]).group(1)), hit)
    sc = [s for s in scenarios_in(text, d) if s in vals] or [1, roles.get("pragmatic", 7)]
    for s in sc:
        v, hit = vals[s]
        rng = re.search(re.escape(f"{v}") + r" minutes \[([^\]]*)\]", hit[0])
        R.fact(f"National mean travel time, scenario {s} ({labels.get(s, '')}): {v} minutes"
               f"{' [' + rng.group(1) + ']' if rng else ''} [{d.cite(R, hit, f'national mean travel time S{s} = {v} min')}]")
    if len(sc) >= 2:
        a, b = vals[sc[0]][0], vals[sc[1]][0]
        hi, lo = (sc[0], sc[1]) if a >= b else (sc[1], sc[0])
        diff = abs(a - b)
        R.fact(f"Difference: {max(a, b)} − {min(a, b)} = {fmt(diff, 1)} minutes shorter in scenario {lo} than scenario "
               f"{hi}; as a share of scenario {hi}: {fmt(diff, 1)} / {max(a, b)} × 100 = {fmt(diff / max(a, b) * 100, 2)}%.")
    hit = d.find(r"Nationally, the mean travel time was [\d.]+-hours")
    if hit:
        R.note(f"The abstract rounds these to hours: \"{hit[0]}\" [{d.cite(R, hit, 'abstract: rounded hours')}]")
    return True


def _two_hour_list(text, d, R) -> bool:
    if not (has(text, r"two-hour|2-hour|two hours|2 hours|120 min") and has(text, r"mean|average")
            and has(text, r"join|list|added|addition|move")):
        return False
    h1 = d.find(r"average travel time of more than 2-hours included")
    h2 = d.find(r"pragmatic scenario, also identified")
    if not (h1 and h2):
        return False
    base = re.search(r"(\w+ optimistic) scenario.*?more than 2-hours included (.*?) counties", h1[0])
    add = re.search(r"also identified (.*?) counties", h2[0])
    split = lambda s: [x.strip() for x in re.split(r",\s*(?:and\s+)?|\s+and\s+", s) if x.strip()]
    b, a = split(base.group(2)), split(add.group(1))
    R.fact(f"Counties with mean travel time > 2 hours under the {base.group(1)} scenario (vehicle only): "
           f"{', '.join(b)} ({len(b)} counties) [{d.cite(R, h1, f'{len(b)} counties >2 h, vehicle only')}].")
    R.fact(f"Counties added under the pragmatic scenario: {', '.join(a)} ({len(a)} more, {len(a) + len(b)} in total) "
           f"[{d.cite(R, h2, 'pragmatic adds ' + ', '.join(a))}]. Quote: \"{h2[0]}\"")
    return True


def _national_pop(text, d, R) -> bool:
    if counties_in(text, d) or not has(text, r"national|kenya|people|population") or not has(
            text, r"within one hour|within 1-hour|one-hour|1-hour|outside two hours|2-hour|two-hour|complement"):
        return False
    h_in = d.find(r"million people or [\d.]+% \[range [^\]]*\] of the total population resided within 1-hour")
    h_out = d.find(r"comprised of [\d.]+ million people \([\d.]+%\) and [\d.]+ million people")
    h_tot = d.find(r"population was [\d.]+ million in 2019")
    if not (h_in and h_out):
        return False
    m_in = re.search(r"([\d.]+) million people or ([\d.]+)% \[range ([^\]]*)\]", h_in[0])
    m_out = re.findall(r"([\d.]+) million people \(([\d.]+)%\)", h_out[0])[-1]
    R.fact(f"Pragmatic scenario, within 1 hour: {m_in.group(1)} million people, {m_in.group(2)}% (range "
           f"{m_in.group(3)}) [{d.cite(R, h_in, f'{m_in.group(1)} M ({m_in.group(2)}%) within 1 h, pragmatic')}].")
    R.fact(f"Pragmatic scenario, beyond 2 hours (marginalised): {m_out[0]} million people, {m_out[1]}% "
           f"[{d.cite(R, h_out, f'{m_out[0]} M ({m_out[1]}%) beyond 2 h, pragmatic')}].")
    gap_pct = 100 - float(m_in.group(2)) - float(m_out[1])
    line = (f"Not complementary: within-1-hour and beyond-2-hours leave out the 1–2 hour band; 100 − {m_in.group(2)} − "
            f"{m_out[1]} = {fmt(gap_pct, 1)}% of the population")
    if h_tot:
        tot = float(re.search(r"population was ([\d.]+) million", h_tot[0]).group(1))
        line += (f" (about {fmt(tot - float(m_in.group(1)) - float(m_out[0]), 1)} million of the {tot} million 2019 "
                 f"population [{d.cite(R, h_tot, f'2019 population {tot} million')}])")
    R.fact(line + " is between 1 and 2 hours.")
    h12 = d.find(r"living beyond the 1-hour travel time for the most pragmatic")
    if h12:
        R.fact(f"The paper's own outside-1-hour figure: \"{h12[0]}\" [{d.cite(R, h12, 'beyond 1 h = over 6 M (12.6%)')}]")
    return True


def _pragmatic_def(text, d, R) -> bool:
    if not has(text, r"pragmatic") or not has(text, r"which (travel )?scenario|what journey|represent|defin|"
                                                r"scenario should|what does .*mean"):
        return False
    d.quote(R, r"scenario \d as the most pragmatic", "scenario 7 = most pragmatic")
    d.quote(R, r"For a combined travel scenario", "combined journey: walk, motorcycle, then vehicle")
    return True


def _sdg(text, d, R) -> bool:
    if not has(text, r"sdg|correlat|mortality|electricity|indicator|significan"):
        return False
    rows, cur = [], None
    for page, ln in d.table_lines(2):
        m = re.match(r"^(\d{1,2}) (\d+\.\w+\.\d+) (.*)$", ln)
        if m:
            cur = {"sdg": m.group(1), "code": m.group(2), "text": m.group(3), "page": page}
            rows.append(cur)
        elif cur:
            cur["text"] += " " + ln
    t = norm(text)
    for r in rows:
        yr = re.search(r"\b(20\d\d)\b(?!.*\b20\d\d\b)", r["text"])
        name = r["text"][yr.end():].strip() if yr else ""
        terms = set(re.findall(r"[a-z]{5,}", norm(name)))
        if yr and terms and any(w in t or w[:6] in t for w in terms):
            tag = R.ev(d.sid_pdf, f"page {r['page']}, Table 2, SDG {r['sdg']} indicator {r['code']}",
                       f"{name}: data year {yr.group(1)}")
            R.fact(f"Table 2: SDG {r['sdg']} indicator {r['code']} '{name}' (definition: "
                   f"{r['text'][:yr.start()].strip()}) uses data from {yr.group(1)} [{tag}].")
    d.quote(R, r"significant at p <0\.05 except", "all correlations significant except under-five mortality")
    hit = d.find(r"data used to define the indicators were obtained")
    if hit:
        R.note(f"\"{hit[0]}\" [{d.cite(R, hit, 'indicator data from different years')}] The correlation matrix itself is "
               f"in S4 Appendix (a DOCX supplement not bundled with the PDF/HTML).")
    return True


def _printed_pct(text, d, R) -> bool:
    if not has(text, r"consistent|arithmetic|imply|add up|correct"):
        return False
    t = norm(text)
    pm = re.search(r"(\d+(?:\.\d+)?)\s*%", t)
    nums = [x for x in numbers(t) if not pm or x != float(pm.group(1))]
    if not pm or len(nums) < 2:
        return False
    p = float(pm.group(1))
    part, total = min(nums[:2]), max(nums[:2])
    hit = d.find(rf"\b{int(part)}\b \({fmt(p, 0)}%\)") or d.find(rf"\b{int(part)}\b[^.]*{fmt(p, 0)}%")
    if hit:
        R.fact(f"Printed claim: \"{hit[0]}\" [{d.cite(R, hit, f'printed {int(part)} ({fmt(p, 0)}%)')}]")
    ht = d.find(rf"total of {int(total)}\b")
    R.fact(f"Implied by the counts: {int(part)} / {int(total)} × 100 = {fmt(part / total * 100, 2)}%, not {fmt(p, 0)}%"
           f"{' [' + d.cite(R, ht, f'total {int(total)}') + ']' if ht else ''}. {fmt(p, 0)}% of {int(total)} would be "
           f"{fmt(p / 100 * total, 1)}; {int(part)} would be {fmt(p, 0)}% of about {fmt(part / p * 100, 0)}. "
           f"The printed percentage is inconsistent with the two counts; the paper does not explain the difference.")
    return True


def _scope(text, d, R) -> bool:
    if not has(text, r"afford|obtain|services they need|step-free|street|side of|safe|resident|wheelchair|"
                     r"pavement|route|guarantee|establish"):
        return False
    d.quote(R, r"does not guarantee affordability", "physical access only; not affordability", "Limitation: ")
    d.quote(R, r"bypassing the nearest urban centre", "nearest centre may be bypassed", "Limitation: ")
    d.quote(R, r"did not discriminate between spatial access to different sized", "centre size/services not distinguished",
            "Limitation: ")
    if has(text, r"step-free|street|side of|safe|route|pavement|wheelchair"):
        d.quote(R, r"conducted at 1 km spatial resolution", "analysis at 1 km resolution", "Method: ")
        d.quote(R, r"insecurity and conflict", "insecurity not accounted for", "Limitation: ")
        R.note("The model is a raster least-cost travel-time surface (roads, land cover, elevation, barriers) to the "
               "nearest urban centre; the paper contains no pavement, kerb, street-side or step-free (disability) "
               "data, so it cannot say which side of a street has a safe step-free route.")
    return True
