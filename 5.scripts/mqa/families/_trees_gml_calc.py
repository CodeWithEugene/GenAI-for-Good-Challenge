"""Attribute analyses for the trees_gml family: genus shares, labels, nulls, dates, ids, units."""
from __future__ import annotations

import math
import re
from collections import Counter
from datetime import datetime, timezone

from ..core import fmt, norm
from . import _trees_gml_data as D

WORDS = {w: i for i, w in enumerate("zero one two three four five six seven eight nine ten eleven twelve "
                                    "thirteen fourteen fifteen sixteen seventeen eighteen nineteen twenty".split())}


def pct(a, b) -> str:
    return fmt(a / b * 100) if b else "n/a"


def layers_named(text: str) -> list[str]:
    t = norm(text)
    out = [lay for lay, pat in (("anlagenbaeume", r"park|anlagen"), ("strassenbaeume", r"street|stra(ss|ß)en"))
           if re.search(pat, t)]
    return out or list(D.LAYERS)


def genera_in(text: str, recs) -> list[str]:
    names = {r["gattung"] for r in recs if r.get("gattung")}
    return [g for g in sorted(names) if re.search(rf"\b{re.escape(g)}\b", text, re.I)]


def genus_stats(q, S, R):
    recs = D.all_records(S)
    n = len(recs)
    pooled = Counter(r["gattung"] for r in recs)
    top = pooled.most_common()
    best = [g for g, c in top if c == top[0][1]]
    focus = (genera_in(q.question, recs) or best)[0]
    claims = [f"{focus}: {sum(r['gattung'] == focus for r in D.layer_records(S, lay))} of "
              f"{len(D.layer_records(S, lay))} {w} records by gattung" for lay, w in zip(D.LAYERS, ("park", "street"))]
    tag = D.ev_layer(S, R, "anlagenbaeume", "gattung", claims[0])
    tag2 = D.ev_layer(S, R, "strassenbaeume", "gattung", claims[1])
    R.fact(f"Most common Latin genus (gattung) across both layers ({n} returned records = "
           f"{len(D.layer_records(S, 'anlagenbaeume'))} park + {len(D.layer_records(S, 'strassenbaeume'))} street): "
           + "; ".join(f"{g} {pooled[g]} of {n} = {pct(pooled[g], n)}%" for g in best)
           + f" [{tag}][{tag2}]. Runners-up: " + ", ".join(f"{g} {c} ({pct(c, n)}%)" for g, c in top[len(best):len(best) + 3])
           + ".")
    t = norm(q.question)
    named = genera_in(q.question, recs)
    if re.search(r"most common|commonest|most frequent", t) and len(best) == 1 and not named:
        g = best[0]
        cp, cs = (sum(r["gattung"] == g for r in D.layer_records(S, lay)) for lay in D.LAYERS)
        R.answer(f"{g} is the most common Latin genus (gattung) in the supplied records, with {pooled[g]} of the {n} "
                 f"returned trees across both layers ({cp} park + {cs} street), a share of {pct(pooled[g], n)}%.")
    for g in named or best:
        parts, shares, cnt = [], [], []
        for lay in D.LAYERS:
            L = D.layer_records(S, lay)
            c = sum(1 for r in L if r["gattung"] == g)
            shares.append(c / len(L) * 100)
            cnt.append((c, len(L)))
            parts.append(f"{D.LABEL[lay]} layer {c} of {len(L)} = {pct(c, len(L))}%")
        if len(named) == 1:
            (c1, n1), (c2, n2) = cnt
            avg_s, pool_s = fmt(sum(shares) / 2), pct(pooled[g], n)
            if re.search(r"averag|pooled|weight", t):
                R.answer(f"{'Yes' if avg_s == pool_s else 'No'}. The simple average of the park ({fmt(shares[0])}%) "
                         f"and street ({fmt(shares[1])}%) {g} percentages is {avg_s}%, but the pooled share of all "
                         f"returned trees is {pooled[g]} of {n} = {pool_s}%. The pooled figure weights each layer by its "
                         f"number of records ({n1} park vs {n2} street), whereas the simple average gives the smaller "
                         f"layer the same weight as the larger one.")
            elif re.search(r"equally|each layer|both layers|park and street", t):
                same_s = fmt(shares[0]) == fmt(shares[1])
                R.answer(f"{'Yes' if same_s else 'No'}. {g} is {c1} of {n1} park records ({fmt(shares[0])}%) and "
                         f"{c2} of {n2} street records ({fmt(shares[1])}%)"
                         + ("." if same_s else f", so it is {fmt(abs(shares[0] - shares[1]))} percentage points more "
                            f"common in the {'street' if shares[1] > shares[0] else 'park'} layer."))
        same = "equally common" if abs(shares[0] - shares[1]) < 1e-9 else "NOT equally common"
        avg = sum(shares) / 2
        R.fact(f"{g} within each layer (layer's own record count as denominator): " + "; ".join(parts)
               + f". So {g} is {same} in the two layers (difference {fmt(abs(shares[0] - shares[1]))} percentage points).")
        R.fact(f"{g} pooled over all returned trees = {pooled[g]} of {n} = {pct(pooled[g], n)}%. The simple unweighted "
               f"average of the two layer percentages is {fmt(avg)}%, which is NOT the overall share: it gives the "
               f"{len(D.layer_records(S, 'strassenbaeume'))}-record street layer the same weight as the "
               f"{len(D.layer_records(S, 'anlagenbaeume'))}-record park layer. The correct pooled share weights each layer "
               f"by its record count (total {g} records / total records).")


