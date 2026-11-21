"""Stadt Zürich tree register (Baumkataster) and tree inventory (Bauminventar) with CAD/3D views.

register.geojson / inventory.geojson are complete point snapshots (EPSG:4326); crown-drawing, position-symbol and
tree-parts (3D) views are bounded subsets; tree-parts-count.xml is the 3D service hits count; two CKAN catalogue
JSONs carry the German metadata. Handlers are routed by question wording; several may fire for one question.
"""
from __future__ import annotations

import re

from ..core import Question, Retrieval, Sources, has, norm
from . import _zurich_trees_attr as A
from . import _zurich_trees_geo as G
from ._zurich_trees_data import (FAMILY_FILES, INV, INV_META, PARTS, REG, REG_META, layer, meta, namespace, quote_guide,
                                 quote_meta, src, tree_ids, values_in_text, xml_attrs)


def match(q: Question) -> bool:
    S = Sources(q.source_ids)
    return any(S.has(f) for f in FAMILY_FILES)


def _street(q: Question, S: Sources):
    """(strasse value, how-chosen note) named in the question, or None."""
    reg = layer(S, REG)
    exact = values_in_text(reg["strasse"], q.question)
    if exact:
        return exact[0], ""
    # fallback: a capitalised place word ("each Irchel tree") that is not general vocabulary of the family
    vocab = " ".join([str(meta(S, REG_META)), str(meta(S, INV_META)), " ".join(reg["quartier"].dropna().unique()),
                      " ".join(reg["genauigkeit"].dropna().unique())])
    words = [w for w in re.findall(r"(?<!^)(?<![.?!] )\b([A-ZÄÖÜ][a-zäöüß]{3,})\b", q.question) if w not in vocab]
    col = reg["strasse"].dropna()
    for w in words:
        hits = col[col.str.contains(rf"\b{w}\b", regex=True)].value_counts()
        if len(hits):
            others = ", ".join(f"'{k}' {v}" for k, v in hits.iloc[1:4].items())
            return hits.index[0], (f" (the most frequent strasse value containing '{w}'"
                                   + (f"; other values containing it: {others}" if others else "") + ")")
    return None


def _routes(q: Question, ctx: dict):
    t = norm(q.question)
    ids, crown = ctx["ids"], bool(re.search(r"crown (drawing|footprint)|footprint|kronendurchmesser view|drawing", t))
    three_d = bool(re.search(r"\b3d\b|3-d|stamm|krone", t))
    R = []
    R += [A.h_uuid] if "uuid" in t else []
    R += [A.h_quartier] if re.search(r"ausserhalb|stadtgebiet|quartier|boundary overlay", t) else []
    R += [A.h_kat_status] if re.search(r"kategorie", t) and re.search(r"status", t) else []
    if re.search(r"planting year|pflanzjahr", t) and ctx["street"] is None and not re.search(r"circle|within", t):
        R += [A.h_missing_year] if re.search(r"\bno\b|missing|unknown|empty|without|null", t) else []
    R += [A.h_totals] if re.search(r"totals|two point files|bigger|newer|recent planting|planted since", t) else []
    R += [A.h_scope] if re.search(r"every tree|private|woodland|forest|cover(s|ed)? (all|every)", t) else []
    R += [A.h_dates] if re.search(r"download|today|input years?|observations? from", t) else []
    R += [A.h_namespaces] if re.search(r"namespace|tlm3d_", t) else []
    R += [A.h_cohort] if ctx["street"] is not None else []
    R += [A.h_keys] if "bk_" in t and re.search(r"baumnummer|register", t) else []
    R += [A.h_gdo] if "geometrie_gdo" in t else []
    R += [A.h_accuracy] if re.search(r"genauigkeit|qualit|surveyed|accurac", t) else []
    R += [A.h_crown_diam] if re.search(r"crown diameter|kronendurchmesser|eight.metre|\b8 ?m crown", t) else []
    if three_d:
        R += [G.h_3d_parts] if re.search(r"how many|features|service|twice|\bonly\b", t) else []
        R += [G.h_3d_width] if re.search(r"width|breite", t) else []
        R += [G.h_zspan] if ids and re.search(r"vertical|extent|height span|\bz\b", t) else []
    R += [G.h_xy] if re.search(r"\bx and y\b|millions|\bmix", t) else []
    if ids and not crown and not three_d:
        R += [G.h_radius] if re.search(r"within|circle|radius", t) and re.search(r"\d+(\.\d+)? ?m\b", t) else []
        R += [G.h_nearest] if re.search(r"nearest|closest", t) else []
    R += [G.h_objectid] if "objectid" in t else []
    if crown or "crown" in t and not three_d:
        R += [G.h_crown_valid] if re.search(r"validat|invalid|fails", t) else []
        R += [G.h_crown_area] if len(ids) >= 1 and re.search(r"area|largest|larger|square|compare|footprint", t) else []
        R += [G.h_crown_total] if re.search(r"canopy cover|summed|total canopy|bbox", t) else []
    R += [G.h_position] if re.search(r"position (drawing|symbol)|circles|trunk radius", t) else []
    return list(dict.fromkeys(R))


def retrieve(q: Question, S: Sources, R: Retrieval) -> None:
    ctx = {"ids": tree_ids(q.question), "street": _street(q, S)}
    routes = _routes(q, ctx)
    for h in routes:
        h(q, S, R, ctx)
    if not routes:
        overview(q, S, R)


def overview(q: Question, S: Sources, R: Retrieval) -> None:
    """Compact family overview for questions no handler recognises."""
    reg, inv, parts = layer(S, REG), layer(S, INV), layer(S, PARTS)
    ns = namespace(inv["baumnummer"]).value_counts()
    tr = R.ev(src(S, REG)[0], "FeatureCollection features", f"{len(reg):,} register records")
    ti = R.ev(src(S, INV)[0], "properties.baumnummer prefixes", ", ".join(f"{k}_ {v}" for k, v in ns.items()))
    upd = ", ".join(meta(S, REG_META).get("updateInterval", []))
    R.fact(f"register.geojson (Baumkataster, update interval {upd}): {len(reg):,} point records; kategorie "
           + ", ".join(f"{k} {v:,}" for k, v in reg["kategorie"].value_counts().items()) + f"; pflanzjahr null {reg['pflanzjahr'].isna().sum():,} [{tr}].")
    ds = inv["datenstand"].dropna().astype(str)
    R.fact(f"inventory.geojson (Bauminventar, derived; datenstand {ds.min()[:4]} to {ds.max()[:4]}): {len(inv):,} point records; namespaces "
           + ", ".join(f"{k}_ {v:,}" for k, v in ns.items()) + f"; pflanzjahr null {inv['pflanzjahr'].isna().sum():,} [{ti}].")
    xa = xml_attrs(S)
    R.fact(f"Bounded views: tree-parts-view.geojson {len(parts)} features (baumteil "
           + ", ".join(f"{k} {v}" for k, v in parts["baumteil"].value_counts().items())
           + f"); full 3D service numberOfFeatures {xa.get('numberOfFeatures', '?')} (tree-parts-count.xml).")
    quote_meta(S, R, REG_META, "Register scope", r"alle städtischen Bäume", fields=("notes",))
    quote_meta(S, R, INV_META, "Inventory basis", r"basierend auf dem Baumkataster", fields=("notes",))
    quote_guide(S, R, "Bounded views must not be extrapolated", r"Do not extrapolate")
    quote_guide(S, R, "Planar measures: EPSG:2056, Euclidean, boundary included", r"x/y order")
    if has(q.question, r"null|missing|fill"):
        quote_guide(S, R, "Native nulls", r"native nulls")
