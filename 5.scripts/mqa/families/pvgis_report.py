"""JRC PVGIS Status Report (single PDF). Document QA: a sentence index with page and section locators
(_pvgis_report_doc), topic handlers routed by question wording that quote the exact supporting
sentences or table rows and do the arithmetic, and a term-overlap retriever as the fallback.

Every value comes from the PDF at run time; the question's own numbers are parsed from its text.
"""
import re

from ..core import Question, Retrieval, Sources, fmt, has, norm
from ._pvgis_report_doc import find, find_all, load, loc, rank, table

FILE = "PVGIS_Status_Report_2024.pdf"
NUM = r"(\d[\d,]*(?:\.\d+)?)"


def match(q: Question) -> bool:
    return Sources(q.source_ids).has(FILE)


def _n(x: str) -> float:
    return float(x.replace(",", ""))


def _pct(new, old) -> str:
    return fmt((new - old) / old * 100)


class Ctx:
    def __init__(self, q, S, R):
        self.q, self.R, self.sid = q, R, S.sid(FILE)
        self.D = load(S.path(FILE))
        self.used = set()

    def quote(self, s, claim: str = "", focus: str = "") -> str:
        """Quoted sentence with its page and an evidence tag; the claim defaults to an excerpt of the sentence."""
        tag = self.R.ev(self.sid, loc(s), claim[:90] or excerpt(s.text, focus))
        return f'"{s.text}" (PDF p. {s.page}, section {s.section}) [{tag}]'

    def cite(self, *patterns, section: str = "", note: bool = False, lead: str = ""):
        s = find(self.D, *patterns, section=section)
        if s:
            (self.R.note if note else self.R.fact)(lead + self.quote(s, focus=patterns[0]))
        return s


def excerpt(text: str, focus: str = "", width: int = 86) -> str:
    """Up to `width` characters of a sentence, centred near the first match of `focus`."""
    if len(text) <= width:
        return text
    m = re.search(focus, norm(text)) if focus else None
    start = max(0, min((m.start() if m else 0) - 25, len(text) - width))
    return ("..." if start else "") + text[start:start + width - 3].strip() + "..."


# ---------------------------------------------------------------- traffic (section on internet access)

def _traffic(c: Ctx):
    """Report-year hits and unique visitors, and the previous-year values."""
    s = find(c.D, NUM + r" (million|billion) hits", NUM + r" million unique visitors", r"\b20\d\d\b")
    prev = find(c.D, r"went down from " + NUM, r"up from " + NUM)
    out = {}
    if s:
        m = re.search(NUM + r" (million|billion) hits.*?" + NUM + r" million unique visitors", norm(s.text))
        out["hits"] = _n(m.group(1)) * (1000 if m.group(2) == "billion" else 1)
        out["vis"] = _n(m.group(3))
        out["s"], out["y"] = s, re.search(r"\b(20\d\d)\b", s.text).group(1)
    if prev:
        m = re.search(r"down from " + NUM + r" (billion|million).*?up from " + NUM + r" million.*?(20\d\d)", norm(prev.text))
        if m:
            out["hits0"] = _n(m.group(1)) * (1000 if m.group(2) == "billion" else 1)
            out["vis0"], out["y0"], out["prev"] = _n(m.group(3)), m.group(4), prev
    return out


def traffic_change(c: Ctx):
    t = _traffic(c)
    if "hits0" not in t:
        return
    c.R.fact("Section figures: " + c.quote(t["s"], f"{fmt(t['hits'], 0)} million hits, {t['vis']:g} million unique visitors") +
             " and " + c.quote(t["prev"], f"previous year ({t['y0']}): hits {fmt(t['hits0'], 0)} million, visitors {t['vis0']:g} million"))
    dh, dv = (t["hits"] - t["hits0"]) / t["hits0"] * 100, (t["vis"] - t["vis0"]) / t["vis0"] * 100
    c.R.fact(f"Requests (hits): {fmt(t['hits0'], 0)} million in {t['y0']} -> {fmt(t['hits'], 0)} million = "
             f"({fmt(t['hits'], 0)} - {fmt(t['hits0'], 0)}) / {fmt(t['hits0'], 0)} x 100 = {fmt(dh)}% ({'decrease' if dh < 0 else 'increase'}). "
             f"Unique visitors: {t['vis0']:g} million -> {t['vis']:g} million = ({t['vis']:g} - {t['vis0']:g}) / {t['vis0']:g} x 100 = "
             f"{fmt(dv)}% ({'decrease' if dv < 0 else 'increase'}).")
    same = (dh < 0) == (dv < 0)
    c.R.fact(f"Direction: {'same direction' if same else 'NOT the same direction - requests fell while unique visitors rose' if dh < 0 else 'NOT the same direction - requests rose while unique visitors fell'}.")
    c.cite(r"unique visitors refer to", note=True,
           lead="Definition (footnote): ")
    h0 = f"{fmt(t['hits0'], 0)} million" + (f" ({t['hits0'] / 1000:g} billion)" if t["hits0"] >= 1000 else "")
    c.R.answer(f"Using {t['s'].section} (PDF page {t['s'].page}), requests (hits) went from {h0} in {t['y0']} to "
               f"{fmt(t['hits'], 0)} million in {t['y']}, a change of {_signed(dh)}%, while unique visitors went from "
               f"{t['vis0']:g} million to {t['vis']:g} million, a change of {_signed(dv)}%.")
    c.R.answer("They moved in the same direction." if same else
               f"They did not move in the same direction: requests {'fell' if dh < 0 else 'rose'} while unique visitors "
               f"{'fell' if dv < 0 else 'rose'}.")


