"""dft_road_casualty calculators over the 2025 collision / vehicle / casualty tables.

Each handler takes the family Ctx (see dft_road_casualty.py) and records facts, notes and evidence.
Code values are found by their data-guide labels, never typed as code meanings.
"""
from __future__ import annotations

import re

import pandas as pd

from ..core import fmt, has, numbers
from . import _dft_road_casualty_data as D


WORDS = {2: "two", 3: "three", 4: "four", 5: "five"}


def pct(a, b) -> str:
    return fmt(a / b * 100, 2) + "%" if b else "n/a"


def code_for(c, field: str, pattern: str, tab: str | None = None):
    """(code, label, guide row) of the first guide entry for field whose label matches pattern."""
    for row, t, f, code, lab, _, _ in D.code_list(c.gp):
        if f == field and (tab is None or t == tab) and lab and re.search(pattern, str(lab).lower()):
            return code, str(lab), row
    return None, None, None


def scope_ids(c):
    """(set of collision ids or None for all GB, scope label, evidence tag)."""
    col = c.df(D.COLLISION)
    if not c.forces:
        return None, "Great Britain (all police forces)", c.ev(D.COLLISION, "all rows (collision_index)",
                                                                f"{len(col):,} collision records, 2025")
    codes = [f[0] for f in c.forces]
    ids = set(col.loc[col.police_force.isin(codes), "collision_index"])
    lab = " + ".join(f"{lab} (police_force {code})" for code, lab, _ in c.forces)
    tag = c.ev(D.COLLISION, "police_force=" + ",".join(map(str, codes)) + " (collision_index)",
               f"{lab}: {len(ids):,} collisions in 2025")
    for code, flab, _ in c.forces:
        c.gev("police_force", code, "collision", f"police_force {code} = {flab}")
    return ids, lab, tag


def _keys(df) -> set:
    return set(zip(df.collision_index, df.vehicle_reference))


# ---------- bus / coach ----------

