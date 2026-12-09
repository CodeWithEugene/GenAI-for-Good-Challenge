"""Address, parcel (plots) and external-link handlers for the rnb_lille family, plus link-based budgets."""
from __future__ import annotations

import re
from collections import Counter, defaultdict

from ..core import fmt, has, numbers
from ._rnb_lille_data import DET, area_ev, check, conditions, euros, fold, m2


WORD = {">": "more than", ">=": "at least", "<": "fewer than", "<=": "at most", "==": "exactly"}


def _ids(xs):
    xs = list(xs)
    return xs[0] if len(xs) == 1 else ", ".join(xs[:-1]) + " and " + xs[-1]


def _addr_label(a):
    return " ".join(x for x in (a.get("street_number"), a.get("street_rep"), a.get("street")) if x)


def addr_summary(K):
    rows = [a for b in K.B.values() for a in b["addrs"]]
    ids = {a["id"] for a in rows}
    none = [b["id"] for b in K.B.values() if not b["addrs"]]
    e = K.ev(K.rec, "all objects, addresses[]", f"{len(rows)} address rows, {len(ids)} distinct address ids")
    K.R.fact(f"Address links: {len(rows)} address rows across {len(K.B)} buildings, {len(ids)} distinct address IDs; "
             f"{len(none)} buildings have no address [{e}].")


def h_join(K):
    for i in K.ids:
        b = K.B[i]
        na, ne = len(b["addrs"]), len(b["ext"])
        e = K.ev(K.rec, f"[rnb_id={i}].addresses and [rnb_id={i}].ext_ids", f"{na} addresses, {ne} ext_ids")
        K.R.fact(f"{i} has {na} address links and {ne} ext_ids [{e}]. Flattening each list to one row per item and joining "
                 f"on rnb_id gives {na} x {ne} = {na * ne} output rows, all for 1 building ({i}) - the join repeats each "
                 "address once per external ID, so row count is not a building count.")
        K.say("join", f"Flattening {i}'s {na} address links and {ne} ext_ids and joining them on its RNB ID gives {na} x {ne} = "
              f"{na * ne} output rows.")
        K.say("join", f"Those rows represent {1 if na * ne else 0} building" + (f" ({i}); the join repeats each address once per "
              "external ID, so the row count is not a building count." if na * ne else "s, because one of the lists is empty."))
        K.R.fact(f"{i} addresses: " + "; ".join(f"{a['id']} ({a['source']})" for a in b["addrs"])
                 + ". ext_ids: " + "; ".join(f"{x['id']} ({x['source']})" for x in b["ext"]) + ".")


def h_addr_building(K):
    for i in K.ids:
        A = K.B[i]["addrs"]
        src = Counter(a.get("source") for a in A)
        noban = [a["id"] for a in A if not a.get("ban_id")]
        e = K.ev(K.rec, f"[rnb_id={i}].addresses[].source and .ban_id", f"{len(A)} address links: " + ", ".join(f"{c} from {s}" for s, c in src.items())
                 + f"; {len(noban)} without ban_id")
        K.R.fact(f"{i} has {len(A)} address links: " + ", ".join(f"{c} from source {s}" for s, c in src.items())
                 + f"; {len(noban)} have no ban_id (null) [{e}]" + (f": {', '.join(noban)}." if noban else "."))
        named = {m.lower(): m for m in src}
        for tok in re.findall(r"\b(ban|bdnb)\b", K.t):
            named.setdefault(tok, tok if tok == "bdnb" else "BAN")
        parts = [f"{src.get(v, 0)} from {v}" for v in named.values()]
        K.say("addrb", f"{i} has {len(A)} address links: {_ids(parts)}.")
        K.say("addrb", f"{len(noban)} of its address links have no ban_id" + (f" ({_ids(noban)})." if noban else "."))
        K.R.fact(f"{i} address list: " + "; ".join(f"{a['id']} = {_addr_label(a)} ({a['source']}, ban_id "
                                                    f"{a.get('ban_id') or 'none'})" for a in A) + ".")
    K.guide(r"addresses contains")