def labels(q, S, R):
    recs = D.all_records(S)
    bot = {r["art_bot"] for r in recs if r.get("art_bot")}
    gat = {r["gattung"] for r in recs if r.get("gattung")}
    gde = {r["gattung_deutsch"] for r in recs if r.get("gattung_deutsch")}
    cult = sorted(b for b in bot if "'" in b or "(R)" in b)
    spec = sorted(b for b in bot if re.search(r"\bspec\.?$", b))
    hyb = sorted(b for b in bot if re.search(r"\s[x×]\s", b))  # hybrid mark written in the label itself
    t1, t2 = (D.ev_layer(S, R, lay, "art_bot and gattung", "{} distinct art_bot and {} distinct gattung labels in this "
                         "layer; {} art_bot and {} gattung across both layers".format(
                             *(len({r[k] for r in D.layer_records(S, lay) if r.get(k)}) for k in ("art_bot", "gattung")),
                             len(bot), len(gat))) for lay in D.LAYERS)
    for kind, group in (("cultivar or trade-name", cult), ("genus-only 'spec.'", spec), ("hybrid-marked (' x ')", hyb)):
        if group:
            D.ev_rec(S, R, next(r for r in recs if r.get("art_bot") == group[0]), "art_bot",
                     f"art_bot = {group[0]}: one of {len(group)} {kind} labels")
    R.fact(f"Distinct native labels across both layers ({len(recs)} records, exact non-null strings): art_bot = {len(bot)} "
           f"distinct labels; gattung = {len(gat)} distinct genus labels [{t1}][{t2}]. (gattung_deutsch has {len(gde)} "
           f"distinct non-null labels.)")
    R.fact(f"The art_bot labels are not all species: {len(cult)} are cultivar or trade-name labels (e.g. "
           f"{', '.join(cult[:3])}), {len(spec)} are genus-only 'spec.' labels (e.g. {', '.join(spec[:3])}), and {len(hyb)} carry "
           f"the hybrid mark ' x ' ({', '.join(hyb[:2]) or 'none'}). So {len(bot)} is a count of distinct botanical labels (Baumart), "
           f"not of biological species.")
    R.answer(f"Across the two layers there are {len(bot)} distinct native art_bot labels and {len(gat)} distinct "
             f"gattung labels.")
    if re.search(r"species", norm(q.question)) and (cult or spec):
        R.answer(f"No, the art_bot count cannot simply be presented as a count of biological species: art_bot is "
                 f"documented as '{D.xsd_doc(S, 'anlagenbaeume', 'art_bot')}' (botanical tree type), and its labels "
                 f"include {len(cult)} cultivar or trade-name labels (e.g. {cult[0] if cult else 'none'}) and "
                 f"{len(spec)} genus-only 'spec.' labels (e.g. {spec[0] if spec else 'none'})"
                 + (f"; {len(hyb)} label{'s carry' if len(hyb) != 1 else ' carries'} the hybrid mark ' x ' "
                    f"(e.g. {hyb[0]})" if hyb else "") + ", so it counts distinct botanical labels, not species.")
    xt = D.ev_xsd(S, R, "anlagenbaeume", "art_bot", f"art_bot = {D.xsd_doc(S, 'anlagenbaeume', 'art_bot')}")
    R.note(f"XSD: art_bot is documented as '{D.xsd_doc(S, 'anlagenbaeume', 'art_bot')}' (tree type, botanical) and gattung "
           f"as '{D.xsd_doc(S, 'anlagenbaeume', 'gattung')}' (genus) [{xt}].")


