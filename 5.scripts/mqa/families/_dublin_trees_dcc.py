"""Dublin City Council (DCC.json) calculators. Each handler returns True when it recorded something."""
from __future__ import annotations

import math
import re
from collections import Counter
from itertools import combinations

from ..core import fmt, has, numbers
from ._dublin_trees_data import (ANALYSIS, COSTS, DCC, DCC_META, GUIDE, and_join, blank, label_head, load_costs,
                                 mean, n_, ordinal, pct, street_key)

Q = '"'


def _pt_rows(c):
    r = c.rules
    tall = set(r["tall"])
    return [x for x in c.dcc if x["Condition"] == r["poor"] and x["Height"] in tall and x["Species"] != r["spl"]]


def _pt_locator(c):
    r = c.rules
    return (f"Condition = {Q}{r['poor']}{Q} AND Height in {', '.join(r['tall'])} AND Species != {Q}{r['spl']}{Q}")


def named_streets(c) -> list[str]:
    """Normalised street labels that appear in the question text (longest first, non-overlapping)."""
    up = c.raw.upper()
    keys = sorted({street_key(x["Street"]) for x in c.dcc if not blank(x["Street"])}, key=len, reverse=True)
    found, taken = [], []
    for k in keys:
        if len(k) < 8 or " " not in k:
            continue
        for m in re.finditer(rf"(?<![A-Z]){re.escape(k)}(?![A-Z])", up):
            if not any(a < m.end() and m.start() < b for a, b in taken):
                taken.append(m.span())
                found.append(k)
                break
    return found


def _street_fact(c, key, counts, label=""):
    spell = Counter(x["Street"] for x in c.dcc if street_key(x["Street"]) == key)
    parts = "; ".join(f"{Q}{s}{Q} {n}" for s, n in spell.most_common())
    tag = c.ev(DCC, f"Street, case-insensitive trimmed match = {key}", f"{counts[key]} records ({parts})")
    exact = spell.get(key, 0)
    c.R.fact(f"{label}{key}: {counts[key]} records after trimming spaces and ignoring letter case, made of literal "
             f"spellings {parts} [{tag}]. A literal search for exactly {Q}{key}{Q} finds {exact}, i.e. "
             f"{counts[key] - exact} fewer (the other-case spellings).")
    first = key.split()[0]
    near = Counter(x["Street"] for x in c.dcc if not blank(x["Street"])  # labels exactly as stored
                   and street_key(x["Street"]) != key and street_key(x["Street"]).startswith(first + " "))
    near = near.most_common(5)
    if near:
        c.R.fact(f"Other stored labels starting with {first} are NOT merged into {key} (abbreviations/other "
                 f"spellings stay separate): " + "; ".join(f"{Q}{s}{Q} {n}" for s, n in near) + ".")
    return spell, exact, near


def streets(c) -> bool:
    if not c.dcc or has(c.text, r"poor-and-tall|poor and tall|inspection|credit"):
        return False
    named = named_streets(c)
    top = has(c.text, r"street") and has(c.text, r"most records|largest|most trees|highest|top")
    if not (named or top):
        return False
    counts = Counter(street_key(x["Street"]) for x in c.dcc if not blank(x["Street"]))
    if top:
        k, n = counts.most_common(1)[0]
        spell, exact, near = _street_fact(c, k, counts, "Street label with the most records: ")
        second = counts.most_common(2)[1]
        c.R.fact(f"Runner-up after normalisation: {second[0]} with {second[1]} records.")
        if second[1] < n:
            c.R.answer(f"{k} has the most DCC records after trimming spaces and ignoring letter case, with a total of "
                       f"{n_(n)}.")
            others = [(s, v) for s, v in spell.items() if s != k]
            alt = next(((s, v) for s, v in near if street_key(s).startswith(k[:len(k.split()[0]) + 4])), None)
            if others and k in c.raw.upper():
                if alt:
                    c.ev(DCC, f"Street = {Q}{alt[0]}{Q} (exact stored label)", f"{alt[1]} records")
                c.R.answer(f"Searching only the exact label {Q}{k}{Q} finds {n_(exact)}, because "
                           + and_join(f"{n_(v)} {'record is' if v == 1 else 'records are'} spelled {Q}{s}{Q}"
                                      for s, v in others)
                           + " (a letter-case difference only); under the rule, abbreviations and other spelling "
                           "variants" + (f" such as {Q}{alt[0]}{Q} ({n_(alt[1])} records)" if alt else "")
                           + " are not merged.")
    for k in named:
        if not top or k != counts.most_common(1)[0][0]:
            spell, exact, near = _street_fact(c, k, counts)
            c.R.answer(f"Ignoring letter case (after trimming spaces), {k} has {n_(counts[k])} DCC records in total"
                       + (", split between " + and_join(f"{Q}{s}{Q} ({n_(v)})" for s, v in spell.most_common())
                          if len(spell) > 1 else f", all spelled {Q}{next(iter(spell))}{Q}") + ".")
    c.guide_note(ANALYSIS, r"ignore english letter case")
    return True