def h_queues(K):
    none = [b["id"] for b in K.B.values() if not b["addrs"]]
    miss = [b["id"] for b in K.B.values() if b["addrs"] and any(not a.get("ban_id") for a in b["addrs"])]
    e = K.ev(K.rec, "all objects, addresses = []", f"{len(none)} buildings with an empty addresses list")
    e2 = K.ev(K.rec, "all objects, addresses[].ban_id = null", f"{len(miss)} addressed buildings missing a ban_id")
    K.R.fact(f"Queue 1, buildings with no address at all (empty addresses list): {len(none)} [{e}]: {', '.join(none)}.")
    K.R.fact(f"Queue 2, buildings that have at least one address but at least one address link without ban_id: "
             f"{len(miss)} [{e2}]: {', '.join(miss)}. The queues do not overlap.")
    K.guide(r"optional ban_id")
    K.say("queue", f"{len(none)} buildings go in the no-address queue (empty addresses list), and {len(miss)} buildings go in "
          "the missing-ban_id queue (they have at least one address, but at least one address link has no ban_id); "
          "the two queues do not overlap.")


def h_postal(K):
    rows = [a for b in K.B.values() for a in b["addrs"]]
    pc = Counter(a.get("city_zipcode") for a in rows if (a.get("city_zipcode") or "").strip())
    blank = [a["id"] for a in rows if not (a.get("city_zipcode") or "").strip()]
    insee = Counter(a.get("city_insee_code") for a in rows)
    e = K.ev(K.rec, "all objects, addresses[].city_zipcode", f"nonblank postal codes {', '.join(sorted(pc))}")
    e2 = K.ev(K.rec, "all objects, addresses[].city_insee_code", f"city_insee_code {', '.join(sorted(insee))}")
    K.R.fact(f"Nonblank postal codes in the {len(rows)} address links: " + ", ".join(f"{p} ({c} rows)" for p, c in sorted(pc.items()))
             + f" [{e}]" + (f"; {len(blank)} blank postal code(s): {', '.join(blank)}." if blank else "."))
    K.R.fact("Commune INSEE code recorded for these addresses: " + ", ".join(f"{k} ({c} rows)" for k, c in insee.items())
             + f" [{e2}] - several postal codes but one INSEE commune code.")
    if pc and insee:
        K.say("postal", f"The nonblank postal codes in the supplied address links are {_ids(sorted(pc))}"
              + (f" ({len(blank)} address row{'s have' if len(blank) > 1 else ' has'} a blank postal code)." if blank else "."))
        K.say("postal", f"All {len(rows)} address links record commune INSEE code {next(iter(insee))}." if len(insee) == 1 else
              "The address links record commune INSEE codes " + _ids([f"{k} ({c} rows)" for k, c in insee.items()]) + ".")


def _matched_addresses(K):
    """Address rows whose street name and street number both appear in the question."""
    t, nums = fold(K.q.question), {str(int(n)) for n in numbers(K.q.question) if n == int(n)}
    out = defaultdict(set)
    for b in K.B.values():
        for a in b["addrs"]:
            st = fold(a.get("street"))
            if st and re.search(r"\b" + re.escape(st) + r"\b", t) and str(a.get("street_number", "")).strip() in nums:
                out[(a["id"], _addr_label(a), a.get("ban_id"), a.get("source"))].add(b["id"])
    return out


