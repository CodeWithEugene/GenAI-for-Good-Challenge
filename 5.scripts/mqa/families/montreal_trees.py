"""Ville de Montréal public trees ('Arbres publics'): consolidated GDV inventory (current.csv), DHP history
(history.csv), borough-native exports (outremont.csv, north.csv), the borough coverage table (coverage.csv),
the CKAN catalogue record (catalogue.json) and the 2018 data dictionary (dictionary.pdf).

Routing is by question wording; every number is computed from the listed files at run time and every
definition is read from the dictionary or catalogue.
"""
from ..core import Question, Retrieval, Sources
from . import _montreal_trees_docs as D
from . import _montreal_trees_keys as K
from . import _montreal_trees_records as RC
from ._montreal_trees_data import Ctx, family_sids, load_csv

HANDLERS = (D.h_dhp_meaning, RC.h_inv_split, RC.h_encoding, RC.h_dhp_values, RC.h_coords, D.h_join, D.h_removal,
            K.h_keys, K.h_species, K.h_dates, D.h_coverage, D.h_scope)


def match(q: Question) -> bool:
    return bool(set(q.source_ids) & set(family_sids().values()))


def retrieve(q: Question, S: Sources, R: Retrieval) -> None:
    c = Ctx(q, S, R)
    if c.has(r"latitude|longitude|coord_?x|nearest|bus stop"):
        c.flags.add("coords")
    if c.has(r"species|essence"):
        c.flags.add("species")
    fired, answering = False, 0
    for h in HANDLERS:
        if h is K.h_keys and c.flags & {"coords", "species"}:
            continue
        if h is K.h_species and "join" in c.flags:
            continue
        before = len(R.answers)
        fired = h(c) or fired
        answering += len(R.answers) > before
    if answering > 1:
        R.answers.clear()  # two branches composed answers: an unplanned mix, leave it to the model
    if not fired:
        overview(c)


def overview(c: Ctx) -> None:
    """Fallback for unrecognised questions: size, key and DHP profile of each listed file plus scope notes."""
    for name in c.data_files():
        df = load_csv(c.sid(name))
        t = c.ev(name, "header and all data rows", f"{len(df):,} data rows, {len(df.columns)} columns")
        c.R.fact(f"{name}: {len(df):,} data rows; columns {', '.join(df.columns)} [{t}].")
        p = RC.dhp_profile(df) if RC.dhp_col(df) else None
        if p:
            c.R.fact(f"{name} {p['col']}: blank {p['blank']:,}, zero {p['zero']:,}, negative {p['neg']:,}, positive {p['pos']:,}.")
    if c.listed("coverage.csv"):
        cov = D.coverage(c.sid("coverage.csv"))
        for _, row in cov.iterrows():
            if row[cov.columns[0]].strip() and row["Arrondissement"].lower() in c.text:
                c.R.fact(D._cov_row(c, row))
    for f in ("Invent", "DHP", "Coord_X"):
        d = RC.define(c, f, f if f != "Invent" else "INV_TYPE")
        if d:
            c.R.note(d + ".")