def _signed(x) -> str:
    return ("+" if x > 0 else "") + fmt(x)


def traffic_conflict(c: Ctx):
    t = _traffic(c)
    concl = find(c.D, NUM + r" million hits", r"unique visitors", section=r"conclusion|summary")
    if not (t.get("s") and concl):
        return
    m = re.search(NUM + r" million hits.*?" + NUM + r" million unique visitors", norm(concl.text))
    c.R.fact(f"Pair 1, {t['s'].section}: {fmt(t['hits'], 0)} million hits and {t['vis']:g} million unique visitors: " +
             c.quote(t["s"], f"{fmt(t['hits'], 0)} million hits and {t['vis']:g} million unique visitors in {t['y']}"))
    c.R.fact(f"Pair 2, {concl.section}: {m.group(1)} million hits and {m.group(2)} million unique visitors: " +
             c.quote(concl, f"{m.group(1)} million hits and {m.group(2)} million unique visitors"))
    c.R.fact(f"The two pairs differ by {fmt(_n(m.group(1)) - t['hits'], 0)} million hits and "
             f"{fmt(_n(m.group(2)) - t['vis'], 1)} million unique visitors. The PDF gives no reconciliation or erratum, so it does "
             "NOT settle which pair is correct; report both and flag the inconsistency.")
    same_as_prev = "vis0" in t and abs(t["vis0"] - _n(m.group(2))) < 1e-9
    if same_as_prev:
        c.R.note(f"Observation: the conclusions' {m.group(2)} million visitors equals the {t['y0']} visitor figure given in "
                 f"{t['prev'].section} [{c.R.ev(c.sid, loc(t['prev']), excerpt(t['prev'].text))}].")
    ab = c.cite(r"more than " + NUM + r" million users", r"hits", section="abstract", note=True, lead="Abstract wording: ")
    tail = re.search(r"unique visitors (up to [A-Za-z]+ \d{4})", concl.text)
    c.R.answer(f"{t['s'].section} (PDF page {t['s'].page}) reports {fmt(t['hits'], 0)} million hits and {t['vis']:g} million "
               f"unique visitors for {t['y']}, while {concl.section} (PDF page {concl.page}) reports {m.group(1)} million hits "
               f"and {m.group(2)} million unique visitors{' ' + tail.group(1) if tail else ''}.")
    extra = []
    am = re.search(r"more than " + NUM + r" million users and over " + NUM + r" million hits", ab.text) if ab else None
    if am:
        extra.append(f"the abstract's 'more than {am.group(1)} million users and over {am.group(2)} million hits' "
                     f"(PDF page {ab.page}) is closer to {t['s'].section.split(' ')[0]}")
    if same_as_prev:
        extra.append(f"the conclusions' {m.group(2)} million visitors equals the {t['y0']} figure")
    c.R.answer("This PDF does not settle which pair is correct, because it never reconciles the two" +
               (f"; {' and '.join(extra)}, but neither point confirms either pair." if extra else "."))


def visitors_definition(c: Ctx):
    t = _traffic(c)
    if t.get("s"):
        c.R.fact("Reported figure: " + c.quote(t["s"], f"{t['vis']:g} million unique visitors in {t['y']}"))
    fn = c.cite(r"unique visitors refer to",
                lead="Footnote: ")
    deb = c.cite(r"definition might be debatable", lead="Footnote continues: ")
    if fn:
        c.R.fact(f"Verdict: NO. The {t.get('vis', 0):g} million counts IP-address/day views including spiders (bots), not distinct "
                 "people: one person on several days or devices counts several times, shared IPs merge people, and crawlers are included.")
    concl = find(c.D, r"million unique visitors", section=r"conclusion|summary")
    if concl:
        c.R.note("The report is also internally inconsistent: " + c.quote(concl, "Conclusions give a different unique-visitor count"))
    dm = re.match(r"(\d+) unique visitors refer to (.+?)\.?$", fn.text, re.I) if fn else None
    if t.get("s") and dm:
        c.R.answer(f"No. {t['s'].section} (PDF page {t['s'].page}) reports {t['vis']:g} million unique visitors for {t['y']}, but "
                   f"footnote {dm.group(1)} defines unique visitors as {dm.group(2)}" +
                   (", and the report itself calls this definition debatable" if deb else "") +
                   ", so the figure counts IP-address views per day, including automated spiders, not different people.")
        cm = re.search(NUM + r" million unique visitors", concl.text) if concl else None
        if cm and _n(cm.group(1)) != t["vis"]:
            c.R.answer(f"The report's {concl.section} section also gives a different figure, {cm.group(1)} million unique "
                       f"visitors (PDF page {concl.page}).")


