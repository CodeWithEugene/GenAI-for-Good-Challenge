"""transit_reports family: three PLOS ONE papers, each supplied as PDF and HTML, plus SourceGuide.md.

  kenya  Macharia et al. (2021), modelled travel time to urban centres in Kenya (Tables 1-3, county rows)
  accra  Amegah et al. (2023), household survey of urban green-space use in Accra (Tables 2-8, NDVI)
  burgos Elorduy et al. (2025), accessibility checklist of 431 bus stops in Burgos (Table 3 requirements)

Retrieval reads prose from the HTML (clean sentences with section titles), maps each quoted sentence to its
physical PDF page, parses table rows from the PDF text layer and computes the arithmetic the question asks.
"""
import re

from ..core import Question, Retrieval, Sources, norm
from . import _transit_accra, _transit_burgos, _transit_kenya
from ._transit_docs import PAPERS, Doc

HANDLERS = {"kenya": _transit_kenya.handle, "accra": _transit_accra.handle, "burgos": _transit_burgos.handle}
AUTHORS = {"kenya": r"macharia", "accra": r"amegah", "burgos": r"elorduy"}
GUIDE = "SourceGuide.md"


def match(q: Question) -> bool:
    S = Sources(q.source_ids)
    return any(S.has(pdf) or S.has(html) for pdf, html, _ in PAPERS.values())


def paper_for(q: Question, S: Sources) -> str | None:
    avail = [k for k, (pdf, html, _) in PAPERS.items() if S.has(pdf) or S.has(html)]
    ctx, text = norm(q.context), norm(q.question + " " + q.context)
    for k in avail:
        if re.search(AUTHORS[k], ctx):
            return k
    scores = {k: len(re.findall(PAPERS[k][2], text)) for k in avail}
    best = max(scores, key=scores.get) if scores else None
    return best if best and (scores[best] or len(avail) == 1) else None


def retrieve(q: Question, S: Sources, R: Retrieval) -> None:
    key = paper_for(q, S)
    if key is None:
        _overview(S, R)
        return
    d = Doc(key, S)
    handled = HANDLERS[key](q, d, R)
    if len(R.answers) > 5:  # several composers fired: too risky to submit, leave it to the model
        R.answers.clear()
    if not handled:
        for hit in d.search(q.question, k=4):
            R.fact(f"\"{hit[0]}\" (p. {hit[3]}, {hit[1]}) [{d.cite(R, hit, hit[0][:80])}]")
    if S.has(GUIDE) and (not handled or re.search(r"gap|inconsisten|unresolved|bundled|licen", norm(q.question))):
        g = S.text(GUIDE)
        m = re.search(r"[^.]*gap or inconsistency[^.]*\.", g)
        if m:
            R.note(f"{GUIDE}: \"{m.group().strip()}\" [{R.ev(S.sid(GUIDE), 'paragraph 3', 'report gaps and inconsistencies')}]")


def _overview(S: Sources, R: Retrieval) -> None:
    """Unknown question: name each supplied paper with its title and the guide's scope note."""
    for k, (pdf, html, _) in PAPERS.items():
        if S.has(html):
            d = Doc(k, S)
            title = d.sents[0][0] if d.sents else k
            R.fact(f"{k}: {html} / {pdf} - first abstract sentence: \"{title}\"")
    if S.has(GUIDE):
        R.note(f"{GUIDE}: {S.text(GUIDE)[:900]}")