def pt_screen(c) -> bool:
    if not c.dcc or not has(c.text, r"poor-and-tall|poor and tall"):
        return False
    rows = _pt_rows(c)
    n_st = sum(not blank(x["Street"]) for x in rows)
    tag = c.ev(DCC, _pt_locator(c), f"{len(rows)} records meet the Poor-and-tall screen")
    c.R.fact(f"Poor-and-tall screening rule (Condition {Q}{c.rules['poor']}{Q}, Height in "
             f"{', '.join(c.rules['tall'])}, Species not {Q}{c.rules['spl']}{Q}): {len(rows)} DCC records qualify "
             f"[{tag}]. Of these, {n_st} have nonblank Street text and {len(rows) - n_st} have null/blank Street.")
    if c.sid[COSTS] and (c.S.has(COSTS) or has(c.text, r"credit|cost")):
        allocate(c, rows)
    elif not (has(c.text, r"street") and has(c.text, r"which|most|rank|largest|top|win")):
        c.R.answer(f"{n_(len(rows))} DCC records meet the Poor-and-tall screening rule (Condition {Q}{c.rules['poor']}"
                   f"{Q}, Height {', '.join(c.rules['tall'][:-1])} or {c.rules['tall'][-1]}, excluding Species {Q}{c.rules['spl']}{Q}).")
        if has(c.text, r"street"):
            c.ev(DCC, _pt_locator(c) + " AND Street non-null and non-empty after trimming spaces",
                 f"{n_st} records ({len(rows) - n_st} null or blank)")
            c.R.answer(f"All {n_(n_st)} of those records have nonblank Street text." if n_st == len(rows) else
                       f"{n_(n_st)} of those {n_(len(rows))} records have nonblank Street text, and "
                       f"{n_(len(rows) - n_st)} do not.")
    else:
        pt = Counter(street_key(x["Street"]) for x in rows if not blank(x["Street"]))
        allc = Counter(street_key(x["Street"]) for x in c.dcc if not blank(x["Street"]))
        (k1, n1), = pt.most_common(1)
        t1 = c.ev(DCC, f"Poor-and-tall records grouped by normalised Street = {k1}", f"{n1} qualifying records")
        c.R.fact(f"Street with the most Poor-and-tall records (case-insensitive, trimmed): {k1} with {n1} [{t1}]. "
                 "Next: " + "; ".join(f"{s} {n}" for s, n in pt.most_common(6)[1:]) + ".")
        big, nb = allc.most_common(1)[0]
        rank = sorted(pt.values(), reverse=True).index(pt[big]) + 1 if pt[big] else None
        t2 = c.ev(DCC, f"Street normalised = {big}, all records", f"{nb} records, largest overall inventory")
        verdict = "Yes, the same street" if big == k1 else "No: the largest inventory street does not win"
        c.R.fact(f"{verdict}. Largest overall inventory street is {big} with {nb} records in total [{t2}], but it "
                 f"has {pt[big]} Poor-and-tall records (rank {rank}) versus {pt[k1]} for {k1}.")
        top2 = pt.most_common(2)
        if len(top2) < 2 or top2[1][1] < n1:
            c.R.answer(f"{k1} has the most Poor-and-tall screening records, with {n_(n1)} qualifying (Street compared "
                       "after trimming spaces and ignoring letter case).")
            if big == k1:
                c.R.answer(f"Yes, {big} is also the street with the largest overall inventory ({n_(nb)} records).")
            elif rank:
                c.ev(DCC, f"Poor-and-tall records grouped by normalised Street = {big}",
                     f"{pt[big]} qualifying records (rank {rank})")
                c.R.answer(f"No, the street with the largest overall inventory, {big} ({n_(nb)} records), has only "
                           f"{n_(pt[big])} Poor-and-tall records and ranks {ordinal(rank)}.")
    c.guide_note(ANALYSIS, r"organiser-defined inspection screen")
    return True


