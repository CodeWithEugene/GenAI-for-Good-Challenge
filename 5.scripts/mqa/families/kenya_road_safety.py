"""World Bank 2024 Kenya road-safety policy report, cover-omitted 30-page excerpt (+ PageMap, guide, attribution).

Every figure is parsed from the PDF text layer at run time with wording-anchored regexes; raster-only
figure labels and legends come from cached tesseract OCR. Locators give the excerpt physical page, the
original physical page from PageMap.json and the printed page label.
"""
import re

from ..core import Question, Retrieval, Sources, fmt, norm
from . import _kenya_road_safety_pdf as K

PDF = "Kenya_Road_Safety_Report_Excerpt.pdf"
PAGEMAP = "PageMap.json"
GUIDE = "SourceGuide.txt"
STOP = set("the a an of in on to and or for is are was were be by with that this what which how many much did does "
           "do it its as at from can could would should we our i my me you your any there their than then into "
           "report".split())


def match(q: Question) -> bool:
    return Sources(q.source_ids).has(PDF)


def _num(s):
    return float(s.replace(",", ""))


class Doc:
    def __init__(self, S, R):
        self.S, self.R = S, R
        self.sid = S.sid(PDF)
        self.path = str(S.path(PDF))
        self.pm = str(S.path(PAGEMAP)) if S.has(PAGEMAP) else None
        self.pages = K.pages(self.path, self.pm)

    def loc(self, ns):
        def one(n):
            p = self.pages[n - 1]
            return f"excerpt p.{n}" + (f" (original p.{p['original']}" if p["original"] else " (") + \
                (f", printed p.{p['label']})" if p["label"] else ")")
        return " to ".join(one(n) for n in sorted(set(ns)))

    def find(self, pattern, claim):
        """Regex over the page flow; registers evidence; returns (match, tag) or (None, None)."""
        m, ns = K.search(self.path, self.pm, pattern)
        if not m:
            return None, None
        return m, self.R.ev(self.sid, self.loc(ns), claim(m))

    def sentence(self, pattern):
        """The sentence (within one page) matching pattern -> (text, page) or (None, None)."""
        for n, s in K.sentences(self.path, self.pm):
            if re.search(pattern, s, re.I):
                return s, n
        return None, None


def _repair(d, q, R):
    m, t = d.find(r"proxied ([a-z ]+?) by the amount of (repair costs)[^.]*?decreased by US\$\s?(\d+(?:\.\d+)?) per day "
                  r"\((\d+(?:\.\d+)?) percent\)", lambda m: f"repair costs fell US${m[3]} per day ({m[4]} percent)")
    if not m:
        return False
    cut, pct = _num(m[3]), _num(m[4])
    before = cut / (pct / 100)
    R.fact(f"Back-of-envelope (taking US${m[3]}/day = {m[4]}% literally): repair costs before = {m[3]} / {pct / 100:g} = "
           f"US${fmt(before)} per day ({before:.4f}); after = {fmt(before)} - {m[3]} = US${fmt(before - cut)} per day "
           f"({before - cut:.4f}) [{t}]. These are rough implied values, not figures stated in the report.")
    firms, t2 = d.find(r"monitoring device for\s+(\d+) firms \(vehicle owners\)", lambda m: f"RCT with {m[1]} firms")
    R.fact(f"The {m[4]}% is a reduction in the owners' {m[2]}, which the study used to proxy {m[1]}, not a reduction in "
           f"fatal crashes; the monitoring study ({f'{firms[1]} firms, ' if firms else ''}vehicle owners) reports no crash "
           f"or fatality outcome [{t}].")
    R.answer(f"Taking the reported US${m[3]}-a-day reduction as {m[4]}% literally, daily repair costs were roughly "
             f"{m[3]} / {pct / 100:g} = US${fmt(before)} before the monitoring intervention and US${fmt(before)} - {m[3]} = "
             f"US${fmt(before - cut)} after (implied estimates, not figures stated in the report).")
    if re.search(r"fatal|crash|something else|reduction in", norm(q.question)):
        R.answer(f"The {m[4]}% was not a reduction in fatal crashes: it was the fall in the vehicle owners' {m[2]}, which "
                 f"the study used as a proxy for {m[1]}.")
    return True


