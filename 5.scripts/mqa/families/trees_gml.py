"""Berlin tree register (Baumbestand Berlin) WFS exports: anlagenbaeume (park) and strassenbaeume (street).

Each layer comes as GML 3.2, GeoJSON and GeoPackage (same records; verified identical), with XSD schemas,
WFS capabilities, the publisher CSW record and an organiser SourceGuide.txt. Coordinates are EPSG:25833
(easting, northing in metres). Native GML is the primary reader; nulls are absent property elements.
"""
from __future__ import annotations

import json
import re
from collections import Counter

from ..core import Question, Retrieval, Sources, fmt, has, norm
from . import _trees_gml_calc as C
from . import _trees_gml_data as D
from . import _trees_gml_geo as G

GISID = r"\b\d{8}_[0-9a-f]{8}\b"


def match(q: Question) -> bool:
    S = Sources(q.source_ids)
    return any(S.has(D.fname(lay, ext)) for lay in D.LAYERS for ext in ("gml", "geojson", "gpkg", "schema.xsd"))


def _num(word: str) -> float | None:
    w = word.lower()
    return float(w) if re.fullmatch(r"\d+(\.\d+)?", w) else C.WORDS.get(w)


def street_share(q, S, R):
    t = norm(q.question)
    m = re.search(r"at least (\w+) (?:returned )?(?:street-tree )?records", t)
    min_n = _num(m.group(1)) if m else 1
    cap = re.search(r"(no higher than|at most|not more than|no more than|below|under|less than)\s*(\d+(?:\.\d+)?)\s*%", t)
    L = D.layer_records(S, "strassenbaeume")
    genus = (C.genera_in(q.question, L) or [Counter(r["gattung"] for r in L).most_common(1)[0][0]])[0]
    groups = Counter(r.get("strname") for r in L)
    hits = Counter(r.get("strname") for r in L if r["gattung"] == genus)
    rows = []
    for s, n in groups.items():
        sh = hits[s] / n * 100
        ok = n >= min_n
        if cap:
            lim = float(cap.group(2))
            ok = ok and (sh <= lim + 1e-9 if cap.group(1) in ("no higher than", "at most", "not more than", "no more than")
                         else sh < lim - 1e-9)
        rows.append((s, hits[s], n, sh, ok))
    elig = sorted([r for r in rows if r[4]], key=lambda r: -r[3])
    tag = D.ev_layer(S, R, "strassenbaeume", "strname and gattung", f"{genus} records / all records by strname, "
                     f"{len(elig)} eligible streets: " + "; ".join(f"{s} {k}/{n} = {fmt(sh)}%" for s, k, n, sh, _ in elig))
    rule = f"at least {min_n:g} street-tree records" + (f" and {genus} share {cap.group(1)} {cap.group(2)}%" if cap else "")
    if not elig:
        R.fact(f"No street meets the rule ({rule}) [{tag}].")
        return
    best = [r for r in elig if abs(r[3] - elig[0][3]) < 1e-9]
    R.fact(f"Eligible streets ({rule}): {len(elig)}. Highest {genus} share: " + "; ".join(
        f"{s} with {k} {genus} of {n} records = {fmt(sh)}%" for s, k, n, sh, _ in best)
           + f" ({'tie of ' + str(len(best)) if len(best) > 1 else 'no tie'}) [{tag}].")
    R.fact("All streets with their counts (genus records / all records = share; eligible marked *): " + "; ".join(
        f"{'*' if ok else ''}{s} {k}/{n} = {fmt(sh)}%" for s, k, n, sh, ok in sorted(rows, key=lambda r: (-r[2], r[0]))
        if n >= max(2, min_n / 2)) + ".")
    R.note("Street = strname (XSD 'Straße') in the street layer; counts are records returned in this extract window only.")
    if m:
        cond = f" and a {genus} share {cap.group(1)} {cap.group(2)}%" if cap else ""
        win = "; ".join(f"{s} with {k} {genus} of {n} street-tree records = {fmt(sh)}%" for s, k, n, sh, _ in best)
        R.answer(f"Among the {len(elig)} streets with at least {min_n:g} returned street-tree records{cond}, the highest "
                 f"{genus} share is on {win}. " + (f"These {len(best)} streets are tied." if len(best) > 1 else
                                                   "There is no tie"
                                                   + (f": the next highest eligible share is {elig[1][0]} with "
                                                      f"{elig[1][1]} of {elig[1][2]} = {fmt(elig[1][3])}%."
                                                      if len(elig) > 1 else ".")))