def allocate(c, rows) -> None:
    costs = {r["street"].strip(): float(r["hypothetical_cost_credits"]) for r in load_costs(c.sid[COSTS])}
    m = re.search(r"(\d[\d,]*(?:\.\d+)?)\s*-?\s*credit", c.text)
    budget = numbers(m.group(1))[0] if m else c.rules["budget"]
    pt = Counter(street_key(x["Street"]) for x in rows if not blank(x["Street"]))
    cov = {s: pt.get(street_key(s), 0) for s in costs}
    tag = c.ev(COSTS, "columns street, hypothetical_cost_credits (all rows)",
               "; ".join(f"{s} {costs[s]:g}" for s in costs))
    c.R.fact("Per costed street (cost in credits [" + tag + "], Poor-and-tall records with that normalised Street): "
             + "; ".join(f"{s}: {costs[s]:g} credits, {cov[s]} records" for s in costs) + ".")
    if budget is None:
        c.R.fact("No credit budget is stated in the question or Analysis.md, so no pair is chosen.")
        return
    pairs = [(cov[a] + cov[b], -(costs[a] + costs[b]), a, b) for a, b in combinations(costs, 2)
             if costs[a] + costs[b] <= budget]
    if not pairs:
        c.R.fact(f"No pair of streets fits within {budget:g} credits.")
        return
    pairs.sort(reverse=True)
    best = pairs[0][0]
    ties = [p for p in pairs if p[0] == best]
    cnt, negc, a, b = ties[0]
    c.R.answer(f"Choose {a} and {b}: their hypothetical costs total {costs[a]:g} + {costs[b]:g} = {-negc:g} credits, "
               f"within the {budget:g}-credit cap, and they cover {cov[a]} + {cov[b]} = {cnt} Poor-and-tall records"
               + (", the maximum of any feasible pair" if len(ties) == 1 else
                  " (tied with " + and_join(f"{x} + {y}" for _, _, x, y in ties[1:]) + ")") + ".")
    c.R.answer("The costs are organiser assumptions, not real council prices.")
    for cnt, negc, a, b in ties:
        t = c.ev(DCC, f"Poor-and-tall records, Street normalised in ({a.upper()}, {b.upper()})",
                 f"{cov[a]} + {cov[b]} = {cnt} records")
        c.R.fact(f"Best pair within the {budget:g}-credit cap: {a} + {b}, total cost {costs[a]:g} + {costs[b]:g} = "
                 f"{-negc:g} credits, covering {cov[a]} + {cov[b]} = {cnt} Poor-and-tall records [{t}].")
    nxt = [p for p in pairs if p[0] < best][:2]
    if nxt:
        c.R.fact("Next-best feasible pairs: " + "; ".join(f"{a} + {b} ({-n:g} credits, {k} records)"
                                                         for k, n, a, b in nxt) + ".")
        k2, n2, a2, b2 = nxt[0]
        c.R.answer(f"The next-best feasible pair is {a2} + {b2}: {-n2:g} credits, covering {k2} Poor-and-tall records.")
    c.guide_note(ANALYSIS, r"six costs are organiser assumptions")
    c.guide_note(ANALYSIS, r"not automatically aliases")