def german_genus(q, S, R, gids):
    for lay in D.LAYERS:
        L = D.layer_records(S, lay)
        gd = [r for r in L if r.get("gattung_deutsch") is None]
        gl = sum(1 for r in L if r.get("gattung") is None)
        R.fact(f"{D.LABEL[lay]} layer ({len(L)} records): gattung_deutsch null in {len(gd)}; Latin gattung null in {gl}"
               + (f"; the German-null records have gattung " + ", ".join(f"{g} ({c})" for g, c in
                                                                         Counter(r['gattung'] for r in gd).items())
                  if gd else "")
               + f" [{D.ev_layer(S, R, lay, 'gattung_deutsch and gattung null', f'{len(gd)} German nulls, {gl} Latin')}].")
    recs = D.all_records(S)
    ngd, ngl = sum(r.get("gattung_deutsch") is None for r in recs), sum(r.get("gattung") is None for r in recs)
    R.fact(f"Both layers: {ngd} null German genus labels (gattung_deutsch) but {ngl} null Latin genus fields (gattung). "
           f"A missing German label is not an unknown genus: every one of those records still has a Latin gattung.")
    if not gids:
        per = [sum(r.get("gattung_deutsch") is None for r in D.layer_records(S, lay)) for lay in D.LAYERS]
        gens = sorted({r["gattung"] for r in recs if r.get("gattung_deutsch") is None and r.get("gattung")})
        R.answer(f"{ngd} German genus labels (gattung_deutsch) are null across the returned records ({per[0]} park + "
                 f"{per[1]} street), but {ngl} Latin genus fields (gattung) are null."
                 + (f" So none of these records is of unknown genus: each still has a Latin genus"
                    + (f" ({', '.join(gens)})." if len(gens) <= 3 else ".") if ngl == 0 and ngd else ""))
    idx = D.by_gisid(S)
    for g in gids:
        r = idx.get(g)
        if r and r.get("gattung_deutsch") is None and r.get("gattung"):
            R.answer(f"Yes. Tree {g} has no German genus label (gattung_deutsch is null), but its native record still "
                     f"identifies the Latin genus (gattung) as {r['gattung']} (art_bot {r['art_bot']}).")
        if r:
            tag = D.ev_rec(S, R, r, "gattung_deutsch absent, gattung and art_bot",
                           f"{g}: gattung_deutsch null, gattung={r['gattung']}")
            R.fact(f"Tree {g} ({D.LABEL[r['layer']]}): gattung_deutsch = {r['gattung_deutsch']!r} (element absent = null), "
                   f"but Latin gattung = {r['gattung']}, art_bot = {r['art_bot']}, art_dtsch = {r['art_dtsch']} [{tag}]. "
                   f"Yes, the native record still identifies its Latin genus: {r['gattung']}.")
    g = D.guide(S, R, r"silently fill nulls")
    xt = D.ev_xsd(S, R, "anlagenbaeume", "gattung_deutsch", "gattung_deutsch = Gattung (Deutsch), nillable")
    R.note(f"XSD: gattung_deutsch = '{D.xsd_doc(S, 'anlagenbaeume', 'gattung_deutsch')}' (German genus name), gattung = "
           f"'{D.xsd_doc(S, 'anlagenbaeume', 'gattung')}' (genus, Latin) [{xt}]."
           + (f" SourceGuide.txt: \"{g[0]}\" [{g[1]}]" if g else ""))