def street_most(q, S, R):
    L = D.layer_records(S, "strassenbaeume")
    c = Counter(r.get("strname") for r in L).most_common()
    best = [s for s, n in c if n == c[0][1]]
    tag = D.ev_layer(S, R, "strassenbaeume", "strname", f"{best[0]}: {c[0][1]} records")
    R.fact(f"Street with the most street-tree records in this extract: " + ", ".join(best) + f" with {c[0][1]} of "
           f"{len(L)} returned street-tree records [{tag}]. Next: " + ", ".join(f"{s} {n}" for s, n in c[len(best):len(best) + 3])
           + ".")
    _coverage_notes(S, R, short=True)
    R.fact(f"This is NOT a whole-street Berlin inventory total: it counts only records returned inside the frozen "
           f"query window, so trees of the same street outside the window are not included.")
    if len(best) == 1:
        R.answer(f"{best[0]} has the most street-tree records in this supplied extract, with {c[0][1]} of the {len(L)} "
                 f"returned street-tree records. No, this is not a whole-street Berlin inventory total: it counts only "
                 f"records returned in the frozen query window{_bbox_text(S)}, which the source guide says is not "
                 f"city-wide coverage.")


def _bbox_text(S) -> str:
    if not S.has("SourceGuide.txt"):
        return ""
    m = re.search(r"bbox\s*([\d.]+,[\d.]+,[\d.]+,[\d.]+)(?:\s+in\s+(EPSG:\d+))?", S.text("SourceGuide.txt"))
    return f" (bbox {m.group(1)}{' in ' + m.group(2) if m.group(2) else ''})" if m else ""


def _coverage_notes(S, R, short=False):
    g = D.guide(S, R, r"frozen WFS query requested bbox")
    if g:
        R.note(f"SourceGuide.txt: \"{g[0]}\" [{g[1]}]")
    g = D.guide(S, R, r"not city-wide")
    if g:
        R.note(f"SourceGuide.txt: \"{g[0]}\" [{g[1]}]")
    if not short and S.has("publisher_csw.xml"):
        ab = D.csw_facts(S.path("publisher_csw.xml"))["abstract"]
        tag = R.ev(S.sid("publisher_csw.xml"), "gmd:identificationInfo/gmd:abstract", ab)
        R.note(f"Publisher abstract: \"{ab}\" (= the data cover street trees and only part of the trees in green "
               f"spaces/parks) [{tag}].")


def coverage(q, S, R):
    n = {lay: len(D.layer_records(S, lay)) for lay in D.LAYERS}
    R.fact(f"No. The extract holds {n['anlagenbaeume']} park + {n['strassenbaeume']} street = {sum(n.values())} "
           f"records from one small query window; it cannot support a complete count of every tree in Berlin. The "
           f"declared scope covers street trees and only part of the park/green-space trees; forests are not part of "
           f"either layer, so neither the window nor the service is a complete city tree census.")
    _coverage_notes(S, R)
    R.fact("Supported coverage: street trees plus the part of park/green-space trees held in the register, for the "
           "returned window only (both layers in district " + ", ".join(sorted({r.get('bezirk') or '?' for r in
                                                                               D.all_records(S)})) + ").")
    ab = D.csw_facts(S.path("publisher_csw.xml"))["abstract"] if S.has("publisher_csw.xml") else ""
    if ab:
        R.answer(f"No. The extract contains only {sum(n.values())} records ({n['anlagenbaeume']} park + "
                 f"{n['strassenbaeume']} street) from one frozen WFS query window{_bbox_text(S)}, and the publisher "
                 f"describes the data as covering street trees and only part of the trees in green spaces (\"{ab}\"), "
                 f"so it cannot support a complete count of every tree in Berlin, including all parks and forests. It "
                 f"supports only counts of the registered street trees and the registered subset of park trees within "
                 f"that window.")