def labels(c) -> bool:
    """Counts for Condition / Age categories named (capitalised) in the question."""
    if not c.dcc or has(c.text, r"suitable planting"):
        return False
    raw = re.sub(r"Poor[- ]and[- ]tall", "", c.raw, flags=re.I)
    found, spans = [], []
    for field in ("Condition", "Age"):
        cats = Counter(x[field] for x in c.dcc if x[field] is not None)
        for lab in sorted(cats, key=lambda s: -len(label_head(s))):
            m = re.search(rf"\b{re.escape(label_head(lab))}\b", raw)
            if m and not any(a <= m.start() < b for a, b in spans):
                spans.append(m.span())
                found.append((m.start(), field, lab, cats[lab]))
    if not found:
        return False
    found.sort()
    n = len(c.dcc)
    for _, field, lab, k in found:
        known = sum(x[field] is not None for x in c.dcc)
        tag = c.ev(DCC, f"{field} = {Q}{lab}{Q}", f"{k} records")
        c.R.fact(f"{field} {Q}{lab}{Q}: {k} records [{tag}] = {fmt(pct(k, n))}% of all {n} DCC rows "
                 f"(denominator: every row); = {fmt(pct(k, known))}% of the {known} rows with a recorded (non-null) "
                 f"{field} (denominator excludes {n - known} null {field} rows).")
    if has(c.text, r"percent|share|%|proportion"):
        for _, field, lab, k in found:
            known = sum(x[field] is not None for x in c.dcc)
            c.ev(DCC, "all records", f"{n} records")
            c.ev(DCC, f"{field} is not null", f"{known} records ({n - known} null)")
            c.R.answer(f"{n_(k)} DCC records have {field} {Q}{lab}{Q}, which is {fmt(pct(k, n))}% of all {n_(n)} DCC "
                       f"rows (denominator: every row).")
            c.R.answer(f"Using only the {n_(known)} rows with a recorded (non-null) {field} as the denominator, the "
                       f"share is {fmt(pct(k, known))}%.")
    else:
        c.R.answer("In the DCC export, " + and_join(f"{n_(k)} records have {field} {Q}{lab}{Q}"
                                                    for _, field, lab, k in found)
                   + (", kept as separate categories." if len(found) > 1 else "."))
    if any(f == "Age" for _, f, _, _ in found):
        if has(c.text, r"average|mean|years"):
            c.R.answer("No, they cannot be averaged into an age in years: the Age field holds descriptive life-stage "
                       "categories (such as " + and_join(f"{Q}{lab}{Q}" for _, f, lab, _ in found if f == "Age")
                       + "), not numbers of years, and the export has no age-in-years field.")
        cats = [k for k, _ in Counter(x["Age"] for x in c.dcc if x["Age"]).most_common()]
        c.R.note("DCC Age is a descriptive life-stage category, not a number of years. Its labels are: "
                 + "; ".join(cats) + ". No age-in-years field exists in the export, so these labels cannot be "
                 "averaged into an age in years (only counted or ordered).")
    return True


def no_height(c) -> bool:
    if not c.dcc or not has(c.text, r"no height|without (a )?height|missing height|height (is )?(null|blank)"):
        return False
    n = len(c.dcc)
    k = sum(x["Height"] is None for x in c.dcc)
    tag = c.ev(DCC, "Height is null", f"{k} of {n} records have no Height value")
    c.R.fact(f"DCC records with no Height value (JSON null): {k} of {n} = {fmt(pct(k, n))}% of all records [{tag}].")
    if re.search(r"\bPoor\b", c.raw):
        p = [x for x in c.dcc if x["Condition"] == c.rules["poor"]]
        kp = sum(x["Height"] is None for x in p)
        t = c.ev(DCC, f"Condition = {Q}{c.rules['poor']}{Q} AND Height is null", f"{kp} records")
        c.R.fact(f"Poor-condition records ({len(p)} in total) with no height band (Height null): {kp} [{t}]. "
                 "They cannot satisfy the tall-height criterion and must not be treated as measured zero heights.")
        c.guide_note(ANALYSIS, r"unknown height does not satisfy")
        c.R.answer(f"{n_(kp)} of the {n_(len(p))} Poor DCC records have no Height band (Height is null).")
        if has(c.text, r"zero|treat"):
            c.R.answer("No, the tall-height screen should not treat them as measured zero-height trees: Analysis.md "
                       "says a record with unknown height does not satisfy a known height-band criterion and is not a "
                       "measured zero, so they are simply excluded from that criterion.")
    else:
        c.R.answer(f"{n_(k)} of the {n_(n)} DCC records have no Height value (null), which is {fmt(pct(k, n))}% of "
                   "all records.")
    return True