def _hotspots(d, q, R):
    e, es = _early_findings(d)
    m, t = d.find(r"(\d+) high-risk locations in\s+(\w+) represent (\d+)% of the\s+deaths and (\d+)% of the injuries",
                  lambda m: f"{m[1]} high-risk locations in {m[2]} = {m[3]}% of deaths, {m[4]}% of injuries{es}")
    if not m:
        return False
    when = f", from its {e[2]}-{e[3]} early findings" if e else ""
    R.fact(f"Report: {m[1]} high-risk locations in {m[2]} represent {m[3]}% of the deaths and {m[4]}% of the injuries "
           f"across the city [{t}].")
    qt = norm(q.question)
    deaths = re.search(r"([\d,]+)\s+(?:road\s+)?deaths", qt)
    inj = re.search(r"([\d,]+)\s+(?:road\s+)?injuries", qt)
    parts = []
    if deaths:
        parts.append(f"deaths {deaths[1]} x {m[3]}% = {fmt(_num(deaths[1]) * _num(m[3]) / 100, 0)}")
    if inj:
        parts.append(f"injuries {inj[1]} x {m[4]}% = {fmt(_num(inj[1]) * _num(m[4]) / 100, 0)}")
    if parts:
        R.fact("Scenario estimate (hypothetical totals from the question, not report data): " + "; ".join(parts) +
               f" would fall at the {m[1]} sites.")
    R.note(f"The shares describe the report's {m[2]} risk mapping; applying them to other totals is an assumption.")
    if deaths and inj:
        nd, ni = _num(deaths[1]) * _num(m[3]) / 100, _num(inj[1]) * _num(m[4]) / 100
        R.answer(f"Scenario estimates: if the report's shares for its {m[1]} high-risk {m[2]} locations ({m[3]}% of deaths "
                 f"and {m[4]}% of injuries{when}) applied to {fmt(_num(deaths[1]), 0)} road deaths and {fmt(_num(inj[1]), 0)} "
                 f"injuries, about {fmt(nd, 0)} deaths and {fmt(ni, 0)} injuries would fall at those sites.")
        R.answer("These are hypothetical scenario figures built on the report's shares, not numbers reported for any real "
                 "period.")
    return True


def _early_findings(d):
    """(match, scope text for an evidence claim): the box heading that fixes place and period of the bullets."""
    e, _ = K.search(d.path, d.pm, r"Early findings from the analysis of\s+RTCs in (\w+) from (\d{4})-(\d{4})")
    return e, (f" (early findings, RTCs in {e[1]} {e[2]}-{e[3]})" if e else "")


def _pedestrians(d, q, R):
    e, es = _early_findings(d)
    m, t = d.find(r"(\d+)% of RTC deaths are\s+pedestrians", lambda m: f"{m[1]}% of RTC deaths are pedestrians{es}")
    if not m:
        return False
    scope = f"in {e[1]} from {e[2]} to {e[3]}" if e else ""
    R.fact(f"The {m[1]}% is from the report's early findings on road traffic crashes {scope}: \"{m[1]}% of RTC deaths are "
           f"pedestrians\" [{t}]." + (f" It is a {e[1]} city figure for that period, not a national figure." if e else ""))
    if e:
        R.fact(f"Headline keeping place and period: \"{m[1]}% of road traffic deaths in {e[1]} in {e[2]}-{e[3]} were "
               f"pedestrians\" (early findings).")
    p, t2 = d.find(r"data digitized from NPS\s+for the city of (\w+)\s+shows that, for (\d{4}), (\d+) percent of crashes\s+"
                   r"involved a fatality.{0,60}?(\d+) percent involved a pedestrian",
                   lambda m: f"{m[2]}: {m[4]}% of crashes involved a pedestrian")
    if p:
        R.note(f"Do not mix with a different measure: for {p[2]} in {p[1]}, {p[4]} percent of crashes (not deaths) involved "
               f"a pedestrian [{t2}].")
    if e:
        # the place the question's own claim attaches to the figure: text right after its first mention
        place = re.search(r"in ([A-Z]\w+)", q.question.split(m[1] + "%", 1)[1][:60]) if m[1] + "%" in q.question else None
        wrong = f", not in {place[1]} as a whole" if place and place[1] != e[1] else ""
        R.answer(f"The {m[1]}% figure is in the report, but it comes from early findings on road traffic crashes in {e[1]} "
                 f"from {e[2]} to {e[3]}: {m[1]}% of road-traffic-crash deaths there were pedestrians{wrong}.")
        R.answer(f"A headline that keeps the place and period right is: \"{m[1]}% of road traffic deaths in {e[1]} in "
                 f"{e[2]}-{e[3]} were pedestrians.\"")
    return True