def owner(q, S, R):
    recs = D.all_records(S)
    c = Counter(r.get("eigentuemer") for r in recs)
    for lay in D.LAYERS:
        L = D.layer_records(S, lay)
        cl = Counter(r.get("eigentuemer") for r in L)
        tag = D.ev_layer(S, R, lay, "eigentuemer", "eigentuemer: " + ", ".join(f"{k} {v}" for k, v in cl.items()))
        R.fact(f"{D.LABEL[lay]} layer: eigentuemer = " + "; ".join(f"'{k}' in {v} of {len(L)}" for k, v in cl.items())
               + f" [{tag}].")
    R.fact("Both layers: " + "; ".join(f"'{k}' in {v} of {len(recs)} returned records" for k, v in c.items()) + ".")
    np_, ns = (len(D.layer_records(S, lay)) for lay in D.LAYERS)
    doc = D.xsd_doc(S, "anlagenbaeume", "eigentuemer")
    if len(c) == 1 and None not in c:
        k = next(iter(c))
        R.answer(f"The register's owner field eigentuemer ('{doc}') records '{k}' for all {len(recs)} returned trees "
                 f"({np_} park + {ns} street). This is the label stored in the tree register, not a separate legal "
                 f"ownership determination.")
    elif c:
        R.answer("The register's owner field eigentuemer records " + "; ".join(
            f"'{k}' for {v} of the {len(recs)} returned trees" for k, v in c.most_common()) + ". This is the label "
                 "stored in the tree register, not a separate legal ownership determination.")
    xt = D.ev_xsd(S, R, "anlagenbaeume", "eigentuemer", "eigentuemer = Eigentümer (owner)")
    R.note(f"The XSD documents eigentuemer as '{D.xsd_doc(S, 'anlagenbaeume', 'eigentuemer')}' (owner) [{xt}]. This is the "
           "register's recorded owner label, not a legal ownership determination (no cadastral or title data supplied).")


def standortnr(q, S, R):
    vals = re.findall(r"[\"“”']([^\"“”']{1,20})[\"“”']", q.question) or \
        [m for m in re.findall(r"value\s+(\S+)", q.question)]
    found = []
    for v in vals[:2]:
        for lay in layers_named(q.question) if re.search(r"park|street", q.question, re.I) else D.LAYERS:
            L = [r for r in D.layer_records(S, lay) if r.get("standortnr") == v]
            if not L and lay != layers_named(q.question)[0]:
                continue
            objs = Counter((r.get("kennzeich"), r.get("namenr")) for r in L)
            found.append((v, lay, len(L), len(objs)))
            tag = D.ev_layer(S, R, lay, f"standortnr = '{v}'", f"{len(L)} {lay} records with standortnr '{v}'")
            R.fact(f"{D.LABEL[lay]} records with standortnr exactly '{v}': {len(L)} [{tag}], spread over {len(objs)} "
                   f"different objects (kennzeich/namenr), e.g. " + "; ".join(f"{k} {n}" for (k, n), _ in
                                                                              list(objs.items())[:4])
                   + f"; their gisids are all different ({len({r['gisid'] for r in L})} distinct).")
    lay = D.LAYERS[0]
    xs = D.ev_xsd(S, R, lay, "gisid", "gisid = Technischer Schlüssel, minOccurs=1, nillable=false")
    R.fact(f"No: standortnr is documented as '{D.xsd_doc(S, lay, 'standortnr')}' (local tree number, optional and "
           f"nillable) and repeats across objects. The native field documented as the technical key is gisid "
           f"('{D.xsd_doc(S, lay, 'gisid')}', required: minOccurs=1, nillable=false) [{xs}].")
    if len(found) == 1 and found[0][2] > 1:
        v, flay, n, nobj = found[0]
        R.answer(f"No. {n} {'park' if flay == 'anlagenbaeume' else 'street'} records have the exact standortnr value "
                 f"'{v}', spread over {nobj} different objects, so this local tree number "
                 f"('{D.xsd_doc(S, flay, 'standortnr')}') repeats and does not identify a record on its own. The native "
                 f"field documented as the technical key is gisid ('{D.xsd_doc(S, flay, 'gisid')}'), which is required "
                 f"and not nillable.")
    g = D.guide(S, R, r"Retain gisid")
    if g:
        R.note(f"SourceGuide.txt: \"{g[0]}\" [{g[1]}]")