def species_prefix(c) -> bool:
    m = re.search(r"starts? with ['\"]?([A-Za-z]+)", c.raw)
    if not c.dcc or not m or not has(c.text, r"species"):
        return False
    g = m.group(1)
    space = has(c.text, r"followed by a space|then a space|plus a space")
    pre = g + " " if space else g
    grp = [x for x in c.dcc if x["Species"] and x["Species"].startswith(pre)]
    poor = sum(x["Condition"] == c.rules["poor"] for x in grp)
    t1 = c.ev(DCC, f"Species starts with {Q}{pre}{Q}", f"{len(grp)} records")
    t2 = c.ev(DCC, f"Species starts with {Q}{pre}{Q} AND Condition = {Q}{c.rules['poor']}{Q}", f"{poor} records")
    c.R.fact(f"Species text starting with {Q}{pre}{Q}: {len(grp)} records [{t1}]; Poor condition: {poor} [{t2}]; "
             f"Poor share within the group = {poor}/{len(grp)} = {fmt(pct(poor, len(grp)))}%.")
    if grp:
        c.R.answer(f"{n_(len(grp))} DCC records have Species text starting with {Q}{pre}{Q}; {n_(poor)} of them have "
                   f"Condition {Q}{c.rules['poor']}{Q}, which is {fmt(pct(poor, len(grp)))}% of that group.")
    sub = Counter(x["Species"] for x in grp)
    c.R.note(f"The group spans {len(sub)} distinct Species labels (largest: "
             + "; ".join(f"{s} {k}" for s, k in sub.most_common(3)) + ").")
    return True


def lower_edge(c) -> bool:
    if not c.dcc or not has(c.text, r"lower[- ]edge|band.{0,20}mean|mean.{0,30}band"):
        return False
    bands = c.rules["bands"]
    cnt = Counter(x["Height"] for x in c.dcc if x["Height"] in bands)
    n = sum(cnt.values())
    m = mean(bands[x["Height"]] for x in c.dcc if x["Height"] in bands)
    tag = c.ev(DCC, "Height (non-null bands)", f"{n} records with a band; lower-edge mean {fmt(m)} m")
    c.R.fact(f"Records with a supplied Height band: {n} (null Height excluded: "
             f"{sum(x['Height'] is None for x in c.dcc)}). Lower-edge mean = {fmt(m)} m ({m:.4f}) [{tag}], using "
             + "; ".join(f"{b} -> {bands[b]:g} m ({cnt[b]})" for b in bands) + ".")
    top = max(bands, key=bands.get)
    c.R.fact(f"No finite upper bound: the top band {Q}{top}{Q} ({cnt[top]} records) is open-ended, so an "
             "upper-edge mean cannot be computed; bands give only a range per record, so no exact observed mean.")
    c.guide_note(ANALYSIS, r"conservative band-bound")
    c.R.answer(f"{n_(n)} DCC records have a supplied Height band and can be used (the {n_(len(c.dcc) - n)} without "
               f"one are excluded), and the mean of their band lower edges is {fmt(m)} m.")
    if has(c.text, r"upper|exact|observed"):
        c.R.answer(f"No, the same bands cannot give a finite upper bound, because the top band {Q}{top}{Q} is "
                   "open-ended, and they cannot give an exact observed mean, because each band is only an interval; "
                   "the lower-edge figure is a conservative band-bound value.")
    return True