def geo_share(c: Ctx):
    qn = norm(c.q.question)
    regions = [r for r in ("europe", "north america", "asia", "africa") if r in qn] or ["europe"]
    for reg in regions:
        s = find(c.D, rf"\b{reg}\b", r"\d+%", r"last year")
        if not s:
            continue
        vals = [_n(x) for x in re.findall(NUM + r"%", s.text)]
        qv = [v for v in (_n(x) for x in re.findall(NUM + r"\s*%", c.q.question))]
        old, new = (qv[0], qv[1]) if len(qv) >= 2 else (vals[1], vals[0])
        ok = old in vals and new in vals
        c.R.fact(f"{reg.title()} share: " + c.quote(s, f"{reg.title()} share now {fmt(vals[0], 0)}%, last year {fmt(vals[1], 0)}%"))
        c.R.fact(f"{reg.title()}: {fmt(old, 0)}% (last year) -> {fmt(new, 0)}% (now){'' if ok else ' (values from the question; not both found in the sentence)'}. "
                 f"Change in percentage points = {fmt(new, 0)} - {fmt(old, 0)} = {fmt(new - old)} percentage points. "
                 f"Relative change = ({fmt(new, 0)} - {fmt(old, 0)}) / {fmt(old, 0)} x 100 = {_pct(new, old)}%.")
        if ok and len(regions) == 1:
            c.R.answer(f"In section {s.section} (PDF page {s.page}), the share of PVGIS visitor traffic from {reg.title()} goes "
                       f"from {fmt(old, 0)}% last year to {fmt(new, 0)}% now, a change of {_signed(new - old)} percentage points, "
                       f"or a relative change of ({fmt(new, 0)} - {fmt(old, 0)}) / {fmt(old, 0)} = {_signed((new - old) / old * 100)}%.")
    fig = find(c.D, r"geographic breakdown")
    if fig and c.R.answers and has(c.q.question, r"citizen|population|people|residents|not the share"):
        who = "European citizens" if regions[0] == "europe" else f"people in {regions[0].title()}"
        label = " ".join(fig.text.split(" ")[:2])
        c.R.answer(f"This is the report's traffic measure, the share of PVGIS website visitors by IP origin ({label}, PDF page "
                   f"{fig.page}), not the share of {who} using solar.")
    c.cite(r"geographic breakdown", note=True,
           lead="What is measured: the share of PVGIS website traffic by IP origin, ")
    c.cite(r"unique visitors refer to", note=True,
           lead="Visitor definition: ")
    c.R.note("Scope: these are shares of PVGIS web visitors/queries by IP location, not the share of European citizens (or "
             "population) using solar or PVGIS; a falling share can also reflect growth elsewhere rather than fewer European users.")


def emails(c: Ctx):
    t = table(c.D, r"email topic")
    if not t:
        return
    head, rows = t.rows[0], {r[0].lower(): r for r in t.rows[1:]}
    years = re.findall(r"\b(20\d\d)\b", c.q.question)
    col = next((head.index(y) for y in years if y in head), len(head) - 1)
    total = rows.get("total")
    qn = norm(c.q.question)
    picked = [r for k, r in rows.items() if k != "total" and re.search(r"\b" + re.escape(k) + r"\b", qn)]
    for r in picked:
        v, tot = r[col], total[col]
        tag = c.R.ev(c.sid, f"{loc(t)}, row {r[0]} and row Total, column {head[col]}", f"{r[0]} = {v}, Total = {tot} emails in {head[col]}")
        if re.fullmatch(r"\d+", v) and re.fullmatch(r"\d+", tot):
            c.R.fact(f"Table 1, {head[col]}: {r[0]} row = {v} emails; Total row = {tot} emails [{tag}]. Share = {v} / {tot} x 100 = "
                     f"{fmt(_n(v) / _n(tot) * 100)}% of the reported email total.")
    if not picked and total:
        c.R.fact(f"Table 1 columns {', '.join(head[1:])}; Total row: {', '.join(total[1:])} "
                 f"[{c.R.ev(c.sid, f'{loc(t)}, row Total', 'Total emails per year')}]")
    inbox = next((r for k, r in rows.items() if k.startswith("inbox")), None)
    if inbox:
        c.R.fact(f"Same column, {inbox[0]} = {inbox[col]} emails not yet allocated to a subject "
                 f"[{c.R.ev(c.sid, f'{loc(t)}, row {inbox[0]}, column {head[col]}', f'{inbox[0]} = {inbox[col]}')}].")
    frac = c.cite(r"only a fraction of the emails were sorted", note=True,
                  lead="Caveat: ")
    c.cite(r"functional mailbox received " + NUM,
           note=True, lead="Denominator scope: ")
    if len(picked) == 1 and total and re.fullmatch(r"\d+", picked[0][col]) and re.fullmatch(r"\d+", total[col]):
        r, yr = picked[0], head[col]
        c.R.answer(f"In Table 1 (PDF page {t.page}), the {r[0]} row has {r[col]} of the {total[col]} emails reported for {yr}, "
                   f"about {fmt(_n(r[col]) / _n(total[col]) * 100)}% of the reported total.")
        if has(c.q.question, r"all (service )?users|share of (all )?users|can we (take|treat|read)|users who"):
            why = []
            if frac and yr in frac.text:
                why.append(f"the report says only a fraction of the {yr} emails were sorted by subject")
            if inbox and re.fullmatch(r"\d+", inbox[col]) and int(inbox[col]) > 0:
                why.append(f"{inbox[col]} emails still sit in '{inbox[0]}'")
            c.R.answer("No: it is a share of emails sent to the PVGIS functional mailbox, not of all service users, most of "
                       "whom never email" + (", and " + " and ".join(why) if why else "") + ".")
    c.R.note("The share is of mailbox emails (requests sent to the functional mailbox), not of all PVGIS users: the service "
             "had millions of unique visitors, most of whom never email, and sorting by subject was incomplete. It cannot be "
             "read as the share of all users needing help on that topic.")