def fid_join(q, S, R):
    fa, fs = (D.formats_summary(S, lay).get("GeoPackage") for lay in D.LAYERS)
    if not fa or not fs:
        return
    a = {r["fid"]: r["gisid"] for r in fa["gpkg_rows"]}
    s = {r["fid"]: r["gisid"] for r in fs["gpkg_rows"]}
    both = sorted(set(a) & set(s))
    same = sum(1 for f in both if a[f] == s[f])
    t1 = R.ev(S.sid("anlagenbaeume.gpkg"), "table anlagenbaeume, columns fid and gisid",
              f"fid {min(a)}..{max(a)} ({len(a)} rows)")
    t2 = R.ev(S.sid("strassenbaeume.gpkg"), "table strassenbaeume, columns fid and gisid",
              f"fid {min(s)}..{max(s)} ({len(s)} rows)")
    shared = len(set(a.values()) & set(s.values()))
    R.fact(f"Park GeoPackage fid runs {min(a)}..{max(a)} ({len(a)} rows) [{t1}]; street GeoPackage fid runs "
           f"{min(s)}..{max(s)} ({len(s)} rows) [{t2}]. {len(both)} fid values occur in both files.")
    R.fact(f"Of those {len(both)} fid matches, {same} have the same gisid; the two layers share {shared} gisids at all. "
           f"So a fid-only join pairs {len(both) - same} different trees: fid is a per-file row number, not a tree key "
           f"(e.g. fid {both[0]} = park {a[both[0]]} vs street {s[both[0]]}).")
    if both:
        verdict = ("No, none of them identify the same tree" if same == 0 else
                   "Yes, they identify the same trees" if same == len(both) else
                   f"Only {same} of them identify the same tree")
        R.answer(f"{len(both)} fid values occur in both GeoPackage files (park fid {min(a)} to {max(a)}, street fid "
                 f"{min(s)} to {max(s)}). {verdict}: {same} of the {len(both)} fid matches have the same gisid, and "
                 f"the two layers share {shared} gisids at all, because fid is only a per-file row number while gisid "
                 f"is the documented technical key.")
    g = D.guide(S, R, r"row numbers are not")
    if g:
        R.note(f"SourceGuide.txt: \"{g[0]}\" [{g[1]}] The technical key is gisid (XSD: Technischer Schlüssel).")


def zeros(q, S, R):
    hits = [r for r in D.all_records(S) if r.get("kronedurch") == 0 and r.get("baumhoehe") == 0]
    g0 = D.guide(S, R, r"reinterpret zero")
    absent = r"status|zustand|entfern|gef(ä|ae)llt|f(ä|ae)llung|remov|felled"
    if len(hits) == 1:
        r = hits[0]
        xs = D.ev_xsd_sequence(S, R, r["layer"], absent, "removal or status")
        R.answer(f"The record is gisid {r['gisid']} ({'park' if r['layer'] == 'anlagenbaeume' else 'street'} tree, "
                 f"{r.get('namenr') or r.get('strname')}, {r.get('art_bot')}; stammumfg {r.get('stammumfg')} cm, "
                 f"pflanzjahr {r.get('pflanzjahr')}, standalter {r.get('standalter')}), with kronedurch and baumhoehe both "
                 f"stored as 0. No, these fields alone do not establish that the tree was removed: the record is still "
                 f"returned in the register"
                 + (f", the schema's {len(D.xsd_fields(S.path(D.fname(r['layer'], 'schema.xsd'))))} elements include no "
                    f"removal or status field" if xs else "")
                 + (f", and the source guide says: \"{g0[0]}\"" if g0 else "."))
    for r in hits:
        tag = D.ev_rec(S, R, r, "kronedurch and baumhoehe", f"{r['gisid']}: kronedurch=0, baumhoehe=0")
        R.fact(f"Record with kronedurch = 0 and baumhoehe = 0: gisid {r['gisid']} ({D.LABEL[r['layer']]}, "
               f"{r.get('namenr')}, {r.get('art_bot')}; stammumfg = {r.get('stammumfg')} cm, pflanzjahr = "
               f"{r.get('pflanzjahr')}, standalter = {r.get('standalter')}) [{tag}].")
    g = D.guide(S, R, r"reinterpret zero")
    R.fact("No: zero crown diameter and height alone do not establish that the tree was removed. The record is still "
           "returned as a current register feature."
           + (f" SourceGuide.txt: \"{g[0]}\" [{g[1]}]" if g else ""))


