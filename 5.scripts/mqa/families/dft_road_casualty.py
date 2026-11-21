"""UK DfT road casualty statistics (STATS19 2025 snapshot): collision / vehicle / casualty CSVs, historical
revisions log, open-dataset data guide (code list), severity-adjustment and historical-data guidance,
Publisher.html, organiser Analysis.md / SourceGuide.md.

Routes by question wording: record lookup or revision detail for a collision ID, revisions summary,
historical-comparability cautions, dataset scope, bus/coach linkage, e-scooter flags / casualty_type,
severity adjustment, child ages and time windows, calendar / clock checks; overview fallback.
Area = police_force in the collision table (Analysis.md), named in the question or else the case context.
"""
import re

from ..core import Question, Retrieval, Sources, has, norm
from . import _dft_road_casualty_data as D
from ._dft_road_casualty_docs import history, overview, revision, revisions_summary, scope
from ._dft_road_casualty_tables import bus, escooter, severity
from ._dft_road_casualty_time import calendar, child, record

ID_RE = re.compile(r"\b((?:19|20)\d{2}[0-9A-Z]{9})\b")


def match(q: Question) -> bool:
    return any(D.is_family_file(n) for n in Sources(q.source_ids).names())


class Ctx:
    def __init__(self, q, S, R):
        self.q, self.S, self.R, self.t = q, S, R, norm(q.question)
        self.sids = {n: D.find_sid(n, S) for n in (D.COLLISION, D.VEHICLE, D.CASUALTY, D.REVISIONS,
                                                   D.SEVERITY_TXT, D.HISTORY_TXT)}
        self.guide_sid = D.find_sid(D.GUIDE_RE, S)
        self.gp = D.path(self.guide_sid) if self.guide_sid else None
        self.analysis_sid = D.organiser_sid("Analysis.md", S)
        self.srcguide_sid = D.organiser_sid("SourceGuide.md", S)
        self.pub_sid = D.organiser_sid("Publisher.html", S)
        self.forces = self._forces()

    def _forces(self):
        if not (self.gp and self.has_sid(D.COLLISION)):
            return []
        present = set(self.df(D.COLLISION).police_force.unique())
        named = D.forces_in(self.q.question, self.gp, present)
        if named or has(self.q.question, r"\bgb\b|great britain|all (gb )?casualties|across the|whole file|national"):
            return named
        return D.forces_in(self.q.context, self.gp, present)

    def has_sid(self, name) -> bool:
        return bool(self.sids.get(name))

    def path(self, name):
        return D.path(self.sids[name])

    def df(self, name):
        return D.table(self.path(name))

    def ev(self, name_or_sid, loc, claim):
        return self.R.ev(self.sids.get(name_or_sid) or name_or_sid, loc, claim)

    def gev(self, field, code, tab, claim):
        rows = D.decode(self.gp, field, code, tab)
        if not rows:
            return ""
        rr = [r[0] for r in rows]
        span = f"row {rr[0]}" if len(rr) == 1 else f"rows {rr[0]}-{rr[-1]}"
        return self.R.ev(self.guide_sid, f"sheet {rows[0][6]}, {span} ({tab} {field})", claim)

    def amd(self, pattern):
        """(evidence tag, paragraph text) of the Analysis.md paragraph matching pattern."""
        if not self.analysis_sid:
            return None
        p = D.md_para(D.path(self.analysis_sid), pattern)
        return (self.R.ev(self.analysis_sid, f"paragraph {p[0]}", "analysis convention"), p[1]) if p else None

    def srcguide(self, pattern):
        if not self.srcguide_sid:
            return None
        p = D.md_para(D.path(self.srcguide_sid), pattern)
        return (self.R.ev(self.srcguide_sid, f"paragraph {p[0]}", "source population and limits"), p[1]) if p else None

    def tev(self, name, pattern, claim):
        sid = self.sids.get(name)
        if not sid:
            return None
        p = D.para(D.path(sid), pattern)
        return (self.R.ev(sid, f"paragraph {p[0]}", claim), p[1]) if p else None


def retrieve(q: Question, S: Sources, R: Retrieval) -> None:
    c = Ctx(q, S, R)
    text, done = q.question, False
    ids = list(dict.fromkeys(ID_RE.findall(text)))
    rev = c.df(D.REVISIONS) if c.has_sid(D.REVISIONS) else None
    for cid in ids:
        if rev is not None and (rev.accident_index == cid).any():
            revision(c, cid)
            done = True
        elif c.has_sid(D.COLLISION) and (c.df(D.COLLISION).collision_index == cid).any():
            record(c, cid)
            done = True
    if rev is not None and not ids and has(text, r"revision|change rows|distinct collision id"):
        revisions_summary(c)
        done = True
    if c.has_sid(D.HISTORY_TXT) and has(text, r"vehicle_type|grid|coordinat|specification|old and new"):
        history(c)
        done = True
    has_tables = all(c.has_sid(n) for n in (D.COLLISION,))
    if has_tables and has(text, r"northern ireland|damage-only|damage only|all road incidents|across the uk"):
        scope(c)
        done = True
    tabs3 = has_tables and c.has_sid(D.VEHICLE) and c.has_sid(D.CASUALTY)
    if tabs3 and not ids and has(text, r"\bbus|coach"):
        bus(c)
        done = True
    if tabs3 and has(text, r"e-?scooter|casualty_type"):
        escooter(c)
        done = True
    if has_tables and c.has_sid(D.CASUALTY) and has(text, r"severity|adjust|injury-based|serious|fatalit"):
        severity(c)
        done = True
    if has_tables and c.has_sid(D.CASUALTY) and not ids and has(text, r"under[- ]?\d+|child|school"):
        child(c)
        done = True
    elif has_tables and not ids and has(text, r"sunday|saturday|monday|utc|clock|\d{1,2}/\d{1,2}/\d{4}|"
                                              r"day_of_week|calendar|weekday"):
        calendar(c)
        done = True
    if not done:
        overview(c)