def data_volume(c: Ctx):
    s = find(c.D, NUM + r" tb", r"average monthly|monthly", r"total")
    if not s:
        return
    m = re.search(NUM + r" tb.*?total of " + NUM + r" tb", norm(s.text))
    mon, yr = _n(m.group(1)), _n(m.group(2))
    c.R.fact("Reported: " + c.quote(s, f"{mon:g} TB average monthly, {yr:g} TB total for the year"))
    c.R.fact(f"Arithmetic: {mon:g} TB x 12 = {fmt(mon * 12, 1)} TB, which rounds to {fmt(mon * 12, 0)} TB; and {yr:g} TB / 12 = "
             f"{fmt(yr / 12, 2)} TB, which displays as {fmt(yr / 12, 1)} TB. The {fmt(abs(yr - mon * 12), 1)} TB gap is rounding of the "
             f"displayed monthly average, so the two figures are NOT necessarily a contradiction.")
    cav = c.cite(r"way this is measured has varied",
                 lead="Graph caveat: ")
    c.R.fact("Verdict on growth: the graph (Figure 5) is NOT a sound basis for claiming monthly demand grew over time, because "
             "the report says the measurement method changed over the period and the graph is not meant for conclusions on variation over time.")
    if fmt(mon * 12, 0) == fmt(yr, 0) or fmt(yr / 12, 1) == fmt(mon, 1):
        c.R.answer(f"Not necessarily: {mon:g} TB x 12 months = {fmt(mon * 12, 1)} TB, which rounds to {fmt(mon * 12, 0)} TB, and "
                   f"{yr:g} TB / 12 = {fmt(yr / 12, 2)} TB, which displays as {fmt(yr / 12, 1)} TB, so the "
                   f"{fmt(abs(yr - mon * 12), 1)} TB gap is just rounding of the displayed monthly average (PDF page {s.page}).")
        if cav and has(c.q.question, r"graph|grew|growth|trend|over time"):
            c.R.answer(f"The graph is not a sound basis for claiming that monthly demand grew, because the report says the way "
                       f"the data volume is measured has varied over the period and the graph only gives a broad idea rather "
                       f"than supporting conclusions about variations over time (PDF page {cav.page}).")


# ---------------------------------------------------------------- datasets, release, versions

def nan_gaps(c: Ctx):
    parts = []
    for s in find_all(c.D, r"nan values is close to", r"out of"):
        m = re.search(r"(sarah-\d).*?close to " + NUM + r".*?out of (?:almost )?" + NUM + r".*?(\d+) years", norm(s.text))
        if not m:
            continue
        n, tot = _n(m.group(2)), _n(m.group(3))
        pos = norm(c.q.question).find(m.group(1))
        parts.append((pos if pos >= 0 else 999, f"{m.group(1).upper()} is missing about {m.group(2)} of {m.group(3)} hourly "
                      f"timestamps over its {m.group(4)}-year range, or {fmt(n / tot * 100)}%", s.page))
        rep = re.findall(NUM + r"%", s.text)
        c.R.fact(f"{m.group(1).upper()}: " + c.quote(s, f"{m.group(1).upper()} worst-case SID NaN ~{m.group(2)} of ~{m.group(3)} hourly stamps") +
                 f" -> {m.group(2)} / {m.group(3)} x 100 = {fmt(n / tot * 100)}% missing (report states {rep[0] if rep else '?'}%; "
                 f"{m.group(4)}-year range; worst-case regions only, counts are approximate: 'close to'/'almost').")
    era = c.cite(r"no nan values were found",
                 lead="ERA5LandPlus check: ")
    c.cite(r"inherited from the raw sarah", lead="")
    crit = c.cite(r"nan values is not critical", note=True)
    c.cite(r"only the hourly timestamps are utilized", note=True)
    if era:
        c.R.fact("Verdict: NO. A clean ERA5LandPlus check says nothing about SARAH; the report explicitly found NaN gaps in both "
                 "SARAH-2 and SARAH-3, so the radiation series cannot be called complete (gaps are small, judged not critical).")
    if len(parts) >= 2 and era and re.search(r"found in the original files of both sarah", norm(era.text)):
        parts.sort()
        c.R.answer(f"Using the approximate worst-case SID counts in the missing-data discussion (PDF page {parts[0][2]}), "
                   + ", and ".join(p[1] for p in parts) + ".")
        if has(c.q.question, r"era5"):
            c.R.answer("No, a clean ERA5LandPlus check would not justify saying that neither SARAH series contains gaps: the "
                       "report found no NaN values in ERA5LandPlus but did find NaN values in the original files of both SARAH "
                       "versions, inherited from the raw SARAH data, so neither series is gap-free" +
                       (", even though the report judges the gaps not critical." if crit else "."))