def _tweets(d):
    return d.find(r"([\d,]+) transport-related tweets, of which\s+([\d,]+) were reports of crashes on Twitter, which "
                  r"represent ([\d,]+) unique crashes", lambda m: f"{m[1]} tweets; {m[2]} crash reports; {m[3]} unique crashes")


def _crowd(d, q, R):
    m, t = _tweets(d)
    if not m:
        return False
    a, b, c = (_num(x) for x in (m[1], m[2], m[3]))
    sc = _tweet_scope(d)
    R.fact(f"Crowdsourcing ({sc}): {m[1]} transport-related tweets; {m[2]} were crash reports; these "
           f"represent {m[3]} unique crashes [{t}].")
    R.fact(f"Crash reports as share of transport tweets = {m[2]} / {m[1]} = {fmt(b / a * 100)}% ({b / a * 100:.4f}%). "
           f"Reports per distinct crash = {m[2]} / {m[3]} = {fmt(b / c)}.")
    R.answer(f"In the crowdsourcing work ({sc}), {m[2]} of the {m[1]} transport-related tweets were crash reports, about "
             f"{fmt(b / a * 100)}%.")
    R.answer(f"Those {m[2]} crash reports represented {m[3]} distinct crashes, so about {fmt(b / c)} reports per distinct "
             f"crash (the three counts are {m[1]} tweets, {m[2]} crash reports and {m[3]} unique crashes).")
    return True


def _tweet_scope(d):
    """'X/Twitter, Nairobi, 2012-23' parsed from the dataset bullet; generic wording if absent."""
    m, _ = K.search(d.path, d.pm, r"derived from X\s+\(formerly Twitter\) tweets reported by\s+bystanders for the city of "
                                  r"(\w+) \((\d{4})\D{1,3}(\d{2,4})\)")
    return f"X/Twitter, {m[1]}, {m[2]}-{m[3]}" if m else "X/Twitter"


def _police_scope(d):
    m, _ = K.search(d.path, d.pm, r"crash dataset from NPS records\s+for the city of (\w+) \((\d{4})\D{1,3}(\d{2,4})\)")
    return f"{m[2]}-{m[3]}" if m else None


def _combined(d, q, R):
    m, t = _tweets(d)
    p, tp = d.find(r"digitized\s+([\d,]+) paper-based reports containing\s+crashes with injuries and fatalities from (\d+)"
                   r"\s+police stations in (\w+)", lambda m: f"{m[1]} paper police reports from {m[2]} stations")
    if not (m and p):
        return False
    ps, ts = _police_scope(d), _tweet_scope(d)
    R.fact(f"Police source: the team digitized {p[1]} paper-based NPS reports of crashes with injuries and fatalities from "
           f"{p[2]} police stations in {p[3]}{f' ({ps})' if ps else ''} [{tp}]. Crowdsourced source ({ts}): {m[2]} "
           f"crash-report tweets that represent {m[3]} unique crashes [{t}].")
    total = _num(p[1]) + _num(m[3])
    R.fact(f"Adding them gives {fmt(total, 0)}, but that is not a count of distinct crashes: police figures are reports and "
           f"the two sources cover the same city and years, so one crash can appear in both; the report describes no "
           f"cross-source de-duplication. {fmt(total, 0)} also equals the number of crash-report tweets ({m[2]}), not "
           f"distinct crashes, so the label would be doubly misleading." if fmt(total, 0) == m[2] else
           f"Adding them gives {fmt(total, 0)}, but the report describes no de-duplication between police and "
           f"crowdsourced crashes, which cover the same city and years, so the sum is not a count of distinct crashes.")
    R.note("Write the combined summary as two separate counts with their units (police reports; unique crowdsourced "
           "crashes) rather than one distinct-crash total.")
    R.answer(f"No, putting {fmt(total, 0)} distinct crashes in the combined summary would be misleading.")
    R.answer(f"The {p[1]} are digitised police reports of injury and fatal crashes from {p[2]} {p[3]} police stations"
             f"{f' ({ps})' if ps else ''}, while the {m[3]} are distinct crashes identified from crowdsourced tweets "
             f"({ts}), so the same crash can appear in both sources and the report describes no de-duplication between them.")
    if fmt(total, 0) == m[2]:
        R.answer(f"{fmt(total, 0)} is also the report's count of crash-report tweets, not of distinct crashes, so give the "
                 "two counts separately with their own labels instead.")
    else:
        R.answer("Give the two counts separately with their own labels instead.")
    return True