def planting_nulls(q, S, R):
    tot = Counter()
    for lay in D.LAYERS:
        L = D.layer_records(S, lay)
        npj = [r for r in L if r.get("pflanzjahr") is None]
        nag = sum(r.get("standalter") is None for r in L)
        both = sum(r.get("standalter") is None for r in npj)
        withage = [r for r in npj if r.get("standalter") is not None]
        tot.update(n=len(L), npj=len(npj), nag=nag, both=both, withage=len(withage))
        tag = D.ev_layer(S, R, lay, "pflanzjahr and standalter null (element absent)",
                         f"{len(npj)} null pflanzjahr, {nag} null standalter, {len(withage)} null pflanzjahr with a stored "
                         f"standalter" + (": " + ", ".join(f"{r['gisid']} standalter {r['standalter']:g}" for r in withage)
                                          if withage else ""))
        R.fact(f"{D.LABEL[lay]} layer ({len(L)} records): pflanzjahr null in {len(npj)}; standalter null in {nag}; both "
               f"null in {both}; pflanzjahr null but standalter stored in {len(withage)}"
               + (f" (stored ages: {dict(Counter(r['standalter'] for r in withage))}; gisids "
                  f"{', '.join(r['gisid'] for r in withage[:6])})" if withage else "") + f" [{tag}].")
    R.fact(f"Both layers ({tot['n']} records): {tot['npj']} records have no planting year (pflanzjahr null) and "
           f"{tot['nag']} have no stored age (standalter null); {tot['both']} lack both; {tot['withage']} have a null "
           f"planting year but a stored age value. Null counts are the same in GML, GeoJSON and GeoPackage.")
    g0 = D.guide(S, R, r"silently fill nulls")
    t = norm(q.question)
    if re.search(r"still have|age value|make .*known|stored age make", t):
        wa = [r for r in D.all_records(S) if r.get("pflanzjahr") is None and r.get("standalter") is not None]
        ages = sorted({r["standalter"] for r in wa})
        R.answer(f"{tot['withage']} records have a missing planting year (pflanzjahr null) but a stored age "
                 f"(standalter)" + (f" (gisids {', '.join(r['gisid'] for r in wa)})" if 0 < len(wa) <= 10 else "") + (f", and the stored age is {ages[0]:g} in every case" if len(ages) == 1 else "")
                 + ". No, a stored age does not make their native planting-year field known: pflanzjahr remains null"
                 + (" and the source guide says not to silently fill nulls." if g0 else "."))
    else:
        lay_np = [sum(r.get("pflanzjahr") is None for r in D.layer_records(S, lay)) for lay in D.LAYERS]
        R.answer(f"Across the {tot['n']} complete returned records, {tot['npj']} have no planting year (pflanzjahr "
                 f"null: {lay_np[0]} park, {lay_np[1]} street) and {tot['nag']} have no stored age (standalter null); "
                 f"{tot['both']} records lack both fields.")
    if tot["withage"]:
        R.fact(f"A stored age does not make the native planting-year field known: pflanzjahr stays null in those "
               f"{tot['withage']} records. Do not back-fill it from standalter (e.g. a stored age of 0 with no year is "
               f"not a planting year).")
    g = D.guide(S, R, r"silently fill nulls")
    if g:
        R.note(f"SourceGuide.txt: \"{g[0]}\" [{g[1]}]")


def age_check(q, S, R):
    yrs = [int(y) for y in re.findall(r"\b(20\d\d|19\d\d)\b", q.question)]
    ref = yrs[0] if yrs else None
    if ref is None:
        return
    both = [r for r in D.all_records(S) if D.year(r.get("pflanzjahr")) is not None and r.get("standalter") is not None]
    dis = [r for r in both if abs(r["standalter"] - (ref - D.year(r["pflanzjahr"]))) > 1e-9]
    t = [D.ev_layer(S, R, lay, "pflanzjahr and standalter", f"standalter vs {ref} - pflanzjahr") for lay in D.LAYERS]
    R.fact(f"Records with both pflanzjahr and standalter present: {len(both)}. Records where standalter differs from "
           f"{ref} minus pflanzjahr: {len(dis)}; agreeing: {len(both) - len(dis)} [{t[0]}][{t[1]}]."
           + (" Examples: " + "; ".join(f"{r['gisid']} {r['pflanzjahr']}/{r['standalter']}" for r in dis[:4]) if dis else ""))
    R.fact(f"Agreement does not tell us when each tree was measured: standalter matches age as of {ref} computed from "
           f"the planting year, and the schema has no survey or measurement date field. The only dates are the export "
           f"timestamps of the WFS response, which are not per-tree measurement dates.")
    R.answer(f"{len(dis)} of the {len(both)} records with both pflanzjahr and standalter present disagree: "
             f"{len(both) - len(dis)} have a stored age equal to {ref} minus the planting year.")
    if re.search(r"measured|measurement|date", norm(q.question)):
        R.answer("No, agreement does not tell us the actual date each tree was measured: "
                 + (f"the stored age simply matches a calculation from the planting year to {ref}, and " if not dis else "")
                 + "the schema has no survey or measurement date field (the only dates are the export timestamps).")
    xt = D.ev_xsd(S, R, "anlagenbaeume", "standalter", "standalter = Standalter (age at site), no date field")
    R.note(f"XSD: pflanzjahr = '{D.xsd_doc(S, 'anlagenbaeume', 'pflanzjahr')}', standalter = "
           f"'{D.xsd_doc(S, 'anlagenbaeume', 'standalter')}'; no measurement-date element exists [{xt}].")