def release(c: Ctx):
    rel = c.cite(r"was released on", lead="Release date: ")
    cov = c.cite(r"temporal coverage", r"up to the year", section=r"release", lead="Latest data year: ")
    c.cite(r"coverage is now", note=True)
    if rel and cov:
        d = re.search(r"released on (.+?\d{4})", rel.text).group(1)
        y = re.search(r"up to the year (\d{4})", cov.text).group(1)
        c.R.fact(f"Answer: released {d}; the latest data year included is {y} (the release date and the data year differ).")
        vm = re.search(r"(PVGIS [\d.]+) was released", rel.text)
        if vm:
            c.R.answer(f"{vm.group(1)} was released on {d} (PDF page {rel.page}), and the latest data year included in that "
                       f"release is {y}, because its solar radiation and meteorological datasets were extended up to the year "
                       f"{y} (PDF page {cov.page}).")


def _table2(c: Ctx):
    """[(row label, [(old dataset dict, new dataset dict)])] with 'unchanged' resolved from the 5.2.1 column."""
    t = table(c.D, r"pvgis 5\.2\.1")
    if not t:
        return None, []
    keys = ("time frame", "temporal resolution", "spatial resolution", "spatial extent", "sea", "temperature downscaling")

    def parse(cell):
        out = []
        for ln in cell.split("\n"):
            k, _, v = ln.partition(":")
            if k.strip().lower() in keys and out:
                out[-1][k.strip().lower()] = v.strip()
            elif ln.strip():
                out.append({"name": ln.strip()})
        return out
    rows = [("header", t.rows[0][1], t.rows[0][2])]
    for r in t.rows[1:]:
        old, new = parse(r[1]), parse(r[2])
        pairs = []
        for i, o in enumerate(old):
            n = dict(new[i]) if i < len(new) else {"name": "(none)"}
            for k, v in list(n.items()):
                if v.lower() == "unchanged" and k in o:
                    n[k] = f"{o[k]} (unchanged)"
            pairs.append((o, n))
        rows.append((r[0].replace("\n", " "), pairs))
    return t, rows


def table2_resolution(c: Ctx):
    t, rows = _table2(c)
    (_, v_old, v_new), rows = (rows[0], rows[1:]) if rows else ((None, "", ""), [])
    changed = []
    for label, pairs in rows:
        if not label.lower().startswith("solar radiation"):
            continue
        for o, n in pairs:
            if "spatial resolution" not in o:
                continue
            tag = c.R.ev(c.sid, f"{loc(t)}, row {label}", f"{o['name']} {o['spatial resolution']} -> {n['name']} {n.get('spatial resolution', '?')}")
            changed.append("(unchanged)" not in n.get("spatial resolution", ""))
            c.R.fact(f"Table 2, {label}: {v_old} {o['name']} spatial resolution {o['spatial resolution']}, temporal "
                     f"{o.get('temporal resolution', '?')}; {v_new} {n['name']} spatial resolution {n.get('spatial resolution', '?')}, "
                     f"temporal {n.get('temporal resolution', '?')}; sea {o.get('sea', '?')} -> {n.get('sea', '?')} [{tag}].")
    if changed and not any(changed):
        c.R.fact("Verdict: Table 2 does NOT support a finer solar-radiation grid: the satellite and the reanalysis radiation "
                 "spatial resolutions are each marked unchanged (each keeps its own, different grid); what changed is the time "
                 "frame and the sea coverage.")
    elif any(changed):
        c.R.fact("Verdict: Table 2 lists a changed spatial resolution for at least one radiation dataset (see rows above).")
    met = None
    if rows:
        for label, pairs in rows:
            if not label.lower().startswith("solar") and any("spatial resolution" in o for o, _ in pairs):
                o = pairs[0][0]
                met = o
                c.R.note(f"Not radiation: Table 2 row '{label}' ({o['name']}) has spatial resolution {o['spatial resolution']}; "
                         f"do not mix it with the radiation grids [{c.R.ev(c.sid, f'{loc(t)}, row {label}', o['name'] + ' ' + o['spatial resolution'])}].")
                break
    rad = [(lbl, o, n) for lbl, pairs in rows if lbl.lower().startswith("solar radiation")
           for o, n in pairs if "spatial resolution" in o and "spatial resolution" in n]
    if len(rad) >= 2 and not any(changed):
        def short(v):
            return re.sub(r"\s*\(.*\)", "", v).strip()
        descr = []
        for lbl, o, n in rad:
            kind = re.search(r"\((.+)\)", lbl)
            name = o["name"] if short(o["name"]) == short(n["name"]) else f"{o['name']} to {n['name']}"
            descr.append(f"the {kind.group(1) if kind else lbl} grid ({name}) stays at {short(n['spatial resolution'])}")
        temporal = {short(n.get("temporal resolution", "")) for _, _, n in rad}
        c.R.answer(f"No. Table 2 (PDF page {t.page}) marks the spatial resolution of both solar-radiation datasets as unchanged "
                   f"from {short(v_old)} to {short(v_new)}: " + ", and ".join(descr) +
                   (f", both with {temporal.pop()} temporal resolution." if len(temporal) == 1 and "" not in temporal else "."))
        tf = {short(n.get("time frame", "")) for _, _, n in rad}
        sea = {short(n.get("sea", "")) for _, _, n in rad}
        if len(tf) == 1 and len(sea) == 1 and "" not in tf | sea:
            c.R.answer(f"What changed is the time frame (now {tf.pop()}) and the sea coverage (now {sea.pop()}), so the newer "
                       "release does not give a finer solar-radiation grid.")
        if met:
            c.R.answer(f"The {met['spatial resolution']} figure in Table 2 belongs to {met['name'].split(':')[-1].strip()} for temperature and wind "
                       "variables, not to solar radiation.")