def crown(c) -> bool:
    if not c.dcc or not has(c.text, r"crown|canopy"):
        return False
    m = re.search(r"(\d+(?:\.\d+)?)\s*(?:-|to)\s*(\d+(?:\.\d+)?)\s*m", c.text)
    if not m:
        return False
    lo, hi = float(m.group(1)), float(m.group(2))
    lab = next((s for s in {x["Spread"] for x in c.dcc if x["Spread"]}
                if [float(v) for v in re.findall(r"\d+(?:\.\d+)?", s)] == [lo, hi]), None)
    k = sum(x["Spread"] == lab for x in c.dcc) if lab else 0
    a1, a2 = math.pi * (lo / 2) ** 2, math.pi * (hi / 2) ** 2
    tag = c.ev(DCC, f"Spread = {Q}{lab}{Q}", f"{k} records")
    c.R.fact(f"Circle area = pi x (diameter/2)^2: diameter {lo:g} m -> {fmt(a1)} m²; diameter {hi:g} m -> "
             f"{fmt(a2)} m². Assumed crown area range {fmt(a1)} to {fmt(a2)} m² per tree.")
    c.R.fact(f"Records with Spread {Q}{lab}{Q}: {k} [{tag}].")
    c.R.fact("Summing such circles would not give measured canopy cover: it is an assumed geometry from a band, "
             "overlapping crowns would double count, and the export holds no crown polygons or coordinates.")
    c.guide_note(ANALYSIS, r"circular-crown exercise")
    if lab:
        c.R.answer(f"Assuming a circular crown with a diameter of {lo:g} to {hi:g} m, the crown area ranges from "
                   f"{fmt(a1)} m² to {fmt(a2)} m² (pi x radius²), and {n_(k)} DCC records carry the Spread band "
                   f"{Q}{lab}{Q}.")
        if has(c.text, r"canopy cover|measured"):
            c.R.answer("No, adding those circles would not give measured canopy cover: the circle is an assumption "
                       "applied to a diameter interval, not observed canopy geometry, and the export has no crown "
                       "outlines or positions to account for overlap.")
    return True


def schema(c) -> bool:
    hit = False
    if c.dcc and has(c.text, r"x/y|latitude|longitude|coordinat|easting|northing"):
        fields = list(c.dcc[0].keys())
        geo = [f for f in fields if re.search(r"^(x|y|lat|lon|lng|easting|northing|geom)", f, re.I)]
        tag = c.ev(DCC, "record keys (all records)", "fields: " + ", ".join(fields))
        c.R.fact(f"{'No' if not geo else 'Yes'}: the supplied DCC export has fields {', '.join(fields)} [{tag}]; "
                 f"{'no X/Y or latitude/longitude columns' if not geo else 'coordinate fields ' + ', '.join(geo)}.")
        md = c.meta(DCC_META)
        if md and c.S.has(DCC_META):
            fm = sorted({r.get("format") for r in md.get("resources", [])})
            t = c.ev(DCC_META, "result['Spatial Projection'] and result.resources[].format",
                     f"projection {md.get('Spatial Projection')}; formats {', '.join(fm)}")
            c.R.note(f"DCC_metadata.json lists Spatial Projection {md.get('Spatial Projection')} and resource formats "
                     f"{', '.join(fm)} [{t}]; that describes the portal's other resources, not columns in this "
                     "tabular export.")
        c.guide_note(GUIDE, r"no coordinates")
        if not geo:
            c.R.answer("No, the supplied DCC tabular export has no X/Y or latitude/longitude columns; its fields are "
                       + and_join(f for f in fields if f != "_id") + ".")
        hit = True
    if c.dcc and has(c.text, r"street") and has(c.text, r"null|no street|missing street|(?<!non)blank street"):
        k = sum(x["Street"] is None for x in c.dcc)
        kb = sum(blank(x["Street"]) for x in c.dcc)
        tag = c.ev(DCC, "Street is null", f"{k} records")
        c.R.fact(f"Records with Street null: {k} of {len(c.dcc)} [{tag}] (null or blank after trimming: {kb}).")
        c.R.answer(f"{n_(k)} of the {n_(len(c.dcc))} DCC records have Street recorded as null.")
        hit = True
    return hit


def spl(c) -> bool:
    if not c.dcc or not has(c.text, r"suitable planting"):
        return False
    lab = c.rules["spl"]
    rows = [x for x in c.dcc if x["Species"] == lab]
    cond = Counter(x["Condition"] for x in rows)
    tag = c.ev(DCC, f"Species = {Q}{lab}{Q}", f"{len(rows)} records")
    c.R.fact(f"Rows with Species {Q}{lab}{Q}: {len(rows)} [{tag}]. Their Condition values: "
             + "; ".join(f"{'null' if k is None else k}: {v}" for k, v in cond.most_common()) + ".")
    fair = [k for k in cond if k and k.startswith("Fair")]
    if fair:
        t = c.ev(DCC, f"Species = {Q}{lab}{Q} AND Condition = {Q}{fair[0]}{Q}", f"{cond[fair[0]]} records")
        c.R.fact(f"Yes, {cond[fair[0]]} of them carry Condition {Q}{fair[0]}{Q} [{t}]. That does not make them "
                 "confirmed existing trees: the Species label itself records a planting location, so the record "
                 "is contradictory/ambiguous and needs checking, not counting as a tree.")
    c.guide_note(ANALYSIS, r"excludes Species exactly")
    c.R.answer(f"{n_(len(rows))} DCC rows have Species {Q}{lab}{Q}.")
    if has(c.text, r"\bfair\b"):
        if fair:
            c.R.answer(f"Yes, {n_(cond[fair[0]])} of them also have Condition {Q}{fair[0]}{Q}.")
            c.R.answer("No, that would not make them confirmed existing trees: the Species value records a suitable "
                       "planting location rather than a tree, so the condition entry conflicts with the label and "
                       "needs checking instead of being counted as a tree.")
        else:
            c.R.answer("No, none of them has a Fair condition.")
    return True