def h_address_lookup(K, m):
    blds = sorted({i for v in m.values() for i in v})
    for (aid, lab, ban, src), ids in sorted(m.items()):
        e = K.ev(K.rec, f"addresses[id={aid}] in " + ", ".join(f"[rnb_id={i}]" for i in sorted(ids)),
                 f"{aid} ({lab}) linked to {', '.join(sorted(ids))}")
        K.R.fact(f"Address '{lab}' = address ID {aid} (ban_id {ban or 'none'}, source {src}) is linked to "
                 f"{len(ids)} building(s): {', '.join(sorted(ids))} [{e}].")
    if len(m) > 1 and len(blds) == 1:
        K.R.fact(f"Yes: all {len(m)} matched addresses ({', '.join(a for a, *_ in sorted(m))}) are linked to the same RNB "
                 f"building {blds[0]}; they are distinct address IDs.")
    t = K.q.question
    if len(m) > 1 and has(t, r"same"):
        lst = _ids([f"{lab} (address ID {aid})" for (aid, lab, _, _) in sorted(m)])
        if len(blds) == 1:
            K.say("addr", f"Yes: {lst} are both linked to the same RNB building, {blds[0]}." if len(m) == 2 else
                  f"Yes: {lst} are all linked to the same RNB building, {blds[0]}.")
        else:
            K.say("addr", f"No: {lst} are linked to different RNB buildings: " + "; ".join(
                f"{aid} to {_ids(sorted(ids))}" for (aid, *_), ids in sorted(m.items())) + ".")
    shared = [(k, v) for k, v in sorted(m.items()) if len(v) > 1]
    if len(shared) == 1:
        (aid, lab, _, _), ids = shared[0]
        K.say("addr", f"Address {lab} (address ID {aid}) is linked to {len(ids)} RNB buildings here: {_ids(sorted(ids))}.")
        if has(t, r"merge|same building|one building"):
            K.say("addr", "No, the shared address is not enough to merge them: each RNB ID is a separate building record with its "
                  "own shape, and SourceGuide.txt describes addresses only as known links, so one address can serve several buildings.")
    elif len(m) == 1 and not shared:
        (aid, lab, _, _), ids = next(iter(m.items()))
        if not has(t, r"same"):
            K.say("addr", f"Address {lab} (address ID {aid}) is linked to RNB building {_ids(sorted(ids))}.")
    if any(len(v) > 1 for v in m.values()):
        K.R.note("A shared address link does not make two RNB IDs one building: each rnb_id is a separate building record "
                 "with its own shape; addresses are only known links and one address can serve several buildings. "
                 "Merging would need geometric/identity evidence, not a shared address.")
        K.guide(r"addresses contains")
    return blds


def h_plots(K):
    pid = re.findall(r"\b\d{5}[0-9A-Z]{3}[A-Z0-9]{2}\d{4}\b", K.q.question)
    for i in K.ids:
        b = K.B[i]
        P = b["plots"]
        if P is None:
            continue
        P = sorted(P, key=lambda p: -p["bdg_cover_ratio"])
        tot = sum(p["bdg_cover_ratio"] for p in P)
        e = K.ev(DET, f"[rnb_id={i}].plots", f"{len(P)} plots; largest {P[0]['id']} ratio {P[0]['bdg_cover_ratio']:.4f}"
                 if P else "no plots")
        if not P:
            K.R.fact(f"{i}: no parcel (plots) links returned [{e}].")
            continue
        K.R.fact(f"{i}: {len(P)} parcel links (plots) returned [{e}]. Largest share of the building geometry: parcel "
                 f"{P[0]['id']}, bdg_cover_ratio {P[0]['bdg_cover_ratio']} = {fmt(P[0]['bdg_cover_ratio'] * 100)}% of the building.")
        K.R.fact(f"{i} plots by bdg_cover_ratio: " + "; ".join(f"{p['id']} {fmt(p['bdg_cover_ratio'] * 100)}%" for p in P) + ".")
        t, r0 = K.q.question, P[0]["bdg_cover_ratio"]
        owner = has(t, r"owner|ownership|fiscal|belong")
        if owner:
            K.say("plots", f"No: the {len(P)} parcel links for {i} are geometric cadastral intersections, and SourceGuide.txt states "
                  "they are not ownership or fiscal assignments; the package has no owner field, so the owner cannot be identified.")
        elif has(t, r"how many parcel|largest share|which parcel"):
            K.say("plots", f"{len(P)} parcel links were returned for {i}; parcel {P[0]['id']} covers the largest share of its building "
                  f"geometry, {fmt(r0 * 100)}% (bdg_cover_ratio {r0:.4f}).")
        for p in P:
            if p["id"] in pid and not has(t, r"owner|ownership|fiscal|belong"):
                K.say("plots", f"About {fmt(p['bdg_cover_ratio'] * 100)}% of {i} lies on parcel {p['id']} "
                      f"(bdg_cover_ratio {p['bdg_cover_ratio']:.4f}).")
                if has(t, r"built on|parcel is built|of the parcel"):
                    K.say("plots", "No, it does not tell us how much of the parcel is built on: SourceGuide.txt defines "
                          "bdg_cover_ratio as the share of the building covered by that parcel, not the share of parcel area built "
                          "on, and the package gives no parcel areas.")
            if p["id"] in pid:
                e2 = K.ev(DET, f"[rnb_id={i}].plots[id={p['id']}].bdg_cover_ratio", f"bdg_cover_ratio = {p['bdg_cover_ratio']}")
                K.R.fact(f"Parcel {p['id']}: bdg_cover_ratio {p['bdg_cover_ratio']} = about {fmt(p['bdg_cover_ratio'] * 100)}% "
                         f"of {i}'s building geometry lies on it [{e2}].")
        if b["poly"] and has(K.q.question, r"sum|bookkeep|outside|left|remain|total"):
            out = b["area"] * (1 - tot)
            e3 = K.ev("Buildings.geojson", f"feature id={i}, geometry", f"{i} footprint {m2(b['area'])} in EPSG:2154")
            K.R.fact(f"Bookkeeping (pieces assumed non-overlapping, ratios as given): sum of the {len(P)} ratios = {tot:.6f} = "
                     f"{fmt(tot * 100)}% coverage; projected footprint {fmt(b['area'])} m² (EPSG:2154) x (1 - {tot:.6f}) = "
                     f"{fmt(out)} m² left outside the returned parcels [{e3}].")
            if not pid and not owner:
                for p in P:
                    K.ev(DET, f"[rnb_id={i}].plots[id={p['id']}].bdg_cover_ratio", f"bdg_cover_ratio = {p['bdg_cover_ratio']}")
                K.say("plots", f"Treating the {len(P)} returned parcel pieces of {i} as non-overlapping, their bdg_cover_ratio values "
                      f"sum to {tot:.6f} = {fmt(tot * 100)}% coverage, which leaves (1 - {tot:.6f}) x {fmt(b['area'], 3)} m² = "
                      f"{m2(out)} of its {m2(b['area'])} projected EPSG:2154 footprint outside them.")
    if has(K.q.question, r"owner|ownership|fiscal|belong"):
        K.guide(r"plots lists")  # quote the sentences the ownership answer relies on, not the ratio definition
        K.guide(r"not ownership")
    else:
        K.guide(r"bdg_cover_ratio")
    if has(K.q.question, r"owner|ownership|fiscal|belong"):
        K.R.note("No owner field exists in Records.json, BuildingDetails.json or Buildings.geojson; parcel links are geometric "
                 "intersections, so the owner cannot be identified from this package.")
    if pid:
        K.R.note("The package gives no parcel areas or geometries, so it cannot tell what share of a parcel is built on.")