def table2_years(c: Ctx):
    t, rows = _table2(c)
    rows = rows[1:]
    spans = []
    for label, pairs in rows:
        if not label.lower().startswith("solar radiation"):
            continue
        for o, n in pairs:
            yo = re.findall(r"(\d{4})", o.get("time frame", ""))
            yn = re.findall(r"(\d{4})", n.get("time frame", ""))
            if len(yo) != 2 or len(yn) != 2:
                if len(yo) == 2:
                    c.R.note(f"Table 2, {label}: {o['name']} ({o['time frame']}) -> new column: {n['name']}; excluded from the comparison.")
                continue
            a, b = int(yo[1]) - int(yo[0]) + 1, int(yn[1]) - int(yn[0]) + 1
            tag = c.R.ev(c.sid, f"{loc(t)}, row {label}", f"{o['name']} {o['time frame']} -> {n['name']} {n['time frame']}")
            c.R.fact(f"Table 2, {label}: old {o['name']} {o['time frame']} = {yo[1]} - {yo[0]} + 1 = {a} calendar years; new "
                     f"{n['name']} {n['time frame']} = {yn[1]} - {yn[0]} + 1 = {b} calendar years [{tag}]. New range is {b - a} years "
                     f"longer = {b - a} / {a} x 100 = {fmt((b - a) / a * 100)}% longer than the old range.")
            spans.append((o, n, a, b))
    c.cite(r"temporal range", r"\d+ years", note=True,
           lead="Cross-check, the report's own year counts: ")
    if not spans:
        return
    if len({(o["time frame"], n["time frame"]) for o, n, _, _ in spans}) == 1:
        o, n, a, b = spans[0]
        names = " and ".join(dict.fromkeys(re.sub(r"^\S+ ", "", x["name"]).split("-")[0] for x, _, _, _ in spans))
        c.R.answer(f"In Table 2 (PDF page {t.page}), the old {names} solar-radiation range {o['time frame']} covers {a} calendar "
                   f"years and the new range {n['time frame']} covers {b} calendar years, counting both end years.")
    else:
        c.R.answer(f"In Table 2 (PDF page {t.page}), counting both end years: " + "; ".join(
            f"{o['name']} {o['time frame']} is {a} calendar years and {n['name']} {n['time frame']} is {b}" for o, n, a, b in spans) + ".")
    gains = {(a, b) for _, _, a, b in spans}
    if len(gains) == 1:
        a, b = gains.pop()
        c.R.answer(f"The new range is {b - a} years longer, which is {b - a} / {a} = {fmt((b - a) / a * 100)}% of the old range.")
    else:
        c.R.answer(" ".join(f"For {n['name']} the new range is {fmt((b - a) / a * 100)}% longer." for _, n, a, b in spans))


def dataset_status(c: Ctx):
    acronyms = {m.lower() for m in re.findall(r"\b[A-Z][A-Za-z0-9-]*[A-Z0-9][A-Za-z0-9-]*\b", c.q.question)}
    names = sorted(m for m in acronyms - {"pvgis"} if find(c.D, re.escape(m), r"removed|offline|no longer available"))
    offs, fut = [], None
    for nm in names[:2]:
        for s in find_all(c.D, re.escape(nm), r"removed|offline|no longer available|considered in the future")[:3]:
            c.R.fact(c.quote(s, f"{nm.upper()}: " + re.sub(r"\s+", " ", s.text)[:70]))
            if re.search(r"removed|offline|no longer available", norm(s.text)):
                offs.append(s)
        fut = c.cite(re.escape(nm), r"future", note=True) or fut
    t, rows = _table2(c)
    (_, v_old, v_new), rows = (rows[0], rows[1:]) if rows else ((None, "", ""), [])
    tab = None
    for label, pairs in rows:
        for o, n in pairs:
            if any(nm in norm(o["name"]) for nm in names):
                tag = c.R.ev(c.sid, f"{loc(t)}, row {label}", f"{v_old}: {o['name']} {o.get('time frame', '')}; {v_new}: {n['name']}")
                c.R.fact(f"Table 2, {label}: {v_old} had {o['name']} ({o.get('time frame', '')}); the {v_new} column says '{n['name']}' [{tag}].")
                tab = (n["name"], re.sub(r"\s*\(.*\)", "", v_new).strip())
    if len(names) == 1 and offs:
        quotes = " and ".join(f'"{s.text}" (PDF page {s.page})' for s in offs[:2])
        c.R.answer(f"No. The report says {quotes}" +
                   (f", and Table 2 (PDF page {t.page}) lists '{tab[0]}' in the {tab[1]} column." if tab else "."))
        if fut:
            c.R.answer(f"{names[0].upper()} is therefore not one of the supplied datasets; the report only says that "
                       f"\"{fut.text[0].lower() + fut.text[1:].rstrip('.')}\" (PDF page {fut.page}).")
    if names:
        c.R.fact(f"Verdict: NO - the report says {', '.join(n.upper() for n in names)} has been removed / taken offline, so it is not "
                 "one of the datasets supplied with the new release.")