def distinct_trees(q, S, R):
    tot, all_same = 0, True
    for lay in D.LAYERS:
        fs = D.formats_summary(S, lay)
        ids = [v["ids"] for v in fs.values()]
        same = all(i == ids[0] for i in ids)
        all_same = all_same and same and len(ids) == 3
        tot += len(ids[0])
        where = {"GML": ("gml", "@numberReturned and wfs:member gisid"),
                 "GeoJSON": ("geojson", "numberReturned and features[].properties.gisid"),
                 "GeoPackage": ("gpkg", f"table {lay}, row count and column gisid")}
        locs = []
        for k, v in fs.items():
            ext, loc = where[k]
            claim = (f"{v['n']} {lay} features" + (f", numberReturned {v['returned']}" if v.get("returned") is not None else "")
                     + f", {len(v['ids'])} distinct gisids" + (", the same set in every format" if same and len(ids) > 1 else ""))
            locs.append(f"{k} {v['n']} [{R.ev(S.sid(D.fname(lay, ext)), loc, claim)}]")
        R.fact(f"{D.LABEL[lay]} layer: " + ", ".join(locs) + f" features; gisid sets "
               f"{'identical across formats' if same else 'DIFFER between formats'} -> {len(ids[0])} distinct trees.")
    shared = {r["gisid"] for r in D.layer_records(S, "anlagenbaeume")} & {r["gisid"] for r in D.layer_records(S, "strassenbaeume")}
    if all_same:
        R.answer(f"You have {tot - len(shared)} distinct registered trees: {len(D.layer_records(S, 'anlagenbaeume'))} in "
                 f"the park layer and {len(D.layer_records(S, 'strassenbaeume'))} in the street layer. The GML, GeoJSON "
                 f"and GeoPackage files of each layer contain identical gisid sets, so they are multiple representations "
                 f"of the same records, and adding all three downloads would wrongly give {3 * tot}.")
    R.fact(f"Distinct registered trees = {tot - len(shared)} ({len(D.layer_records(S, 'anlagenbaeume'))} park + "
           f"{len(D.layer_records(S, 'strassenbaeume'))} street; {len(shared)} gisids shared between layers). Counting "
           f"all three downloads would triple-count the same records ({3 * tot}).")
    g = D.guide(S, R, r"multiple representations")
    if g:
        R.note(f"SourceGuide.txt: \"{g[0]}\" [{g[1]}]")


def licence(q, S, R):
    if S.has("publisher_csw.xml"):
        use = D.csw_facts(S.path("publisher_csw.xml"))["use"]
        # cite the otherConstraints element that holds the licence id, name and url (else the first one)
        i = next((k for k, u in enumerate(use) if u.startswith("{")), 0)
        tag = R.ev(S.sid("publisher_csw.xml"), "gmd:resourceConstraints/gmd:MD_LegalConstraints (with gmd:useConstraints)/"
                   f"gmd:otherConstraints[{i + 1}]/gco:CharacterString", use[i] if use else "")
        R.fact(f"Publisher CSW metadata use constraints: \"{' / '.join(use)}\" [{tag}].")
    if S.has("capabilities.xml"):
        fees = D.capabilities_facts(S.path("capabilities.xml"))["fees"]
        tag = R.ev(S.sid("capabilities.xml"), "ows:ServiceIdentification/ows:Fees", fees)
        R.fact(f"WFS capabilities ows:Fees: \"{fees}\" [{tag}].")
    lic = next((json.loads(u) for u in (D.csw_facts(S.path("publisher_csw.xml"))["use"] if S.has("publisher_csw.xml")
                                          else []) if u.startswith("{")), None)
    if lic:
        R.answer(f"The publisher metadata attaches the {lic.get('name')} licence to the tree-register service, with the "
                 f"licence link {lic.get('url')}. It is declared in the publisher's catalogue use constraints"
                 + (" and the WFS capabilities" if S.has("capabilities.xml") else "") + " as the data licence for the "
                 "tree records, not the licence of a map background or software package.")
        R.fact(f"Licence: {lic.get('name')} (id {lic.get('id')}), link {lic.get('url')}. It is the publisher's data "
               f"licence for the tree-register data, not the licence of a map background or software package.")
    g = D.guide(S, R, r"data licence:")
    if g:
        R.note(f"SourceGuide.txt: \"{g[0]}\" [{g[1]}]")


def record_lookup(S, R, gids):
    idx = D.by_gisid(S)
    for g in gids:
        r = idx.get(g)
        if not r:
            R.fact(f"gisid {g} is not among the returned records of either layer.")
            continue
        keep = ("namenr", "strname", "art_bot", "gattung", "gattung_deutsch", "pflanzjahr", "standalter", "kronedurch",
                "stammumfg", "baumhoehe")
        tag = D.ev_rec(S, R, r, "all properties and gml:pos", f"record {g}")
        R.fact(f"Record {g} ({D.LABEL[r['layer']]}): " + ", ".join(f"{k}={r[k]!r}" for k in keep if k in r)
               + f"; point easting {r['x']}, northing {r['y']} ({D.native_srs(S)}) [{tag}].")