def bus(c) -> None:
    col, veh, cas = c.df(D.COLLISION), c.df(D.VEHICLE), c.df(D.CASUALTY)
    ids, scope, stag = scope_ids(c)
    code, lab, _ = code_for(c, "vehicle_type", r"^bus or coach", "vehicle")
    gtag = c.gev("vehicle_type", code, "vehicle", f"vehicle_type {code} = {lab}")
    v = veh[veh.vehicle_type == code]
    if ids is not None:
        v = v[v.collision_index.isin(ids)]
    bc = set(v.collision_index)
    multi = int((v.groupby("collision_index").size() > 1).sum())
    vtag = c.ev(D.VEHICLE, f"vehicle_type={code}, joined to collision police_force",
                f"{len(v):,} bus/coach vehicle records in {len(bc):,} collisions")
    ped, _, _ = code_for(c, "casualty_class", r"^pedestrian", "casualty")
    pas, _, _ = code_for(c, "casualty_class", r"^passenger", "casualty")
    c.R.fact(f"{scope}, 2025: {len(bc):,} distinct collisions involved at least one {lab} vehicle "
             f"(vehicle_type {code} [{gtag}]); those collisions contain {len(v):,} bus/coach vehicle records "
             f"({multi} collisions have more than one bus/coach) [{stag}] [{vtag}].")
    in_col = cas[cas.collision_index.isin(bc)]
    vk = _keys(v)
    linked = cas[[k in vk for k in zip(cas.collision_index, cas.vehicle_reference)]]
    ctag = c.ev(D.CASUALTY, "casualty_class, joined on collision_index (+ vehicle_reference for linked)",
                f"pedestrians: {(in_col.casualty_class == ped).sum()} in bus collisions, "
                f"{(linked.casualty_class == ped).sum()} linked to bus vehicles")
    np_col, np_link = int((in_col.casualty_class == ped).sum()), int((linked.casualty_class == ped).sum())
    if has(c.q.question, r"pedestrian|everyone"):
        c.R.fact(f"Pedestrian casualties (casualty_class {ped}): (a) everyone in a collision involving a bus/coach "
                 f"(join on collision_index only) = {np_col:,} of {len(in_col):,} casualties; (b) casualties linked "
                 f"to the bus/coach vehicle record itself (join on collision_index AND vehicle_reference) = "
                 f"{np_link:,} of {len(linked):,}; difference = {np_col - np_link:,} pedestrians [{ctag}].")
        for n in numbers(c.q.question):
            for val, what in ((np_col, "everyone in a collision involving a bus (collision-level count)"),
                              (np_link, "casualties linked to the bus vehicle record (vehicle-level count)")):
                if n == val and n > 31:
                    c.R.fact(f"The figure {int(n):,} in the question matches the pedestrian count for {what}.")
    if not has(c.q.question, r"passenger|linked|associated|route|journey"):
        by_cls = None
    else:
        by_cls = linked.casualty_class.value_counts()
    if by_cls is not None:
        _linked_fact(c, scope, linked, by_cls, pas, ctag)
    no_route = _bus_notes(c, col, veh, ids, code, lab)
    a = area(c)
    yr = int(col.collision_year.mode()[0])
    if has(c.q.question, r"route|per passenger|journey|rank|most dangerous|exposure"):
        if no_route:
            c.R.answer(f"No bus route can be ranked or called the most dangerous per passenger journey from these files: "
                       "the collision, vehicle and casualty tables contain no bus-route identifier and no "
                       "passenger-journey (exposure) data, and the source guide says the data is not an "
                       "exposure-normalised risk ranking or a source of route identities.")
            c.R.answer(f"To rank routes you would need the route of each bus vehicle and the passenger journeys per "
                       f"route; the files only show that {len(bc):,} {a} collisions in {yr} involved {len(v):,} "
                       f"bus or coach vehicle records.")
    elif has(c.q.question, r"pedestrian|everyone"):
        qn = set(numbers(c.q.question))
        lead = (f"The figure {np_col:,} is the collision-level count: " if np_col in qn and np_col != np_link else
                f"The figure {np_link:,} is the vehicle-linked count: " if np_link in qn and np_col != np_link else "")
        c.R.answer(f"{lead}{np_col:,} pedestrian casualties were in {a} collisions involving a bus or coach "
                   f"(casualties joined on collision_index only), while {np_link:,} pedestrian casualties are linked to "
                   f"the bus or coach vehicle record itself (joined on collision_index and vehicle_reference).")
        c.R.answer(f"The difference is {np_col - np_link:,} pedestrians.")
    elif has(c.q.question, r"passenger") and by_cls is not None:
        npas = int(by_cls.get(pas, 0))
        c.R.answer(f"Of the {len(linked):,} casualties associated with {a} bus or coach vehicle records (matched on "
                   f"collision_index and vehicle_reference), {npas:,} were passengers (casualty_class {pas}), which is "
                   f"{pct(npas, len(linked))} of that linked casualty group.")
    else:
        extra = (f", because {multi:,} of those collisions involved more than one bus or coach" if multi else "")
        c.R.answer(f"In {yr}, {len(bc):,} {a} collisions involved at least one bus or coach (vehicle_type {code}, "
                   f"'{lab}'), and those collisions contain {len(v):,} bus or coach vehicle records{extra}.")


def area(c) -> str:
    return " and ".join(lab for _, lab, _ in c.forces) or "Great Britain"


def _linked_fact(c, scope, linked, by_cls, pas, ctag):
    parts = [f"{D.label(c.gp, 'casualty_class', k, 'casualty')} {n:,} ({pct(n, len(linked))})"
             for k, n in by_cls.items()]
    c.R.fact(f"Casualties associated with the {scope} bus/coach vehicle records (casualty.vehicle_reference = "
             f"bus vehicle, same collision_index): {len(linked):,}; by casualty_class: " + "; ".join(parts) +
             f". Passengers (casualty_class {pas}) = {int(by_cls.get(pas, 0)):,} = "
             f"{pct(by_cls.get(pas, 0), len(linked))} of the linked group [{ctag}].")