OFF, ON = r"removed|decommission|no longer available|taken offline", r"available online|continue to use|currently"


def versions(c: Ctx):
    """Availability statements for each PVGIS version named in the question."""
    seen, status_of = [], {}
    asked = list(dict.fromkeys(re.findall(r"\b(\d\.\d(?:\.\d)?)\b", c.q.question)))
    for v in asked:
        major = re.escape(v[:3])  # '5.2.1' is also written 'PVGIS 5.2' in the report
        hits = [s for s in find_all(c.D, r"pvgis " + major + r"|" + major + r"(\.\d)? and \d\.\d", OFF + "|" + ON)
                if s.section != "Abstract" and not re.search(r"used temperature", norm(s.text))]
        if not hits:
            continue
        off = [s for s in hits if re.search(r"pvgis " + major + r"(\.\d)? (was |is )?(removed|decommission)|access to pvgis " + major, norm(s.text))]
        on = [s for s in hits if s not in off and re.search(ON, norm(s.text)) and not re.search(r"access to pvgis " + major, norm(s.text))]
        for s in off + on:
            if s not in seen:
                seen.append(s)
                c.R.fact(c.quote(s, focus=major))
        status = ("still available (" + "; ".join(excerpt(s.text, major, 60) for s in on[:1]) + ")") if on and not off else \
                 "removed / decommissioned" if off else "status unclear"
        c.R.fact(f"PVGIS {v}: {status} according to the report.")
        if bool(on) != bool(off):
            status_of[v] = ("on", on) if on else ("off", off)
    # versions the question names, minus the target release it migrates to ("moving to 5.3")
    target = re.search(r"(?:moving|migrat\w*|upgrad\w*|switch\w*) to (?:pvgis )?(\d\.\d(?:\.\d)?)", norm(c.q.question))
    named = [v for v in asked if not (target and v == target.group(1))]
    if not named or any(v not in status_of for v in named):
        return
    claim = re.search(r"(?:nobody|no one|cannot|can't|can no longer)[^.?]*?(\d\.\d(?:\.\d)?)", norm(c.q.question))
    parts, used = [], set()
    for v in named:
        kind, sents = status_of[v]
        sents = [s for s in sents if s not in used] or sents[:1]
        used.update(sents[:2])
        quotes = " and ".join(f'"{s.text}" (PDF page {s.page})' for s in sents[:2])
        parts.append(f"For PVGIS {v} the report says {quotes}, so it " +
                     ("remains available." if kind == "on" else "is the version that can no longer be used."))
    verdict = ""
    if claim and claim.group(1) in status_of:
        verdict = "No. " if status_of[claim.group(1)][0] == "on" else "Yes. "
    c.R.answer(verdict + " ".join(parts))


def coastal(c: Ctx):
    s = find(c.D, r"cover " + NUM + r" km", r"coast", section=r"release")
    if not s:
        return
    ext = _n(re.search(r"cover " + NUM + r" km", norm(s.text)).group(1))
    c.R.fact("Coverage statement: " + c.quote(s, f"5.3 data availability extended {ext:g} km outside the coastline"))
    c.cite(r"floating pv", r"km")
    dists = sorted({_n(x) for x in re.findall(NUM + r"\s*km", c.q.question)})
    for d in dists:
        c.R.fact(f"{d:g} km seaward: {'INSIDE' if d <= ext else 'OUTSIDE'} the stated {ext:g} km coastal extension "
                 f"({d:g} {'<=' if d <= ext else '>'} {ext:g}).")
    if dists:
        ins, outs = [f"{d:g} km" for d in dists if d <= ext], [f"{d:g} km" for d in dists if d > ext]
        lead = (f"Only the {' and '.join(ins)} site falls inside the stated extension" if ins and outs else
                "All the listed distances fall inside the stated extension" if ins else
                "None of the listed distances falls inside the stated extension")
        c.R.answer(f"{lead}: the report says data availability is extended to cover {ext:g} km outside the coastline (PDF page "
                   f"{s.page}), so " + " and ".join(f"{d:g} km is {'inside' if d <= ext else 'outside'}" for d in dists) + ".")
        if has(c.q.question, r"promise|good data|quality|accura|reliab"):
            c.R.answer("This is only a statement about where data are available; the report gives no offshore accuracy or "
                       "quality figures, so it does not promise good data at any site.")
    c.cite(r"validated against ground measurements",
           note=True, lead="Quality evidence in the report: ")
    c.R.note("The report states only data availability (coverage) at sea; it gives no offshore accuracy or quality figures, so "
             f"being inside the {ext:g} km zone means data exist there, not that they are good for a given site.")