def ids(c) -> bool:
    if not c.dcc:
        return False
    tokens = [t for t in re.findall(r"[0-9A-Z][0-9A-Z.+\-E]{2,}", c.raw)]
    idc = Counter(x["ID"] for x in c.dcc)
    lit = [t for t in tokens if t in idc and idc[t] > 1]
    if not (lit or has(c.text, r"\bid\b.*(distinct|dedup|duplicate|more than once)|dedup")):
        return False
    n = len(c.dcc)
    dup = {k: v for k, v in idc.items() if v > 1}
    if has(c.text, r"distinct|dedup|more than once|duplicate"):
        tag = c.ev(DCC, "ID (all records)", f"{n} rows, {len(idc)} distinct IDs, {len(dup)} repeated")
        c.R.fact(f"DCC rows: {n}; distinct ID values: {len(idc)}; ID values occurring more than once: {len(dup)} "
                 f"[{tag}]. An ID-only deduplication (keep one row per ID) would discard {n} - {len(idc)} = "
                 f"{n - len(idc)} rows.")
        c.R.answer(f"The DCC export has {n_(n)} rows and {n_(len(idc))} distinct ID values; {n_(len(dup))} ID values "
                   f"occur more than once, so an ID-only deduplication would discard {n_(n - len(idc))} rows.")
        c.R.fact("Most repeated IDs: " + "; ".join(f"{Q}{k}{Q} x{v}" for k, v in
                                                   sorted(dup.items(), key=lambda kv: -kv[1])[:4]) + ".")
    for t in lit:
        rows = [x for x in c.dcc if x["ID"] == t]
        sts = len({street_key(x["Street"]) for x in rows if not blank(x["Street"])})
        sp = len({x["Species"] for x in rows if x["Species"]})
        bn = len({x["BuildingNumber"] for x in rows if x["BuildingNumber"] is not None})
        bnull = sum(x["BuildingNumber"] is None for x in rows)
        tag = c.ev(DCC, f"ID = {Q}{t}{Q} (exact string)", f"{len(rows)} records; {bn} distinct non-null "
                   f"BuildingNumber values ({bnull} rows null); {sp} distinct Species labels")
        c.R.fact(f"Rows whose ID is exactly the string {Q}{t}{Q}: {len(rows)} [{tag}]. They span {sts} normalised "
                 f"street(s), {bn} non-null BuildingNumber values ({bnull} rows null) and {sp} different Species labels, so they are many distinct "
                 "records, not one tree; the ID is "
                 "a text value (it looks like a spreadsheet scientific-notation rendering), not a usable unique key.")
        c.R.answer(f"{n_(len(rows))} DCC rows have the exact ID string {Q}{t}{Q}.")
        if has(c.text, r"number|zero|one (confirmed )?tree|should") and (bn > 1 or sp > 1):
            c.R.answer(f"No, it should be kept as the literal text, not turned into the number zero, and the rows are "
                       f"not one confirmed tree: they cover {n_(bn)} different BuildingNumber values (the other "
                       f"{n_(bnull)} rows have none) and {n_(sp)} different Species labels, and Analysis.md says to preserve literal IDs.")
    c.guide_note(ANALYSIS, r"preserve literal ids")
    return True


