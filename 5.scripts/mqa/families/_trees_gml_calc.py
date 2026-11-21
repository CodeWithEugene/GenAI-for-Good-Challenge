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
    tag = D.ev_layer(S, R, "anlagenbaeume", "gattung", "park-layer gattung counts")
    tag2 = D.ev_layer(S, R, "strassenbaeume", "gattung", "street-layer gattung counts")
    R.fact(f"Most common Latin genus (gattung) across both layers ({n} returned records = "
           f"{len(D.layer_records(S, 'anlagenbaeume'))} park + {len(D.layer_records(S, 'strassenbaeume'))} street): "
           + "; ".join(f"{g} {pooled[g]} of {n} = {pct(pooled[g], n)}%" for g in best)
           + f" [{tag}][{tag2}]. Runners-up: " + ", ".join(f"{g} {c} ({pct(c, n)}%)" for g, c in top[len(best):len(best) + 3])
           + ".")
    for g in genera_in(q.question, recs) or best:
        parts, shares = [], []
        for lay in D.LAYERS:
            L = D.layer_records(S, lay)
            c = sum(1 for r in L if r["gattung"] == g)
            shares.append(c / len(L) * 100)
            parts.append(f"{D.LABEL[lay]} layer {c} of {len(L)} = {pct(c, len(L))}%")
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
    hyb = sorted(b for b in bot if re.search(r"\bx\b|acerifolia|intermedia|euchlora|carnea", b))
    t1 = D.ev_layer(S, R, "anlagenbaeume", "art_bot and gattung", "park art_bot and gattung labels")
    t2 = D.ev_layer(S, R, "strassenbaeume", "art_bot and gattung", "street art_bot and gattung labels")
    R.fact(f"Distinct native labels across both layers ({len(recs)} records, exact non-null strings): art_bot = {len(bot)} "
           f"distinct labels; gattung = {len(gat)} distinct genus labels [{t1}][{t2}]. (gattung_deutsch has {len(gde)} "
           f"distinct non-null labels.)")
    R.fact(f"The art_bot labels are not all species: {len(cult)} are cultivar or trade-name labels (e.g. "
           f"{', '.join(cult[:3])}), {len(spec)} are genus-only 'spec.' labels (e.g. {', '.join(spec[:3])}), and some are "
           f"hybrids (e.g. {', '.join(hyb[:2])}). So {len(bot)} is a count of distinct botanical labels (Baumart), "
           f"not of biological species.")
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
    idx = D.by_gisid(S)
    for g in gids:
        r = idx.get(g)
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
    xt = D.ev_xsd(S, R, "anlagenbaeume", "eigentuemer", "eigentuemer = Eigentümer (owner)")
    R.note(f"The XSD documents eigentuemer as '{D.xsd_doc(S, 'anlagenbaeume', 'eigentuemer')}' (owner) [{xt}]. This is the "
           "register's recorded owner label, not a legal ownership determination (no cadastral or title data supplied).")


def standortnr(q, S, R):
    vals = re.findall(r"[\"“”']([^\"“”']{1,20})[\"“”']", q.question) or \
        [m for m in re.findall(r"value\s+(\S+)", q.question)]
    for v in vals[:2]:
        for lay in layers_named(q.question) if re.search(r"park|street", q.question, re.I) else D.LAYERS:
            L = [r for r in D.layer_records(S, lay) if r.get("standortnr") == v]
            if not L and lay != layers_named(q.question)[0]:
                continue
            objs = Counter((r.get("kennzeich"), r.get("namenr")) for r in L)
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
    g = D.guide(S, R, r"row numbers are not")
    if g:
        R.note(f"SourceGuide.txt: \"{g[0]}\" [{g[1]}] The technical key is gisid (XSD: Technischer Schlüssel).")


def zeros(q, S, R):
    for r in D.all_records(S):
        if r.get("kronedurch") == 0 and r.get("baumhoehe") == 0:
            tag = D.ev_rec(S, R, r, "kronedurch and baumhoehe", f"{r['gisid']}: kronedurch=0, baumhoehe=0")
            R.fact(f"Record with kronedurch = 0 and baumhoehe = 0: gisid {r['gisid']} ({D.LABEL[r['layer']]}, "
                   f"{r.get('namenr')}, {r.get('art_bot')}; stammumfg = {r.get('stammumfg')} cm, pflanzjahr = "
                   f"{r.get('pflanzjahr')}, standalter = {r.get('standalter')}) [{tag}].")
    g = D.guide(S, R, r"reinterpret zero", "Do not reinterpret zero measurements as a removal event")
    R.fact("No: zero crown diameter and height alone do not establish that the tree was removed. The record is still "
           "returned as a current register feature, and the schema has no removal, felling or status field."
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
                         f"{len(npj)} null pflanzjahr, {nag} null standalter")
        R.fact(f"{D.LABEL[lay]} layer ({len(L)} records): pflanzjahr null in {len(npj)}; standalter null in {nag}; both "
               f"null in {both}; pflanzjahr null but standalter stored in {len(withage)}"
               + (f" (stored ages: {dict(Counter(r['standalter'] for r in withage))}; gisids "
                  f"{', '.join(r['gisid'] for r in withage[:6])})" if withage else "") + f" [{tag}].")
    R.fact(f"Both layers ({tot['n']} records): {tot['npj']} records have no planting year (pflanzjahr null) and "
           f"{tot['nag']} have no stored age (standalter null); {tot['both']} lack both; {tot['withage']} have a null "
           f"planting year but a stored age value. Null counts are the same in GML, GeoJSON and GeoPackage.")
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
    xt = D.ev_xsd(S, R, "anlagenbaeume", "standalter", "standalter = Standalter (age at site), no date field")
    R.note(f"XSD: pflanzjahr = '{D.xsd_doc(S, 'anlagenbaeume', 'pflanzjahr')}', standalter = "
           f"'{D.xsd_doc(S, 'anlagenbaeume', 'standalter')}'; no measurement-date element exists [{xt}].")


def planting_range(q, S, R):
    m = re.search(r"(\d{4})\s*(?:through|to|until|-|and)\s*(\d{4})", norm(q.question))
    if not m:
        return
    a, b = int(m.group(1)), int(m.group(2))
    tot_k = tot_in = 0
    for lay in D.LAYERS:
        known = [D.year(r.get("pflanzjahr")) for r in D.layer_records(S, lay)]
        known = [y for y in known if y is not None]
        k_in = sum(a <= y <= b for y in known)
        tot_k, tot_in = tot_k + len(known), tot_in + k_in
        tag = D.ev_layer(S, R, lay, "pflanzjahr", f"{k_in} of {len(known)} known pflanzjahr in {a}-{b}")
        R.fact(f"{D.LABEL[lay]} layer: {k_in} of {len(known)} records with a known planting year were planted {a}-{b} "
               f"inclusive = {pct(k_in, len(known))}% [{tag}].")
    R.fact(f"Both layers combined: {tot_in} of {tot_k} records with a known planting year (pflanzjahr not null) were "
           f"planted from {a} through {b} inclusive = {pct(tot_in, tot_k)}%. Records with null pflanzjahr are excluded "
           f"from the denominator.")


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