def _curfew(d, q, R):
    m, t = d.find(r"curfews\s+lead to large reductions in crashes during the\s+curfew hours.{0,200}?these reductions can be "
                  r"fully offset by an\s+increase in crashes during the hours before the\s+curfew when people rush to get "
                  r"home", lambda m: "curfew-hour reductions can be fully offset by more crashes just before curfew")
    if not m:
        return False
    s, t2 = d.find(r"These spillover effects result\s+from a behavioral response to the curfew.{1,3}increased driving "
                   r"speed.{1,3}leading to higher crash\s+rates", lambda m: "spillover: higher speeds before curfew")
    R.fact(f"What the argument misses: the report finds curfews cut crashes during curfew hours, but these reductions can be "
           f"fully offset by an increase in crashes in the hours before the curfew, when people rush to get home [{t}]"
           + (f"; the spillover comes from a behavioural response, increased driving speed, leading to higher crash rates "
              f"[{t2}]." if s else "."))
    R.fact("So fewer crashes during curfew hours does not show fewer crashes overall; the whole day, including the "
           "pre-curfew hours, must be counted.")
    R.answer("The argument leaves out the hours just before the curfew: the report finds that curfews cut crashes during "
             "curfew hours, but these reductions can be fully offset by an increase in crashes in the hours before the "
             "curfew, when people rush to get home"
             + (", a behavioural response of higher driving speeds that raises crash rates." if s else "."))
    R.answer("So fewer crashes during curfew hours does not show that curfews reduced crashes overall; the pre-curfew "
             "rise has to be counted too.")
    return True


def _counties_share(d, q, R):
    a, ta = d.find(r"eight counties with the\s+highest number of crashes, representing (\d+(?:\.\d+)?)\s+percent of "
                   r"fatalities across Kenya", lambda m: f"eight counties = {m[1]} percent of fatalities")
    b, tb = d.find(r"(\d+(?:\.\d+)?) percent of fatalities in Kenya occur in (\d+)\s+\(out of (\d+)\) counties",
                   lambda m: f"{m[1]} percent of fatalities in {m[2]} of {m[3]} counties")
    if not (a and b):
        return False
    x, y = _num(a[1]), _num(b[1])
    per, _ = K.search(d.path, d.pm, r"fatal\s+crashes from NPS records at the\s+national level.{0,40}?\((\d{4})\D{1,3}(\d{2,4})\)")
    period = f" ({per[1]}-{per[2]} NPS fatal-crash data)" if per else ""
    R.fact(f"The report states {a[1]} percent [{ta}] and {b[1]} percent ({b[2]} of {b[3]} counties) [{tb}] for the "
           f"high-risk counties' share of Kenya's fatalities{period}. Gap = {fmt(abs(x - y), 1)} percentage points.")
    rounds = fmt(y, 0) == fmt(x, 0) if x == int(x) else fmt(x, 0) == fmt(y, 0) and y == int(y)
    R.fact(f"Not necessarily a contradiction: {b[1]} rounded to a whole number is {fmt(y, 0)}, so {a[1]} is most likely the "
           f"rounded form of the same figure." if rounds else "The two figures do not round to each other.")
    if rounds:
        R.answer(f"The two figures are {fmt(abs(x - y), 1)} percentage points apart ({a[1]}% versus {b[1]}%).")
        R.answer(f"That is not necessarily a contradiction: {b[1] if x == int(x) else a[1]}% rounds to "
                 f"{fmt(y if x == int(x) else x, 0)}%, and both statements describe the share of Kenya's road fatalities in "
                 f"the same {b[2]} high-risk counties (out of {b[3]}){period}, so one is most likely the rounded form of the "
                 "other.")
    return True


