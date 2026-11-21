"""Dublin tree inventories: DCC.json (Dublin City Council) and DLR.json (Dún Laoghaire-Rathdown, 2019),
their portal metadata, the organiser Analysis.md conventions, InspectionCosts.csv and SourceGuide.md.

Routing is by question wording; every value is computed from the files at run time, and screening
labels/bands come from Analysis.md (see _dublin_trees_data.rules).
"""
from collections import Counter

from ..core import Question, Retrieval, Sources, has, manifest
from . import _dublin_trees_dcc as dcc
from . import _dublin_trees_dlr as dlr
from ._dublin_trees_data import ANALYSIS, DCC, DLR, OWN_FILES, URL_KEYS, Ctx


def match(q: Question) -> bool:
    m = manifest()
    for sid in q.source_ids:
        r = m[sid]
        if r["Original_File"] in OWN_FILES and any(k in r["Source_URL"] for k in URL_KEYS):
            return True
    return False


def overview(c: Ctx) -> None:
    """Fallback for unrecognised questions: compact profile of each listed export plus guide notes."""
    if c.dcc:
        cond = Counter(x["Condition"] for x in c.dcc)
        t = c.ev(DCC, "record keys and Condition value counts", f"{len(c.dcc)} records")
        c.R.fact(f"DCC.json: {len(c.dcc)} records; fields {', '.join(c.dcc[0].keys())} [{t}]. Condition counts: "
                 + "; ".join(f"{k or 'null'} {v}" for k, v in cond.most_common(6)) + ".")
    if c.dlr:
        t = c.ev(DLR, "record keys", f"{len(c.dlr)} records")
        c.R.fact(f"DLR.json: {len(c.dlr)} records; fields {', '.join(c.dlr[0].keys())} [{t}]. Act_height is the "
                 "recorded numeric height; Height, Spread, Trunk and Age are integer codes.")
    c.guide_note(ANALYSIS, r"not an asserted current census")
    c.guide_note(ANALYSIS, r"null-only check differs")


def retrieve(q: Question, S: Sources, R: Retrieval) -> None:
    c = Ctx(q, S, R)
    hit = False
    for h in (dcc.HANDLERS if c.dcc else []) + (dlr.HANDLERS if c.dlr else []):
        hit = h(c) or hit
    if not hit and c.dcc:
        hit = any([h(c) for h in dcc.FALLBACK])
    if not hit:
        overview(c)
    elif has(c.text, r"census|inventory total|confirm|establish|prove") and \
            not any("current census" in n for n in R.notes):
        c.guide_note(ANALYSIS, r"not an asserted current census")