def _bus_notes(c, col, veh, ids, code, lab):
    mb, mlab, _ = code_for(c, "vehicle_type", r"^minibus", "vehicle")
    if mb is not None:
        nmb = int((veh[veh.collision_index.isin(ids)] if ids is not None else veh).vehicle_type.eq(mb).sum())
        c.R.note(f"Bus/coach here = vehicle_type {code} ({lab}) only; {mlab} (vehicle_type {mb}, {nmb} records in "
                 "scope) is a separate category and is not counted.")
    p = c.amd(r"casualty record, vehicle record and distinct collision")
    if p:
        c.R.note(f"Analysis.md: \"{D.sentence(p[1], r'vehicle_reference together')}\" and "
                 f"\"{D.sentence(p[1], r'different units')}\" [{p[0]}]")
    if has(c.q.question, r"route|per passenger|journey|rank|most dangerous|exposure"):
        route_cols = [x for x in list(col.columns) + list(veh.columns) if re.search(r"route|journey|passenger_k|board", x)]
        no_route = not any(re.search(r"route|passenger_k|board", x) for x in route_cols)
        c.R.facts.insert(0, "Routes cannot be ranked from these files: no bus-route identifier and no passenger-journey "
                 "(exposure) field exists in the collision or vehicle tables (columns matching route/journey: "
                 f"{', '.join(route_cols) or 'none'}; journey_purpose_of_driver is the driver's trip purpose, not a "
                 "route). first_road_number is a road number, not a bus route. Missing: bus route IDs for each "
                 "vehicle and passenger journeys per route (denominator) [" +
                 c.ev(D.VEHICLE, "header row (all columns)", "no route or passenger-journey column") + "].")
        sg = c.srcguide(r"exposure-normalised|route identit")
        if sg:
            c.R.note(f"SourceGuide.md: \"{D.sentence(sg[1], r'exposure')}\" [{sg[0]}]")
        c.R.note("Casualty counts per collision are not a risk rate per passenger journey; ranking would need an "
                 "external route-level exposure source that the supplied files do not contain.")
        return no_route and bool(sg)
    return False


# ---------- e-scooters ----------

def escooter(c) -> None:
    veh, cas = c.df(D.VEHICLE), c.df(D.CASUALTY)
    ids, scope, _ = scope_ids(c)
    vcode, vlab, _ = code_for(c, "escooter_flag", r"vehicle was an e-scooter", "vehicle")
    ccode, clab, _ = code_for(c, "escooter_flag", r"casualty was using an e-scooter", "casualty")
    v = veh if ids is None else veh[veh.collision_index.isin(ids)]
    k = cas if ids is None else cas[cas.collision_index.isin(ids)]
    fv, fc = v[v.escooter_flag == vcode], k[k.escooter_flag == ccode]
    m = re.search(r"casualty_type\s*(?:=|of|code)?\s*(-?\d+)", c.t)
    if not m or has(c.q.question, r"vehicle"):
        _esc_vehicle(c, scope, ids, fv, vcode, vlab)
    cas_side = has(c.q.question, r"casualt|vehicle-record total|automatically") and (not m or has(c.q.question, r"vehicle"))
    if cas_side:
        _esc_casualty(c, scope, ids, fv, fc, vcode, ccode, clab)
    if m:
        _esc_type(c, scope, k, fc, ccode, int(m.group(1)))
    elif not cas_side and vcode is not None:
        c.R.answer(f"{len(fv):,} {area(c)} vehicle records are explicitly flagged as e-scooters (escooter_flag = "
                   f"{vcode}, '{vlab}'), and they belong to {fv.collision_index.nunique():,} distinct collisions.")
    if c.pub_sid:
        s = D.sentence(D.html_text(D.path(c.pub_sid)), r"powered personal transporters")
        c.R.note(f"Publisher.html (Revisions): \"{s}\" [" + c.ev(c.pub_sid, "Revisions, September 2026 entry",
                                                                  "PPT coding improved; e-scooter flag added") + "]")