def _figure(d, q, R, n):
    page = next((p for p in d.pages if any(re.match(rf"Figure {n}\.", ln) for ln in p["lines"])), None)
    if not page:
        return False
    lines = page["lines"]
    i = next(j for j, ln in enumerate(lines) if re.match(rf"Figure {n}\.", ln))
    caption = lines[i]
    src = next((j for j, ln in enumerate(lines) if ln.startswith("Source:")), None)
    source = " ".join(lines[src:src + 2]) if src is not None else ""
    t = R.ev(d.sid, d.loc([page["n"]]) + f", Figure {n}", caption[:80])
    R.fact(f"{caption} [{t}]" + (f"; {source}" if source else ""))
    leg = K.legend(d.path, d.pm, page["n"])
    title = set(re.findall(r"\w+", leg["title"].lower())) if leg else set()
    words = K.figure_words(d.path, d.pm, page["n"])
    labels = []
    for w, c, *_ in sorted(words, key=lambda w: (w[3], w[2])):
        if c >= 80 and re.fullmatch(r"[A-Z][a-z]{2,}", w) and w.lower() not in title and w not in labels:
            labels.append(w)
    if labels:
        tl = R.ev(d.sid, d.loc([page["n"]]) + f", Figure {n} map labels (OCR)", f"{len(labels)} labels: " + ", ".join(labels)[:70])
        R.fact(f"Place labels printed on Figure {n} (OCR of the map image, top to bottom): {len(labels)} labels: "
               + ", ".join(labels) + f" [{tl}].")
    if leg:
        ticks = ", ".join(f"{lab} ({col})" for lab, _, col, _ in leg["ticks"])
        hi = leg["ticks"][0] if leg["ticks"] else None
        tg = R.ev(d.sid, d.loc([page["n"]]) + f", Figure {n} colour legend (OCR)",
                  f"legend title '{leg['title']}'" + (f"; {hi[2]} end labelled {hi[0]}" if hi else ""))
        R.fact(f"Legend title (OCR) [{tg}]: '{leg['title']}', i.e. the number of fatal crashes per kilometre of road per year. "
               f"Colour bar from {leg['top_colour']} (top) to {leg['bottom_colour']} (bottom); tick labels {ticks}."
               + (f" The {hi[2]} end is labelled '{hi[0]}', the highest band: more than {hi[0].lstrip('>')} fatal crashes "
                  f"per km annually, i.e. the riskiest road segments." if hi and hi[0].startswith(">") else ""))
    s, ns = d.sentence(r"Risk mapping analysis groups crash\s+locations")
    if s:
        R.note(f"Method ({d.loc([ns])}): {s}")
    words_n = {"two": 2, "three": 3, "four": 4, "five": 5, "six": 6, "seven": 7, "eight": 8, "nine": 9, "ten": 10}
    want = re.search(r"\b(\d+|two|three|four|five|six|seven|eight|nine|ten)\s+(?:counties|places|labels)", norm(q.question))
    want_n = (int(want[1]) if want[1].isdigit() else words_n[want[1]]) if want else None
    hi = leg["ticks"][0] if leg and leg["ticks"] else None
    asks_red = "red" in norm(q.question)
    if len(labels) > 1 and leg and hi and hi[0].startswith(">") and (want_n is None or want_n == len(labels)) and \
            (not asks_red or hi[2] == "red"):
        cap = re.sub(rf"^Figure {n}\.\s*", "", caption)
        R.answer(f"Figure {n} (\"{cap}\"{', ' + source[0].lower() + source[1:].rstrip('.') if source else ''}) labels {len(labels)} "
                 f"counties: {', '.join(labels[:-1])} and {labels[-1]}.")
        R.answer(f"Its colour scale is titled \"{leg['title']}\", i.e. it measures the number of fatal crashes per kilometre "
                 f"of road per year, running from {leg['bottom_colour']} at the low end to {leg['top_colour']} at the high end.")
        R.answer(f"The {hi[2]} end is labelled \"{hi[0]}\", meaning more than {hi[0].lstrip('>')} fatal crashes per km per "
                 "year, the highest-risk road segments.")
    return True