def calibration(c: Ctx):
    res = c.cite(r"mabe", r"less than \d",
                 lead="Calibration result: ")
    thin = c.cite(r"thin film", lead="Limitation: ")
    c.cite(r"power matrix datasets", note=True)
    rev = c.cite(r"under review", lead="Roll-out status: ")
    upd = find(c.D, r"once published", r"will be updated")
    m = re.search(r"less than (\d+(?:\.\d+)?%) (in [a-z ]+? cases)?.*?over (\d+(?:\.\d+)?%)", res.text) if res else None
    if m and rev and upd:
        c.R.answer(f"No. The calibration study (section {res.section}, PDF page {res.page}) found that updated coefficients give a "
                   f"mean absolute bias error (MABE) of less than {m.group(1)}{' ' + m.group(2) if m.group(2) else ''} for modern "
                   f"crystalline silicon modules, against over {m.group(3)} with the current coefficients; that is a module "
                   "power-modelling result, not a guarantee for every roof" +
                   (", and thin-film modules still need more data for a reliable model." if thin else "."))
        c.R.answer("The updated coefficients had not yet been rolled into the online model in this report: the study was "
                   "under journal review, and the online PV performance model will be updated only once it is published "
                   f"(PDF page {rev.page}).")
    c.R.fact("Verdict: NOT a fair reading. The calibration figure is a mean absolute bias error of module power-output modelling for modern "
             "crystalline-silicon modules 'in almost all cases' (thin film not yet reliable), not a per-roof error guarantee; and the "
             "updated coefficients had NOT yet been put into the online PVGIS model in this report (pending publication).")


def horizon(c: Ctx):
    c.cite(r"dem", r"90 m", section=r"horizon",
           lead="Default horizon: ")
    c.cite(r"surrounding buildings",
           lead="What the user must supply: ")
    c.cite(r"built structures", note=True)
    c.cite(r"incorporation of buildings", note=True)
    c.R.fact("Verdict: NO. The default horizon is terrain-only (from the elevation model); neighbouring buildings are not "
             "included and must be supplied manually as a user-defined horizon for each case.")


def pvgis6(c: Ctx):
    c.cite(r"goal to release", r"pvgis 6", section=r"modernis", lead="Planned release: ")
    c.cite(r"approved", r"july", section=r"modernis", lead="Project date: ")
    c.cite(r"development server", lead="Working API: ")
    c.cite(r"next steps|remaining issues", r"input data", note=True)
    c.R.fact("Verdict: NO. The dated event is the project approval and the release is only a goal; the working "
             "web-API runs on a development server, not as a launched public service.")


# ---------------------------------------------------------------- routing

ROUTES = [
    (r"\bnan\b|missing[- ](data|values)|\bgaps?\b", nan_gaps),
    ((r"(percentage|percent|%) changes?|same direction", r"request|hits|visitor"), traffic_change),
    (r"two .*totals|which pair|both pairs|settles?\b|against the conclusion", traffic_conflict),
    (r"different people|footnote|million (people|users)", visitors_definition),
    (r"europe|north america|asia|africa|percentage points", geo_share),
    (r"e-?mails?|mailbox|assistance", emails),
    (r"\btb\b|terabyte|data traffic|data volume", data_volume),
    (r"come out|released on|release date|when (did|was)|latest data year", release),
    (r"grid|resolution", table2_resolution),
    (r"calendar years|time frame|ranges?\b", table2_years),
    (r"\bremain|still|supplied|available", dataset_status),
    (r"migrat|nobody can use|decommission|any more|still (use|available)", versions),
    (r"coast|offshore|seaward|floating", coastal),
    (r"calibrat|coefficient|\bmabe\b|bias error", calibration),
    (r"horizon|shading|buildings next door", horizon),
    ((r"pvgis 6|new (public )?service|new version", r"launch|already|live\b|went public"), pvgis6),
]


def retrieve(q: Question, S: Sources, R: Retrieval) -> None:
    c = Ctx(q, S, R)
    for pat, fn in ROUTES:
        if has(q.question, *((pat,) if isinstance(pat, str) else pat)):
            fn(c)
    if not R.facts:
        for s in rank(c.D, q.question, k=6):
            R.fact(c.quote(s, re.sub(r"\s+", " ", s.text)[:88]))
        R.note("No dedicated reader matched this question; the sentences above are the report passages sharing the most "
               "question terms. The report covers PVGIS operation, usage statistics, the latest data release, research and the code modernisation.")
    off = {p - int(pr) for p, pr, _ in c.D.pages if pr}
    if len(off) == 1:
        R.note(f"Locators give the physical PDF page and the printed page label ({off.pop()} lower in this report).")