def _esc_vehicle(c, scope, ids, fv, vcode, vlab):
    gv = c.gev("escooter_flag", vcode, "vehicle", f"vehicle escooter_flag {vcode} = {vlab}")
    vt = ", ".join(f"vehicle_type {t} ({D.label(c.gp, 'vehicle_type', t, 'vehicle')}) {n}"
                   for t, n in fv.vehicle_type.value_counts().items())
    c.R.fact(f"{scope}, vehicle table: {len(fv):,} vehicle records have escooter_flag = {vcode} ('{vlab}' [{gv}]), "
             f"belonging to {fv.collision_index.nunique():,} distinct collisions [" +
             c.ev(D.VEHICLE, f"escooter_flag={vcode}" + ("" if ids is None else ", collision police_force filter"),
                  f"{len(fv)} flagged vehicles, {fv.collision_index.nunique()} collisions") + f"]. Types: {vt}.")


def _esc_casualty(c, scope, ids, fv, fc, vcode, ccode, clab):
    gc = c.gev("escooter_flag", ccode, "casualty", f"casualty escooter_flag {ccode} = {clab}")
    cl = "; ".join(f"{D.label(c.gp, 'casualty_class', x, 'casualty')} {n}"
                   for x, n in fc.casualty_class.value_counts().items())
    both = len(set(zip(fc.collision_index, fc.vehicle_reference)) & _keys(fv))
    c.R.fact(f"{scope}, casualty table: {len(fc):,} casualty records have escooter_flag = {ccode} ('{clab}' "
             f"[{gc}]), across {fc.collision_index.nunique():,} distinct collisions [" +
             c.ev(D.CASUALTY, f"escooter_flag={ccode}" + ("" if ids is None else ", collision police_force filter"),
                  f"{len(fc)} flagged casualties, {fc.collision_index.nunique()} collisions") +
             f"]; by casualty_class: {cl}. Difference from the vehicle-record total: {len(fv) - len(fc):,}; "
             f"{both} flagged casualties link (collision_index + vehicle_reference) to a flagged vehicle.")
    rv, rc = D.decode(c.gp, "escooter_flag", vcode, "vehicle"), D.decode(c.gp, "escooter_flag", ccode, "casualty")
    c.R.note("They need not match: a vehicle record and a casualty record are different units (Analysis.md); the "
             "vehicle flag marks the vehicle as an e-scooter, the casualty flag marks a casualty who was using "
             "one, so an uninjured e-scooter rider has a flagged vehicle but no casualty record, one e-scooter can "
             "carry several casualties, and people hit by an e-scooter are not 'using' it. The flags also start "
             f"at different times: vehicle flag '{rv[0][5] if rv else ''}', casualty flag "
             f"'{rc[0][5] if rc else ''}' (data guide rows {rv[0][0] if rv else '?'}, {rc[0][0] if rc else '?'}).")
    c.R.answer(f"{len(fc):,} {area(c)} casualty records are explicitly e-scooter-flagged (escooter_flag = {ccode}, "
               f"'{clab}'), across {fc.collision_index.nunique():,} distinct collisions, compared with {len(fv):,} "
               f"e-scooter-flagged vehicle records.")
    timing = ""
    if rv and rc and rv[0][5] and rc[0][5] and rv[0][5] != rc[0][5]:
        yv, yc = (re.search(r"\b(?:19|20)\d{2}\b", str(r[0][5])) for r in (rv, rc))
        timing = ("; the two flags were also introduced at different times (the vehicle flag in "
                  f"{yv.group(0)}, the casualty flag in {yc.group(0)})" if yv and yc else
                  f"; the two flags were also introduced at different times ({rv[0][5]} versus {rc[0][5]})")
    c.R.answer("The two totals need not match because a casualty record and a vehicle record are different units: "
               "the vehicle flag marks the vehicle as an e-scooter, while the casualty flag marks an injured person "
               "who was using one, so an uninjured e-scooter rider has no casualty record and one e-scooter can carry "
               f"several casualties{timing}.")