def overview(q, S, R):
    for lay in D.LAYERS:
        L = D.layer_records(S, lay)
        if not L:
            continue
        top = Counter(r["gattung"] for r in L).most_common(3)
        nulls = {k: sum(r.get(k) is None for r in L) for k in L[0] if k not in ("x", "y")}
        tag = D.ev_layer(S, R, lay, "all properties", f"{len(L)} {lay} records")
        R.fact(f"{D.LABEL[lay]} layer: {len(L)} records [{tag}]; top genera " + ", ".join(f"{g} {c}" for g, c in top)
               + "; null counts " + ", ".join(f"{k} {v}" for k, v in nulls.items() if v) + ".")
    srs = D.native_srs(S)
    R.note(f"Coordinates: {srs} ({D.crs_name(D.epsg_of(srs))}), easting then northing, in all native formats.")
    _coverage_notes(S, R)


def retrieve(q: Question, S: Sources, R: Retrieval) -> None:
    t = q.question
    gids = list(dict.fromkeys(re.findall(GISID, t)))
    routes = [
        (has(t, r"licen[cs]e"), lambda: licence(q, S, R)),
        (has(t, r"timestamp"), lambda: C.timestamps(q, S, R)),
        (has(t, r"\bfid\b"), lambda: C.fid_join(q, S, R)),
        (has(t, r"standortnr|local tree number"), lambda: C.standortnr(q, S, R)),
        (has(t, r"owner|eigentuemer"), lambda: C.owner(q, S, R)),
        (has(t, r"easting") and has(t, r"northing"), lambda: G.box(q, S, R)),
        (has(t, r"longitude|latitude|web map|wgs ?84"), lambda: G.lonlat(q, S, R, gids)),
        (has(t, r"within \d+(\.\d+)? ?(m\b|met)"), lambda: G.radius(q, S, R, gids)),
        (has(t, r"smallest|closest|nearest", r"distance"), lambda: G.nearest_pair(q, S, R)),
        (has(t, r"shade|shadow|what do the supplied geometries"), lambda: G.shade(q, S, R)),
        (has(t, r"crown|circle|disc") and bool(gids) and not has(t, r"shade|trunk|circumference|stammumfg"),
         lambda: G.circles(q, S, R, gids)),
        (has(t, r"circumference|stammumfg|trunk"), lambda: C.trunk(q, S, R, gids)),
        (has(t, r"streets? with|eligible street"), lambda: street_share(q, S, R)),
        (has(t, r"street", r"most") and not has(t, r"streets? with"), lambda: street_most(q, S, R)),
        (has(t, r"distinct", r"art_bot|gattung label|species"), lambda: C.labels(q, S, R)),
        (has(t, r"german (genus )?label|gattung_deutsch|german genus"), lambda: C.german_genus(q, S, R, gids)),
        ((has(t, r"genus|gattung") or bool(C.genera_in(t, D.all_records(S))))
         and not has(t, r"german|planted|streets? with|distinct|crown|circle") and not C.stat_field(t),
         lambda: C.genus_stats(q, S, R)),
        (bool(C.stat_field(t)) and not gids, lambda: C.attr_stats(q, S, R)),
        (has(t, r"zero") and has(t, r"crown|height"), lambda: C.zeros(q, S, R)),
        (has(t, r"minus|disagree") and has(t, r"age"), lambda: C.age_check(q, S, R)),
        (has(t, r"planting year|pflanzjahr|stored age") and has(t, r"\bno\b|null|missing|without")
         and not has(t, r"minus"), lambda: C.planting_nulls(q, S, R)),
        (has(t, r"planted") and has(t, r"\d{4}\s*(through|to|until|and|-)\s*\d{4}"), lambda: C.planting_range(q, S, R)),
        (has(t, r"complete count|every tree|city-?wide|forests|coverage"), lambda: coverage(q, S, R)),
        (has(t, r"distinct|count the same|three times|duplicate") and has(t, r"gml|geojson|geopackage|download|format")
         and not has(t, r"\bfid\b|art_bot"), lambda: distinct_trees(q, S, R)),
    ]
    hit = 0
    for cond, fn in routes:
        if cond:
            fn()
            hit += 1
    if hit != 1:  # a composed answer is only safe when exactly one analysis claimed the question
        R.answers.clear()
    if gids and not any(g in " ".join(R.facts) for g in gids):
        record_lookup(S, R, gids)
    if not hit:
        overview(q, S, R)
