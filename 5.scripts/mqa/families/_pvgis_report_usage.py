"""Shared context (quoting with locators) and the usage-statistics readers of the PVGIS report family:
web traffic, visitor geography, mailbox emails and data volume."""
import re

from ..core import fmt, has, norm
from ._pvgis_report_doc import find, load, loc, table

FILE = "PVGIS_Status_Report_2024.pdf"
NUM = r"(\d[\d,]*(?:\.\d+)?)"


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
    c.R.answer(f"Using section {t['s'].section} (PDF page {t['s'].page}), requests (hits) went from {h0} in {t['y0']} to "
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
    c.R.answer(f"Section {t['s'].section} (PDF page {t['s'].page}) reports {fmt(t['hits'], 0)} million hits and {t['vis']:g} million "
               f"unique visitors for {t['y']}, while section {concl.section} (PDF page {concl.page}) reports {m.group(1)} million hits "
               f"and {m.group(2)} million unique visitors{' ' + tail.group(1) if tail else ''}.")
    extra = []
    am = re.search(r"more than " + NUM + r" million users and over " + NUM + r" million hits", ab.text) if ab else None
    if am:
        extra.append(f"the abstract's 'more than {am.group(1)} million users and over {am.group(2)} million hits' "
                     f"(PDF page {ab.page}) is closer to section {t['s'].section.split(' ')[0]}")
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
        c.R.answer(f"No. Section {t['s'].section} (PDF page {t['s'].page}) reports {t['vis']:g} million unique visitors for {t['y']}, but "
                   f"footnote {dm.group(1)} defines unique visitors as {dm.group(2)}" +
                   (", and the report itself calls this definition debatable" if deb else "") +
                   ", so the figure counts IP-address views per day, including automated spiders, not different people.")
        cm = re.search(NUM + r" million unique visitors", concl.text) if concl else None
        if cm and _n(cm.group(1)) != t["vis"]:
            c.R.answer(f"Section {concl.section} also gives a different figure, {cm.group(1)} million unique "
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