def _select(K, conds):
    out = []
    for b in K.B.values():
        vals = {"address": len(b["addrs"]), "parcel": len(b["plots"] or []), "area": b["area"]}
        if all(vals[k] is not None and check(vals[k], op, x) for k, op, x in conds):
            out.append(b)
    return out


def h_filter(K):
    conds = conditions(K.q.question)
    if not conds:
        return
    sel = _select(K, conds)
    desc = "; ".join(f"{'footprint area (m²)' if k == 'area' else k + ' links'} {op} {x:g}" for k, op, x in conds)
    e = K.ev(DET, "all objects, addresses[], plots[] and shape", f"{len(sel)} buildings meet: {desc}"[:88])
    K.R.fact(f"Buildings meeting all conditions ({desc}): {len(sel)} [{e}]: " + "; ".join(
        f"{b['id']} (area {fmt(b['area'])} m², {len(b['addrs'])} addresses, {len(b['plots'] or [])} parcels)" for b in sel) + ".")
    human = [f"footprint area {WORD[op]} {x:g} m²" if k == "area" else f"{WORD[op]} {x:g} {k} links" for k, op, x in conds]
    K.say("filter", f"{len(sel)} supplied buildings satisfy all {len(conds)} conditions ({_ids(human)})"
          + (": " + _ids([f"{b['id']} ({m2(b['area'])}, {len(b['addrs'])} address links, {len(b['plots'] or [])} parcel links)"
                          for b in sel]) + "." if sel else "."))
    for b in sel:
        K.ev(DET, f"[rnb_id={b['id']}].addresses and [rnb_id={b['id']}].plots",
             f"{b['id']}: {len(b['addrs'])} addresses, {len(b['plots'] or [])} plots")
        if b["poly"]:
            area_ev(K, b)
    for k, op, x in conds:
        K.R.fact(f"Condition '{k} {op} {x:g}' alone is met by {len(_select(K, [(k, op, x)]))} buildings.")