def _esc_type(c, scope, k, fc, ccode, ct):
    rows = D.decode(c.gp, "casualty_type", ct, "casualty")
    sel = k[k.casualty_type == ct]
    labs = "; ".join(f"row {r[0]}: '{r[4]}' ({r[5]})" for r in rows) or "no entry"
    tag = c.ev(D.CASUALTY, f"casualty_type={ct}", f"{len(sel):,} casualty rows with casualty_type {ct}")
    gt = c.ev(c.guide_sid, f"sheet {rows[0][6]}, rows {', '.join(str(r[0]) for r in rows)}" if rows else "code list",
              f"casualty_type {ct}: {len(rows)} labels in the codebook")
    c.R.fact(f"Filtering {scope} casualties to casualty_type = {ct} selects {len(sel):,} rows [{tag}]; of these "
             f"{int((sel.escooter_flag == ccode).sum())} have the casualty e-scooter flag set.")
    c.R.fact(f"The data guide gives casualty_type {ct} {len(rows)} different labels [{gt}]: {labs}. "
             + ("The codebook is therefore specification-dependent and does not justify labelling the rows "
                "an e-scooter total." if len(rows) > 1 else ""))
    flagged_types = fc.casualty_type.value_counts()
    c.R.fact("Casualties with the e-scooter flag set carry casualty_type " + ", ".join(
        f"{t} ({D.label(c.gp, 'casualty_type', t, 'casualty')}; vehicle_type {t} in the vehicle list = "
        f"{D.label(c.gp, 'vehicle_type', t, 'vehicle')}) {n:,}" for t, n in flagged_types.items()) +
        f"; total e-scooter-flagged casualties in scope = {len(fc):,} [" +
        c.ev(D.CASUALTY, f"escooter_flag={ccode}", f"{len(fc):,} flagged casualties") + "].")
    p = c.amd(r"specification-dependent")
    if p:
        c.R.note(f"Analysis.md: \"{D.sentence(p[1], r'specification-dependent')}\" [{p[0]}]")
    nflag = int((sel.escooter_flag == ccode).sum())
    if not rows or any("scooter" in str(r[4]).lower() for r in rows):
        return
    c.R.answer(f"Filtering all {area(c)} casualties to casualty_type {ct} selects {len(sel):,} rows.")
    if len(rows) > 1:
        why = (f"No, the supplied codebook does not justify calling that an e-scooter total: the data guide gives "
               f"casualty_type {ct} {WORDS.get(len(rows), len(rows))} specification-dependent labels (" +
               "; ".join(f"'{r[4]}', {r[5]}" for r in rows) + ")" +
               (", and the analysis conventions say such entries must not be silently collapsed" if p else ""))
    else:
        why = f"No, the data guide labels casualty_type {ct} as '{rows[0][4]}', not as e-scooters"
    types = ", ".join(str(t) for t in flagged_types.index)
    c.R.answer(why + ".")
    if types:
        c.R.answer(f"{'None' if nflag == 0 else nflag} of the {len(sel):,} rows carr{'ies' if nflag == 1 else 'y'} the "
                   f"casualty e-scooter flag, whereas the {len(fc):,} e-scooter-flagged casualties are coded "
                   f"casualty_type {types}.")


# ---------- severity adjustment ----------