def species_distinct(c) -> bool:
    if not c.dcc or not has(c.text, r"species") or not has(c.text, r"distinct|unique|how many .*labels"):
        return False
    sp = Counter(x["Species"] for x in c.dcc if x["Species"] is not None)
    nn = sum(x["Species"] is None for x in c.dcc)
    tag = c.ev(DCC, "Species (distinct non-null values)", f"{len(sp)} distinct labels; {nn} null")
    c.R.fact(f"DCC distinct non-null Species labels: {len(sp)} [{tag}]; rows with no Species label (null): {nn}.")
    odd = [s for s in sp if re.search(r"\bsp\b\.?|unknown|suitable|shrubbery|vacant|stump|mixed", s, re.I)]
    c.R.answer(f"DCC has {n_(len(sp))} distinct non-null Species labels, and {n_(nn)} rows have no Species label "
               "(null).")
    if odd and has(c.text, r"biolog|species count|necessarily|biodiversity|rank"):
        c.ev(DCC, "Species labels ending in sp or sp. (genus only), or naming Unknown or a non-tree entry",
             f"{len(odd)} labels, e.g. " + "; ".join(sorted(odd, key=lambda s: -sp[s])[:6]))
    if not c.dlr and has(c.text, r"biolog|species count|necessarily") and odd:
        c.R.answer(f"No, that is not necessarily a count of biological species: {n_(len(odd))} of the labels are "
                   "genus-only, unknown or non-tree entries such as "
                   + and_join(f"{Q}{s}{Q}" for s in sorted(odd, key=lambda s: -sp[s])[:3]) + ".")
    c.R.fact(f"Not necessarily biological species: {len(odd)} of the labels are genus-only, unknown or non-tree "
             "entries, e.g. " + "; ".join(sorted(odd, key=lambda s: -sp[s])[:6]) + ".")
    return True


def dates(c) -> bool:
    if not c.dcc or not has(c.text, r"\bdates?\b|november|updated|as of"):
        return False
    fields = list(c.dcc[0].keys())
    df = [f for f in fields if re.search(r"date|time|year|survey|inspect", f, re.I)]
    tag = c.ev(DCC, "record keys (all records)", "no date field: " + ", ".join(fields))
    c.R.fact(f"{'No' if not df else 'Yes'}: DCC record fields are {', '.join(fields)} [{tag}]; "
             f"{'there is no per-record observation, survey or inspection date' if not df else 'date fields ' + ', '.join(df)}.")
    md = c.meta(DCC_META)
    if md:
        res = (md.get("resources") or [{}])[0]
        t = c.ev(DCC_META, "result.issued, result.updated, result.metadata_modified, result['Date Range'], "
                 "result.resources[0].last_modified",
                 f"issued {md.get('issued')}; updated {md.get('updated')}; metadata_modified "
                 f"{md.get('metadata_modified', '')[:10]}; Date Range {md.get('Date Range')}; resources[0] "
                 f"last_modified {res.get('last_modified', '')[:10]}")
        c.R.fact(f"Portal metadata dates: issued {md.get('issued')}, updated {md.get('updated')}, Date Range {md.get('Date Range')}, resource "
                 f"last_modified {res.get('last_modified', '')[:10]}, metadata_modified "
                 f"{md.get('metadata_modified', '')[:10]} [{t}]. These are file/catalogue dates, so they cannot confirm "
                 "any tree's condition at a later date.")
    c.guide_note(GUIDE, r"not per-tree observation dates")
    c.guide_note(ANALYSIS, r"not an asserted current census")
    if not df:
        when = re.search(r"((?:january|february|march|april|may|june|july|august|september|october|november|"
                         r"december)\s+\d{4})", c.raw, re.I)
        c.R.answer("No, the supplied DCC rows have no per-record observation, survey or inspection date, so they "
                   f"cannot confirm any tree's condition {'in ' + when.group(1) if when else 'at a later date'}.")
        if md and has(c.text, r"update|portal|file"):
            c.R.answer(f"No, the portal's dates (issued {md.get('issued')}, updated {md.get('updated')}, resource last modified "
                       f"{res.get('last_modified', '')[:10]}) cannot stand in: SourceGuide.md says metadata resource "
                       "and update dates are not per-tree observation dates.")
    return True


HANDLERS = [streets, pt_screen, no_height, species_prefix, lower_edge, crown, schema, spl, ids,
            species_distinct, dates]
FALLBACK = [labels]  # category counts only when no specific DCC calculator fired