def _feedback(d, q, R):
    m, t = d.find(r"feedback across (\d+) minibuses.{0,120}?on (\d+) of these vehicles, they\s+installed telematics devices",
                  lambda m: f"{m[1]} minibuses with feedback; telematics on {m[2]}")
    if not m:
        return False
    a, b = _num(m[1]), _num(m[2])
    R.fact(f"Passenger-feedback pilot: feedback on {m[1]} minibuses; telematics devices on {m[2]} of them [{t}]. "
           f"Share with telematics = {m[2]}/{m[1]} = {fmt(b / a * 100)}%; feedback without devices = {m[1]} - {m[2]} = "
           f"{fmt(a - b, 0)} minibuses.")
    why = []
    for pat in (r"data from\s+these sensors does not provide any context", r"Open-ended comments\s+provide information"):
        s, n = d.sentence(pat)
        if s:
            R.fact(f"Why comments: {s} [{R.ev(d.sid, d.loc([n]), s[:80])}]")
            why.append(s)
    R.answer(f"In the passenger-feedback pilot, {m[2]} of the {m[1]} minibuses also had telematics devices, a proportion of "
             f"{fmt(b / a * 100)}% ({m[2]}/{m[1]}), so {fmt(a - b, 0)} minibuses had feedback collection without those devices.")
    if len(why) == 2:
        R.answer("Passenger comments are worth collecting because, as the report notes, "
                 + why[0][0].lower() + why[0][1:].rstrip(".") + ", whereas " + why[1][0].lower() + why[1][1:])
    return True


def _information(d, q, R):
    out = []
    for pat in (r"passengers do not respond to the\s+safety information they receive privately",
                r"erected large\s+signs", r"received the\s+safety pamphlet were now more likely"):
        s, n = d.sentence(pat)
        if s:
            out.append((s, n))
    # two-column bleed puts a stray clause before this sentence, so anchor on its own opening words
    m2, ns = K.search(d.path, d.pm, r"These results suggest that providing\s+information to passengers[^.]*method of\s+"
                                    r"dissemination is important\.(?:\s+Consumers need to\s+trust[^.]*\.)?")
    if m2:
        out.append((re.sub(r"\s+", " ", m2[0]), ns[0]))
    m, t = d.find(r"safety improvements among the (lowest\s+performing companies) \(including a (\d+) percent\s+drop in "
                  r"([a-z ]+?),", lambda m: f"{m[2]} percent drop in {m[3]} among {m[1]}")
    if not out and not m:
        return False
    for s, n in out:
        R.fact(f"{s} [{R.ev(d.sid, d.loc([n]), s[:80])}]")
    if m:
        R.fact(f"What fell by {m[2]}%: {m[3]}, among the {re.sub(r'\s+', ' ', m[1])} (after the public signs) [{t}].")
    R.fact("So it matters: the private pamphlet alone changed nothing; behaviour changed only after the station publicly "
           "announced the GPS tracking.")
    if len(out) == 4 and m:
        R.answer("Yes, it matters: in the study, passengers who received only a private safety pamphlet did not respond to it, "
                 "but after the team put up large signs across the transit station announcing that the companies were "
                 "tracked with GPS devices, passengers who had the pamphlet became more likely to choose the safe bus.")
        R.answer(f"The lowest-performing companies also improved their safety, and what fell by {m[2]}% was their "
                 f"{re.sub(r'\s+', ' ', m[3])}.")
        R.answer("The report concludes that the method of dissemination is important"
                 + (", because consumers need to trust the information and believe companies take safety ratings "
                    "seriously." if re.search(r"need to trust", out[-1][0]) else "."))
    return True