def severity(c) -> None:
    cas = D.casualty_with_collision(c.path(D.CASUALTY), c.path(D.COLLISION))
    adj = next(x for x in cas.columns if re.search(r"casualty_adjusted.*serious", x))
    ibc = next(x for x in cas.columns if re.search(r"casualty_injury_based", x))
    fat, _, _ = code_for(c, "casualty_severity", r"^fatal", "casualty")
    ser, _, _ = code_for(c, "casualty_severity", r"^serious", "casualty")
    ibrs, iblab, _ = code_for(c, "casualty_injury_based", r"injury code", "casualty")
    c.gev("casualty_severity", None, "casualty", f"casualty_severity {fat} = Fatal, {ser} = Serious")
    groups = [(code, lab) for code, lab, _ in c.forces] or [(None, "Great Britain")]
    shares, res = [], []
    for code, lab in groups:
        x = cas if code is None else cas[cas.police_force == code]
        rec, nfat = int((x.casualty_severity == ser).sum()), int((x.casualty_severity == fat).sum())
        a = float(x.loc[x.casualty_severity != fat, adj].sum())
        nib = int((x[ibc] == ibrs).sum())
        shares.append((nib / len(x) * 100, lab))
        fzero = bool((x.loc[x.casualty_severity == fat, adj].fillna(0) == 0).all())
        res.append(dict(lab=lab, n=len(x), rec=rec, fat=nfat, a=a, nib=nib, fzero=fzero))
        tag = c.ev(D.CASUALTY, f"{'all rows' if code is None else f'police_force={code} (via collision_index)'}: "
                   f"casualty_severity, {adj}, {ibc}",
                   f"{lab}: recorded serious {rec}, adjusted {fmt(a)}, fatal {nfat}, IBRS {nib}/{len(x)}")
        sign = "+" if a - rec >= 0 else "-"
        c.R.fact(f"{lab} ({len(x):,} casualty records, 2025): recorded serious casualties (casualty_severity {ser}) = "
                 f"{rec:,}; severity-adjusted serious total = sum of {adj} over the {len(x) - nfat:,} non-fatal "
                 f"casualties = {fmt(a)} (unrounded {a:.5f}); signed change adjusted minus recorded = "
                 f"{sign}{fmt(abs(a - rec))} ({'adjustment increases' if a > rec else 'adjustment decreases'} the "
                 f"serious total) [{tag}].")
        if has(c.q.question, r"fatal"):
            fz = x.loc[x.casualty_severity == fat, adj]
            c.R.fact(f"{lab}: recorded fatal casualties (casualty_severity {fat}) = {nfat}; adjusted serious + "
                     f"recorded fatalities = {fmt(a)} + {nfat} = {fmt(a + nfat)}. The {len(fz)} fatal rows all have "
                     f"{adj} = {fmt(fz.max() if len(fz) else 0)}: zero because fatal casualties are not given an "
                     f"adjustment probability, not because there were no fatalities [{tag}].")
        c.R.fact(f"{lab}: {nib:,} of {len(x):,} casualty records have {ibc} = {ibrs} ('{iblab}') = "
                 f"{pct(nib, len(x))} injury-based (IBRS); {len(x) - nib:,} = {pct(len(x) - nib, len(x))} recorded on "
                 f"the non-injury-based (severity) system [{tag}].")
    if len(shares) > 1:
        lo = min(shares)
        c.R.fact(f"Lowest IBRS share: {lo[1]} ({fmt(lo[0])}%), so per the guidance its adjusted estimate carries the "
                 "greater reporting-system uncertainty (" + ", ".join(f"{l} {fmt(s)}%" for s, l in shares) + ").")
    for pat, why in ((r"as if all forces", "definition"), (r"fatal casualties and collisions are excluded", "fatal"),
                     (r"greater uncertainty applies", "uncertainty"), (r"more reliable", "reliable"),
                     (r"alongside the \d{4} annual report", "context"),
                     (r"upgrade the adjusted figures to official", "status")):
        if why in ("context", "status") and not has(c.q.question, r"describe|interpret|call|official"):
            continue
        p = c.tev(D.SEVERITY_TXT, pat, f"severity guidance: {why}")
        if p:
            c.R.note(f"Severity adjustment guidance: \"{D.sentence(p[1], pat)}\" [{p[0]}]")
    c.R.note("Describe the adjusted figure as a modelled estimate (sum of record-level probabilities of being serious "
             "as if every force used injury-based reporting), not a count of recorded serious casualties.")
    p = c.amd(r"adjusted serious totals")
    if p:
        c.R.note(f"Analysis.md: \"{D.sentence(p[1], r'do not round')}\" [{p[0]}]")
    _severity_answer(c, res)