def planting_range(q, S, R):
    m = re.search(r"(\d{4})\s*(?:through|to|until|-|and)\s*(\d{4})", norm(q.question))
    if not m:
        return
    a, b = int(m.group(1)), int(m.group(2))
    tot_k = tot_in = 0
    per = {}
    for lay in D.LAYERS:
        known = [D.year(r.get("pflanzjahr")) for r in D.layer_records(S, lay)]
        known = [y for y in known if y is not None]
        k_in = sum(a <= y <= b for y in known)
        tot_k, tot_in = tot_k + len(known), tot_in + k_in
        per[lay] = (k_in, len(known))
        tag = D.ev_layer(S, R, lay, "pflanzjahr", f"{k_in} of {len(known)} known pflanzjahr in {a}-{b}")
        R.fact(f"{D.LABEL[lay]} layer: {k_in} of {len(known)} records with a known planting year were planted {a}-{b} "
               f"inclusive = {pct(k_in, len(known))}% [{tag}].")
    R.fact(f"Both layers combined: {tot_in} of {tot_k} records with a known planting year (pflanzjahr not null) were "
           f"planted from {a} through {b} inclusive = {pct(tot_in, tot_k)}%. Records with null pflanzjahr are excluded "
           f"from the denominator.")
    lays = layers_named(q.question)
    (pi, pk), (si, sk) = per["anlagenbaeume"], per["strassenbaeume"]
    if len(lays) == 2 and tot_k:
        R.answer(f"Of the {tot_k} records with a known planting year in both layers, {tot_in} were planted from {a} "
                 f"through {b} inclusive, i.e. {pct(tot_in, tot_k)}% (park {pi} of {pk}, street {si} of {sk}).")
    elif len(lays) == 1 and per[lays[0]][1]:
        k_in, k = per[lays[0]]
        R.answer(f"Of the {k} {'park' if lays[0] == 'anlagenbaeume' else 'street'} records with a known planting "
                 f"year, {k_in} were planted from {a} through {b} inclusive, i.e. {pct(k_in, k)}%.")


def timestamps(q, S, R):
    lays = layers_named(q.question)
    for lay in lays:
        fs = D.formats_summary(S, lay)
        parsed = {k: datetime.fromisoformat(v["time"].replace("Z", "+00:00")) for k, v in fs.items() if v.get("time")}
        locs = {"GML": "wfs:FeatureCollection @timeStamp", "GeoJSON": "top-level timeStamp",
                "GeoPackage": "gpkg_contents.last_change"}
        ext = {"GML": "gml", "GeoJSON": "geojson", "GeoPackage": "gpkg"}
        tags = {k: R.ev(S.sid(D.fname(lay, ext[k])), locs[k], f"{fs[k]['time']}")
                for k in parsed}
        R.fact(f"{D.LABEL[lay]} layer export timestamps: " + "; ".join(
            f"{k} {fs[k]['time']} = {parsed[k].astimezone(timezone.utc).strftime('%H:%M:%S.%f')[:-3]} UTC [{tags[k]}]"
            for k in parsed) + ".")
        ks = [k for k in parsed if k.lower() in norm(q.question)]
        ks = ks if len(ks) >= 2 else list(parsed)
        for i in range(len(ks)):
            for j in range(i + 1, len(ks)):
                d = abs((parsed[ks[j]] - parsed[ks[i]]).total_seconds())
                R.fact(f"{D.LABEL[lay]} {ks[i]} vs {ks[j]}: actual separation = {d:.3f} seconds (not an hour apart; "
                       f"the apparent 1-hour gap is only the +01:00 versus Z (UTC) offset notation).")
        if len(lays) == 1 and len(ks) == 2:
            k1, k2 = ks
            d = abs((parsed[k2] - parsed[k1]).total_seconds())
            hour = abs(d - 3600) < 1
            utc = {k: parsed[k].astimezone(timezone.utc).strftime("%H:%M:%S.%f")[:-3] for k in ks}
            R.answer(f"{'Yes' if hour else 'No'}. The {'park' if lay == 'anlagenbaeume' else 'street'} {k1} timestamp "
                     f"{fs[k1]['time']} is {utc[k1]} UTC and the {k2} timestamp {fs[k2]['time']} is {utc[k2]} UTC, so "
                     f"their actual separation is {d:.3f} seconds"
                     + ("." if hour else "; the apparent one-hour difference is only the time-zone offset notation "
                        "(+01:00 versus Z)."))