def h_visit_budget(K):
    conds = [c for c in conditions(K.q.question) if c[0] == "address"]
    sel = _select(K, conds)
    rates = euros(K.q.question)
    per_b = next((v for v, u in rates if re.search(r"building|visit|site", u)), 0.0)
    per_a = next((v for v, u in rates if "address" in u), 0.0)
    na = sum(len(b["addrs"]) for b in sel)
    tot = per_b * len(sel) + per_a * na
    desc = ", ".join(f"address links {op} {x:g}" for _, op, x in conds)
    e = K.ev(K.rec, "all objects, addresses[]", f"{len(sel)} buildings with {desc}, {na} address links")
    K.R.fact(f"Buildings with {desc}: {len(sel)} visits [{e}]: " + "; ".join(f"{b['id']} ({len(b['addrs'])})" for b in sel) + ".")
    K.R.fact(f"Budget = {len(sel)} buildings x €{fmt(per_b)} + {na} address links x €{fmt(per_a)} = €{fmt(per_b * len(sel))} + "
             f"€{fmt(per_a * na)} = €{fmt(tot)} (hypothetical rates from the question).")
    if conds and per_b and per_a:
        spell = lambda x: ["zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten"][int(x)] \
            if x == int(x) and 0 <= x <= 10 else f"{x:g}"
        cond = " and ".join(f"{WORD[op]} {spell(x)} address link{'' if x == 1 else 's'}" for _, op, x in conds)
        K.say("visit", f"{len(sel)} supplied buildings have {cond}, so there would be {len(sel)} building visits.")
        K.say("visit", f"At €{fmt(per_b)} per building plus €{fmt(per_a)} for each of their {na} address links, the budget is "
              f"{len(sel)} x €{fmt(per_b)} + {na} x €{fmt(per_a)} = €{fmt(per_b * len(sel))} + €{fmt(per_a * na)} = €{fmt(tot)}.")


def h_postage(K):
    price = next((v for v, u in euros(K.q.question) if "letter" in u), None)
    if price is None:
        return
    rows = [a["id"] for b in K.B.values() for a in b["addrs"]]
    dist = set(rows)
    dup = sorted(i for i, c in Counter(rows).items() if c > 1)
    e = K.ev(K.rec, "all objects, addresses[].id", f"{len(rows)} address rows, {len(dist)} distinct address ids")
    K.R.fact(f"Address rows in the extract: {len(rows)}; distinct address IDs: {len(dist)} [{e}]"
             + (f"; repeated ID(s): {', '.join(dup)}." if dup else "."))
    K.R.fact(f"Postage, one letter per distinct address ID: {len(dist)} x €{fmt(price)} = €{fmt(len(dist) * price)}. "
             f"One letter per address row would cost {len(rows)} x €{fmt(price)} = €{fmt(len(rows) * price)}; deduplicating saves "
             f"€{fmt((len(rows) - len(dist)) * price)} ({len(rows) - len(dist)} letter(s)).")
    K.say("post", f"There are {len(dist)} distinct address IDs among the {len(rows)} supplied address rows, so the postage bill is "
          f"{len(dist)} x €{fmt(price)} = €{fmt(len(dist) * price)}.")
    K.say("post", f"One letter per address row would cost {len(rows)} x €{fmt(price)} = €{fmt(len(rows) * price)}, so deduplicating "
          f"saves €{fmt((len(rows) - len(dist)) * price)}" + (f" (repeated address ID: {_ids(dup)})." if dup else "."))


def route(K, pair_geom) -> bool:
    t, hit = K.q.question, False
    m = _matched_addresses(K)
    ids = list(K.ids)
    if m:
        ids += [i for i in h_address_lookup(K, m) if i not in ids]
        hit = True
    if has(t, r"flatten|join"):
        h_join(K); hit = True
    elif K.ids and has(t, r"address", r"ban_id|\bban\b|bdnb|source"):
        h_addr_building(K); hit = True
    if has(t, r"no address|cleanup|missing at least one ban_id"):
        h_queues(K); hit = True
    if has(t, r"postal|postcode|zip"):
        h_postal(K); hit = True
    if K.ids and has(t, r"parcel|plot|owner"):
        h_plots(K); hit = True
    if has(t, r"shortlist|satisf(y|ies) all"):
        h_filter(K); hit = True
    if has(t, r"€|eur", r"per building|per visit") and has(t, r"address"):
        h_visit_budget(K); hit = True
    if has(t, r"letter|postage"):
        h_postage(K); hit = True
    if len(ids) >= 2 and has(t, r"distance|how far|far apart|gap|overlap|merge|same building"):
        pair_geom(K, ids[0], ids[1]); hit = True
    return hit