def _signed(x) -> str:
    return ("+" if x >= 0 else "-") + fmt(abs(x))


def _severity_answer(c, res) -> None:
    q = c.q.question
    if not res or any(r["n"] == 0 for r in res):
        return
    if has(q, r"fatal"):
        for r in res:
            c.R.answer(f"For {r['lab']}, use {fmt(r['a'] + r['fat'])}: the severity-adjusted serious total of "
                       f"{fmt(r['a'])} (sum of the non-fatal casualties' serious-adjustment probabilities) plus "
                       f"{r['fat']:,} recorded fatal casualties.")
        if has(q, r"zero|no fatalit") and all(r["fzero"] for r in res):
            c.R.answer("No, the zero serious-adjustment values on the fatal rows do not mean there were no "
                       "fatalities: the severity adjustment guidance says fatal casualties are excluded because they "
                       "are not given an adjustment probability.")
        return
    if has(q, r"injury-based|ibrs|uncertain|reliab"):
        c.R.answer("; ".join(f"{'In' if i == 0 else 'in'} {r['lab']}, {pct(r['nib'], r['n'])} of casualty records "
                             f"({r['nib']:,} of {r['n']:,}) used injury-based reporting"
                             for i, r in enumerate(res)) + ".")
        if len(res) > 1:
            lo = min(res, key=lambda r: r["nib"] / r["n"])
            hi = max(res, key=lambda r: r["nib"] / r["n"])
            if lo is not hi and lo["nib"] / lo["n"] != hi["nib"] / hi["n"]:
                c.R.answer(f"Based on the guidance, the {lo['lab']} adjusted estimate has the greater "
                           "reporting-system uncertainty, because a smaller share of its casualties was recorded on "
                           "the injury-based system and estimates with a larger IBRS share are more reliable.")
        return
    asks_inc, asks_dec = has(q, r"\bincrease"), has(q, r"\bdecrease|\breduce|\blower")
    for i, r in enumerate(res):
        d = r["a"] - r["rec"]
        if (asks_inc or asks_dec) and i == 0 and d != 0:
            yes = (d > 0) if asks_inc else (d < 0)
            verb = "increases" if d > 0 else "decreases"
            c.R.answer(f"{'Yes' if yes else 'No'}, severity adjustment {verb} the {r['lab']} serious-casualty total.")
        c.R.answer(f"For {r['lab']}, the recorded serious-casualty count is {r['rec']:,}, the severity-adjusted "
                   f"serious total is {fmt(r['a'])}, and the signed change (adjusted minus recorded) is {_signed(d)}.")
    if has(q, r"describe|interpret|call|mean"):
        c.R.answer("The adjusted number should be described as a modelled estimate of serious casualties, the sum of "
                   "record-level probabilities of being serious as if all police forces used injury-based reporting, "
                   "not as a recorded count of serious casualties.")
        _guidance_caveat(c, res)


def _guidance_caveat(c, res) -> None:
    """One sentence from the severity guidance: NIBRS uncertainty plus the publication context/status."""
    sid = c.sids.get(D.SEVERITY_TXT)
    text = " ".join(D.paragraphs(D.path(sid))) if sid else ""
    if not re.search(r"greater uncertainty applies to totals according to the proportion", text.lower()):
        return
    shares = "; ".join(f"{pct(r['n'] - r['nib'], r['n'])} of {r['lab']}'s casualty records" for r in res)
    out = ("The guidance adds that uncertainty is greater the larger the share of casualties assessed on the "
           f"non-injury-based system (NIBRS), which is {shares}")
    yr = re.search(r"alongside the (\d{4}) annual report", text)
    if yr:
        out += f"; the record-level adjustment data were published alongside the {yr.group(1)} annual report"
        if re.search(r"upgrade the adjusted figures to official statistics", text):
            out += ", and the Department is aiming to upgrade the adjusted figures to official statistics"
    c.R.answer(out + ".")