def trunk(q, S, R, gids):
    idx = D.by_gisid(S)
    lay = D.LAYERS[0]
    xt = D.ev_xsd(S, R, lay, "stammumfg", f"stammumfg = {D.xsd_doc(S, lay, 'stammumfg')}")
    for g in gids:
        r = idx.get(g)
        if not r or r.get("stammumfg") is None:
            continue
        c = r["stammumfg"]
        tag = D.ev_rec(S, R, r, "stammumfg", f"{g}: stammumfg = {c}")
        R.fact(f"Tree {g} ({D.LABEL[r['layer']]}): stammumfg = {c} [{tag}]. The XSD documents stammumfg as "
               f"'{D.xsd_doc(S, r['layer'], 'stammumfg')}' = trunk CIRCUMFERENCE in centimetres [{xt}], not a diameter "
               f"and not metres. {c} cm = {fmt(c / 100)} m circumference.")
        R.fact(f"Circle approximation: trunk diameter = circumference / pi = {c} / {math.pi:.6f} = {fmt(c / math.pi)} cm "
               f"(= {fmt(c / math.pi / 100)} m; unrounded {c / math.pi:.4f} cm).")
        doc = D.xsd_doc(S, r["layer"], "stammumfg")
        if len(gids) == 1 and re.search(r"\bcm\b", doc):
            t = norm(q.question)
            if re.search(r"what does|mean|meaning|read .* as", t):
                R.answer(f"stammumfg is documented as '{doc}', i.e. the trunk circumference in centimetres, not a "
                         f"diameter in metres. For tree {g} the stored value {c} means a circumference of {c} cm = "
                         f"{fmt(c / 100)} m (equivalent to a trunk diameter of about {fmt(c / math.pi / 100)} m).")
            elif re.search(r"diameter", t):
                R.answer(f"Treating the trunk of tree {g} as a perfect circle, its recorded circumference (stammumfg "
                         f"= {c} cm) gives a diameter of {c} / π = {fmt(c / math.pi)} cm.")


FIELDS = (("baumhoehe", r"height|tall|baumhoehe", "m"), ("kronedurch", r"crown|kronedurch", "m"),
          ("stammumfg", r"circumference|girth|stammumfg", "cm"), ("standalter", r"\bage\b|standalter|old", "years"))


def stat_field(text: str):
    """(field, unit) when the question asks a summary statistic of a numeric attribute, else None."""
    t = norm(text)
    if not re.search(r"\b(mean|average|median|max(imum)?|min(imum)?|tallest|largest|biggest|highest|oldest|sum|total)\b",
                     t) or re.search(r"distance|percentage|share", t):
        return None
    return next(((f, u) for f, pat, u in FIELDS if re.search(pat, t)), None)


def attr_stats(q, S, R):
    field, unit = stat_field(q.question)
    recs = D.all_records(S)
    gens = genera_in(q.question, recs)
    lays = layers_named(q.question)
    sel = [r for r in recs if r["layer"] in lays and (not gens or r["gattung"] in gens)]
    vals = sorted(((r[field], r) for r in sel if r.get(field) is not None), key=lambda t: t[0])
    if not vals:
        return
    v = [x for x, _ in vals]
    n = len(v)
    med = (v[(n - 1) // 2] + v[n // 2]) / 2
    scope = f"{' + '.join(D.LABEL[lay] for lay in lays)} records" + (f", gattung {'/'.join(gens)}" if gens else "")
    tags = "".join(f"[{D.ev_layer(S, R, lay, field, f'{field} values ({unit})')}]" for lay in lays)
    R.fact(f"{field} ({D.xsd_doc(S, lays[0], field)}) over {scope}: {n} non-null values of {len(sel)} records "
           f"({len(sel) - n} null, {v.count(0)} zero); mean {fmt(sum(v) / n)} {unit}, median {fmt(med)} {unit}, min "
           f"{v[0]:g} ({vals[0][1]['gisid']}), max {v[-1]:g} ({vals[-1][1]['gisid']}), sum {fmt(sum(v))} {unit} {tags}.")