def _matatu_stop(d, q, R):
    e, es = _early_findings(d)
    m, t = d.find(r"(\d+)% of deaths are within (\d+)\s+meters of a matatu \(minibus\)\s+stop",
                  lambda m: f"{m[1]}% of deaths within {m[2]} m of a matatu stop{es}")
    if not m:
        return False
    scope = f" ({e[1]}, {e[2]}-{e[3]} early findings)" if e else ""
    R.fact(f"The report says \"{m[1]}% of deaths are within {m[2]} meters of a matatu (minibus) stop\"{scope} [{t}]. "
           f"Slide wording: \"{m[1]}% of road-crash deaths{scope} occurred within {m[2]} m of a matatu stop\". "
           f"It is a share of deaths, not of stops; the distance is {m[2]} metres.")
    R.fact("Not causal: it is a descriptive location share of deaths; the report does not compare against exposure "
           "(pedestrian activity near stops) or claim that stops cause crashes.")
    where = f" in {e[1]} (early findings for {e[2]}-{e[3]})" if e else ""
    R.answer(f"It should say that {m[1]}% of road-crash deaths{where} occurred within {m[2]} metres of a matatu (minibus) "
             f"stop: the {m[1]}% is a share of deaths, not of stops, and the report never says stops caused any crash.")
    R.answer(f"The distance in the report is {m[2]} metres.")
    R.answer("It tells us nothing causal: it is a descriptive location pattern, and the report gives no comparison with how "
             "many people or vehicles are near stops, so it cannot show that stops cause fatal crashes.")
    return True


def _firms(d, q, R):
    m, t = d.find(r"monitoring device for\s+(\d+) firms.{0,200}?information to\s+half \((\d+)\) the firms",
                  lambda m: f"{m[2]} of {m[1]} firms received app information")
    if not m:
        return False
    a, b = _num(m[1]), _num(m[2])
    R.fact(f"Monitoring RCT: {m[1]} firms (vehicle owners); the app gave information to \"half ({m[2]})\" [{t}]. "
           f"{m[2]}/{m[1]} = {fmt(b / a * 100)}% ({b / a * 100:.4f}%); firms outside that information-recipient group = "
           f"{m[1]} - {m[2]} = {fmt(a - b, 0)}. Exact half would be {fmt(a / 2, 1)}.")
    R.answer(f"{m[2]} of the {m[1]} firms is {fmt(b / a * 100)}%, slightly "
             f"{'under' if b < a / 2 else 'over' if b > a / 2 else 'exactly'} half (an exact half would be "
             f"{fmt(a / 2, 1)} firms), and {m[1]} - {m[2]} = {fmt(a - b, 0)} firms were outside that information-recipient group.")
    return True


def _keyword(d, q, R, k=6):
    words = {w for w in re.findall(r"[a-z0-9][a-z0-9%.-]+", norm(q.question)) if w not in STOP and len(w) > 2}
    scored = []
    for n, s in K.sentences(d.path, d.pm):
        sw = set(re.findall(r"[a-z0-9][a-z0-9%.-]+", s.lower()))
        hit = len(words & sw)
        if hit:
            scored.append((hit, -n, s, n))
    for hit, _, s, n in sorted(scored, reverse=True)[:k]:
        R.fact(f"{s} [{R.ev(d.sid, d.loc([n]), s[:80])}]")


ROUTES = (
    (r"repair", _repair),
    (r"high-risk.*locations|locations.*(deaths|injur)", _hotspots),
    (r"pedestrian", _pedestrians),
    (r"police reports|combined|45,000", _combined),
    (r"tweet|crowdsourc", _crowd),
    (r"curfew", _curfew),
    (r"45\.7|percentage points|eight high-risk counties", _counties_share),
    (r"minibus|telematics|passenger.feedback", _feedback),
    (r"leaflet|pamphlet|announce|bus-safety information", _information),
    (r"matatu stop", _matatu_stop),
    (r"firms", _firms),
)


def retrieve(q: Question, S: Sources, R: Retrieval) -> None:
    d = Doc(S, R)
    t = norm(q.question)
    fig = re.search(r"figure (\d+)", t)
    done = bool(fig) and _figure(d, q, R, fig[1])
    for pat, fn in ROUTES:
        if not done and re.search(pat, t):
            done = fn(d, q, R)
    if not done:
        _keyword(d, q, R)
    if S.has(GUIDE):
        R.note(f"Citations [{R.ev(S.sid(GUIDE), 'paragraph 2', 'excerpt pages; PageMap maps original pages; printed labels differ')}]: "
               "excerpt physical page numbers are valid; PageMap.json maps them to original physical pages (cover "
               "omitted); printed page labels are a third numbering. The guide says the report is historical.")
