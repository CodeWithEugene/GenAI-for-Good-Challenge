"""dft_road_casualty: ages / child time windows, calendar and clock checks, single-record lookups."""
from __future__ import annotations

import re
from datetime import date

import pandas as pd

from ..core import fmt, has, norm
from . import _dft_road_casualty_data as D
from ._dft_road_casualty_tables import area, code_for, pct, scope_ids

DAYS = ["monday", "tuesday", "wednesday", "thursday", "friday", "saturday", "sunday"]
MONTHS = ["january", "february", "march", "april", "may", "june", "july", "august", "september", "october",
          "november", "december"]


def _in_windows(times: pd.Series, windows) -> pd.Series:
    ok = pd.Series(False, index=times.index)
    for a, b in windows:
        ok |= times.notna() & (times >= a) & (times < b)  # HH:MM strings compare correctly
    return ok


# ---------- ages and the child time-window screen ----------

def child(c) -> None:
    cas = D.casualty_with_collision(c.path(D.CASUALTY), c.path(D.COLLISION))
    ids, scope, _ = scope_ids(c)
    x = cas if ids is None else cas[cas.collision_index.isin(ids)]
    an = D.analysis_windows("\n".join(D.md_paragraphs(D.path(c.analysis_sid))) if c.analysis_sid else "")
    m = re.search(r"under[- ]?(\d+)", c.t)
    lo, hi = (0, int(m.group(1)) - 1) if m else (an["ages"] or (0, 15))
    miss, mlab, mrow = code_for(c, "age_of_casualty", r"missing", "casualty")
    age = x.age_of_casualty
    kid = x[(age >= lo) & (age <= hi)]
    known = int((age != miss).sum())
    gt = c.gev("age_of_casualty", miss, "casualty", f"age_of_casualty {miss} = {mlab}")
    tag = c.ev(D.CASUALTY, "age_of_casualty, joined to collision police_force via collision_index",
               f"{scope}: {len(kid)} aged {lo}-{hi}, {int((age == miss).sum())} age {miss}, {int((age == 0).sum())} age 0")
    c.R.fact(f"{scope}, 2025 casualty records: {len(x):,} in total; aged {lo}-{hi} (under {hi + 1}, age 0 "
             f"included) = {len(kid):,}; age missing (age_of_casualty = {miss}, '{mlab}' [{gt}]) = "
             f"{int((age == miss).sum()):,}; age recorded as 0 = {int((age == 0).sum()):,} (valid infant ages, "
             f"counted in the under-{hi + 1} total) [{tag}].")
    if has(c.q.question, r"percent|share|proportion|%|denominator"):
        c.R.fact(f"Share under {hi + 1}: {len(kid):,} / {len(x):,} all casualties = {pct(len(kid), len(x))}; "
                 f"{len(kid):,} / {known:,} casualties with a known age (excluding age {miss}) = "
                 f"{pct(len(kid), known)} [{tag}].")
    p = c.amd(r"missing/out of range")
    if p:
        c.R.note(f"Analysis.md: \"{D.sentence(p[1], r'missing/out of range')}\" \"{D.sentence(p[1], r'keep age')}\" "
                 f"[{p[0]}]")
    nmiss, nzero, a = int((age == miss).sum()), int((age == 0).sum()), area(c)
    yr = int(x.collision_year.mode()[0]) if len(x) else None
    if not has(c.q.question, r"window|weekday|school|time"):
        if miss is None or yr is None:
            return
        if has(c.q.question, r"percent|share|proportion|%|denominator"):
            c.R.answer(f"{pct(len(kid), len(x))} of all {len(x):,} {a} casualties in {yr} were under {hi + 1} "
                       f"({len(kid):,} of {len(x):,}), and {pct(len(kid), known)} of the {known:,} casualties with a "
                       f"known age ({len(kid):,} of {known:,}, excluding the {nmiss:,} with age missing).")
        else:
            c.R.answer(f"In {yr}, {len(kid):,} {a} casualties were under {hi + 1} (recorded ages {lo} to {hi}).")
            c.R.answer(f"{nmiss:,} casualties have age missing (age_of_casualty = {miss}, '{mlab}'), and {nzero:,} "
                       f"are recorded as age 0, which are valid infant ages included in the under-{hi + 1} count rather "
                       "than treated as missing.")
        return
    d0, d1 = an["days"] or (0, 4)
    win = an["windows"]
    wk = kid[kid["_date"].dt.dayofweek.between(d0, d1)]
    g = wk[_in_windows(wk.time, win)]
    wtxt = " or ".join(f"{a} inclusive to {b} exclusive" for a, b in win)
    gtag = c.ev(D.COLLISION, "date, time (collision_index of the casualties)",
                f"{len(g)} casualties aged {lo}-{hi} in {DAYS[d0].title()}-{DAYS[d1].title()} windows")
    c.R.fact(f"Methods-note time-window screen ({DAYS[d0].title()}-{DAYS[d1].title()} by collision calendar date; "
             f"{wtxt}; casualty age {lo}-{hi}): {len(g):,} {scope} casualties in "
             f"{g.collision_index.nunique():,} distinct collisions [{gtag}].")
    if has(c.q.question, r"pedestrian|walking|school"):
        ped, plab, _ = code_for(c, "casualty_class", r"^pedestrian", "casualty")
        n = int((g.casualty_class == ped).sum())
        c.R.fact(f"Of those {len(g):,} window casualties, {n:,} were pedestrians (casualty_class {ped}, '{plab}') = "
                 f"{pct(n, len(g))}; the other {len(g) - n:,} were drivers/riders or passengers [" +
                 c.ev(D.CASUALTY, "casualty_class (window group)", f"{n} of {len(g)} pedestrians") + "].")
        jp = [f for f in D.guide_fields(c.gp, "casualty") if "journey" in f]
        c.R.note("Not accurate to call them all walking to or from school: the casualty table has no journey-purpose "
                 f"field (casualty fields with 'journey': {', '.join(jp) or 'none'}), and only some are pedestrians.")
    p = c.amd(r"time-window screen")
    if p:
        c.R.note(f"Analysis.md: \"{D.sentence(p[1], r'not a verified')}\" [{p[0]}]")
    if not (win and an["days"] and an["ages"]):
        return  # methods note not parsed: leave the answer to the model
    wplain = " or ".join(f"{s} to {e}" for s, e in win)
    if has(c.q.question, r"pedestrian|walking|school"):
        n = int((g.casualty_class == ped).sum())
        c.R.answer(f"Of the {len(g):,} {a} under-{hi + 1} casualties in the weekday time windows, {n:,} were "
                   f"pedestrians, which is {pct(n, len(g))}.")
        if p and has(c.q.question, r"school"):
            nojp = "" if jp else " the casualty data has no journey-purpose field,"
            c.R.answer("No, it is not accurate to describe them all as walking to or from school: the methods note "
                       "defines the windows as an analytical screen, not a verified school-journey or term-time "
                       f"population,{nojp} and {len(g) - n:,} of them were not pedestrians.")
    else:
        c.R.answer(f"Using the methods-note windows ({DAYS[d0].title()} to {DAYS[d1].title()}, {wplain} by collision "
                   f"date and clock time, start inclusive and end exclusive), {len(g):,} {a} casualties aged under "
                   f"{hi + 1} fall in those windows, involving {g.collision_index.nunique():,} separate collisions.")


# ---------- calendar and clock ----------

def _dates_in(text: str) -> list[tuple[str, date]]:
    t, out = norm(text), []
    for m in re.finditer(r"\b(\d{1,2})/(\d{1,2})/(\d{4})\b", t):
        out.append((m.group(0), date(int(m.group(3)), int(m.group(2)), int(m.group(1)))))  # DD/MM/YYYY
    for m in re.finditer(r"\b(\d{1,2})\s*(" + "|".join(MONTHS) + r")\s*(\d{4})\b", t):
        out.append((m.group(0), date(int(m.group(3)), MONTHS.index(m.group(2)) + 1, int(m.group(1)))))
    return out


def calendar(c) -> None:
    col = c.df(D.COLLISION)
    ids, scope, stag = scope_ids(c)
    x = col if ids is None else col[col.collision_index.isin(ids)]
    did = False
    dg = D.decode(c.gp, "date", tab="collision")
    gdate = c.ev(c.guide_sid, f"sheet {dg[0][6]}, row {dg[0][0]} (collision date)", f"date format {dg[0][3]}") if dg else ""
    found, a = [], area(c)
    for raw, d in _dates_in(c.q.question):
        sel = x[x["_date"] == pd.Timestamp(d)]
        found.append((raw, d, len(sel)))
        c.R.fact(f"'{raw}' read as day/month/year = {d.strftime('%A %d %B %Y').replace(' 0', ' ')}: {len(sel):,} "
                 f"{scope} collisions recorded on that date [{gdate}] [" +
                 c.ev(D.COLLISION, f"date={d.strftime('%d/%m/%Y')}" + ("" if ids is None else ", police_force filter"),
                      f"{len(sel)} collisions") + "].")
        if has(c.q.question, r"utc|clock|gmt|bst|time ?zone|subtract"):
            t = sel.time.dropna().sort_values()
            bands = [(a, b, int(((t >= a) & (t < b)).sum())) for a, b in (("00:00", "01:00"), ("01:00", "02:00"),
                                                                          ("02:00", "24:00"))]
            c.R.fact(f"Recorded times on {d.strftime('%d/%m/%Y')}: earliest {t.iloc[0] if len(t) else '-'}, latest "
                     f"{t.iloc[-1] if len(t) else '-'}; " + ", ".join(f"{a}-{b}: {n}" for a, b, n in bands) +
                     f"; {int(sel.time.isna().sum())} without a time.")
            tg = D.decode(c.gp, "time", tab="collision")
            if tg:
                c.R.note(f"Data guide: time is recorded as '{tg[0][3]}' ({tg[0][5] or 'no note'}) with no time-zone or "
                         "UTC-offset field [" + c.ev(c.guide_sid, f"sheet {tg[0][6]}, row {tg[0][0]} (collision time)",
                                                     "time format (HH:MM), no zone") + "].")
            c.R.fact("Verdict: no, every recorded time cannot simply be shifted by one hour; the file gives local "
                     "clock times only, and a time-zone policy must be established before any UTC conversion.")
        did = True
    _date_answer(c, found, a)
    day = re.search(r"\b(" + "|".join(DAYS) + r")s?\b", c.t)
    times = re.findall(r"\b(\d{1,2}:\d{2})\b", c.q.question)
    if day and len(times) >= 2 and not _dates_in(c.q.question):
        di = DAYS.index(day.group(1))
        t0, t1 = (t.zfill(5) for t in times[:2])
        cal = x[(x["_date"].dt.dayofweek == di) & _in_windows(x.time, [(t0, t1)])]
        dcode, dlab, _ = code_for(c, "day_of_week", "^" + DAYS[di], "collision")
        bycode = x[(x.day_of_week == dcode) & _in_windows(x.time, [(t0, t1)])]
        c.R.fact(f"{scope}: {len(cal):,} collisions dated {DAYS[di].title()} (calendar date) with time {t0} inclusive "
                 f"to {t1} exclusive [" + c.ev(D.COLLISION, f"date, time, day_of_week={dcode}" +
                                                ("" if ids is None else ", police_force filter"),
                                                f"{len(cal)} {DAYS[di].title()} {t0}-{t1} collisions") +
                 f"]; using the day_of_week code ({dcode} = {dlab}) gives {len(bycode):,} "
                 f"({'same' if len(bycode) == len(cal) else 'different'}).")
        p = c.amd(r"sunday-midnight")
        if p:
            c.R.note(f"Analysis.md: \"{D.sentence(p[1], r'sunday-midnight')}\" So they stay on {DAYS[di].title()}; "
                     f"do not move them to the previous day [{p[0]}].")
        c.R.answer(f"{len(cal):,} {a} collisions are dated {DAYS[di].title()} (by calendar date) with a recorded time "
                   f"from {t0} inclusive to {t1} exclusive.")
        prev = DAYS[(di - 1) % 7].title()
        if p and has(c.q.question, r"move|shift|reassign|" + prev.lower()):
            c.R.answer(f"No, they should not be moved into {prev}: the analysis conventions say these questions use "
                       f"the recorded calendar date, not a renamed {prev}-night shift, so they stay on "
                       f"{DAYS[di].title()}.")
        did = True
    if has(c.q.question, r"day_of_week|weekday code|day of week") or (not did and has(c.q.question, r"weekday")):
        codes = {code: lab for _, _, f, code, lab, _, _ in D.code_list(c.gp) if f == "day_of_week"}
        name = {DAYS.index(str(lab).lower()): code for code, lab in codes.items() if str(lab).lower() in DAYS}
        expect = x["_date"].dt.dayofweek.map(name)
        bad = x[expect != x.day_of_week]
        g = D.decode(c.gp, "day_of_week", tab="collision")
        c.R.fact(f"{scope}: day_of_week code checked against the weekday of the DD/MM/YYYY date for {len(x):,} "
                 f"collisions; {len(bad):,} disagree [" +
                 c.ev(D.COLLISION, "date and day_of_week (all rows)", f"{len(bad)} mismatches of {len(x):,}") +
                 "] [" + c.ev(c.guide_sid, f"sheet {g[0][6]}, rows {g[0][0]}-{g[-1][0]} (day_of_week)",
                              "1 = Sunday ... 7 = Saturday") + "].")
        if len(name) == 7 and expect.notna().all():
            where = "the Great Britain collision file" if ids is None else f"the {a} collisions"
            c.R.answer((f"0 disagree: all {len(x):,} collisions in {where} have a day_of_week code that matches the "
                        "weekday of their day/month/year calendar date." if len(bad) == 0 else
                        f"{len(bad):,} of the {len(x):,} collisions in {where} have a day_of_week code that "
                        "disagrees with the weekday of their day/month/year date."))
        did = True
    p = c.amd(r"day/month/year")
    if p and did:
        c.R.note(f"Analysis.md: \"{D.sentence(p[1], r'day/month/year')}\" "
                 f"\"{D.sentence(p[1], r'do not invent utc')}\" [{p[0]}]")


def _dname(d: date) -> str:
    return f"{d.strftime('%A')} {d.day} {d.strftime('%B %Y')}"


def _date_answer(c, found, a) -> None:
    if not found:
        return
    if all("/" in raw for raw, _, _ in found):
        c.R.answer("Dates in the file are day/month/year, so " +
                   " and ".join(f"{raw} means {_dname(d)}" for raw, d, _ in found) + "; the file records " +
                   " and ".join(f"{n:,} {a} collisions on {_dname(d)}" for _, d, n in found) + ".")
    else:
        c.R.answer(" and ".join(f"{n:,} {a} collisions are recorded on {_dname(d)}" for _, d, n in found) + ".")
    if has(c.q.question, r"utc|gmt|time ?zone|subtract") and c.amd(r"timezone policy|time-zone policy"):
        c.R.answer("No, you cannot convert every recorded time to UTC simply by subtracting one hour: the time field "
                   "is a local HH:MM clock time with no time-zone or offset information, and the analysis conventions "
                   "say a time-zone policy must be established before any UTC conversion rather than inventing offsets "
                   "or transition rules.")


# ---------- one collision / vehicle / casualty ----------

CAS_FIELDS = ("casualty_class", "age_of_casualty", "sex_of_casualty", "casualty_severity", "casualty_type",
              "bus_or_coach_passenger", "car_passenger", "pedestrian_location", "escooter_flag")
VEH_FIELDS = ("vehicle_type", "age_of_driver", "sex_of_driver", "escooter_flag")


def _desc(c, row, fields, tab) -> str:
    out = []
    for f in fields:
        if f in row:
            v = row[f]
            lab = D.label(c.gp, f, v, tab)
            out.append(f"{f} = {v}" + ("" if lab.startswith("not listed") and f.startswith("age") else f" ({lab})"))
    return "; ".join(out)


def _record_answer(c, cid, cr, vr) -> None:
    role = D.label(c.gp, "casualty_class", cr.casualty_class, "casualty")
    detail = ""
    for f in ("bus_or_coach_passenger", "car_passenger"):
        if f in cr and int(cr[f]) > 0 and not D.label(c.gp, f, cr[f], "casualty").startswith("not listed"):
            detail = f"; {f.replace('_', ' ')}: {D.label(c.gp, f, cr[f], 'casualty').lower()}"
    vt = D.label(c.gp, "vehicle_type", vr.vehicle_type, "vehicle")
    age = int(cr.age_of_casualty)
    m = re.search(r"\b(zero|\d+)[- ]year[- ]old", c.t)
    if m and (0 if m.group(1) == "zero" else int(m.group(1))) != age:
        return  # the flagged age is not the casualty's age: leave it to the model
    age_txt = f"aged {age}" if age >= 0 else f"of unknown age (age_of_casualty {age})"
    c.R.answer(f"In collision {cid}, casualty {cr.casualty_reference} is {age_txt} and is recorded as a "
               f"{role.lower()}, not the driver (casualty_class {cr.casualty_class}{detail}).")
    c.R.answer(f"The associated vehicle {vr.vehicle_reference} ({vt}) has a recorded driver age (age_of_driver) of "
               f"{int(vr.age_of_driver)}, so the flagged age belongs to the casualty, not the driver, and the record "
               "should not be changed on that basis.")


def record(c, cid: str) -> None:
    col, veh, cas = c.df(D.COLLISION), c.df(D.VEHICLE), c.df(D.CASUALTY)
    r = col[col.collision_index == cid]
    if len(r):
        r = r.iloc[0]
        c.R.fact(f"Collision {cid}: date {r.date}, time {r.time}, police_force {r.police_force} "
                 f"({D.label(c.gp, 'police_force', r.police_force, 'collision')}), collision_severity "
                 f"{r.collision_severity} ({D.label(c.gp, 'collision_severity', r.collision_severity, 'collision')}), "
                 f"{r.number_of_vehicles} vehicles, {r.number_of_casualties} casualties [" +
                 c.ev(D.COLLISION, f"collision_index={cid}", "collision record") + "].")
    vref = re.search(r"vehicle\s*(?:reference\s*)?(\d+)", c.t)
    cref = re.search(r"casualty\s*(?:reference\s*)?(\d+)", c.t)
    k = cas[cas.collision_index == cid]
    if cref:
        k = k[k.casualty_reference == int(cref.group(1))]
    for _, row in k.iterrows():
        c.gev("casualty_class", row.casualty_class, "casualty",
              f"casualty_class {row.casualty_class} = {D.label(c.gp, 'casualty_class', row.casualty_class, 'casualty')}")
        c.R.fact(f"Casualty {cid} casualty_reference {row.casualty_reference} (linked vehicle_reference "
                 f"{row.vehicle_reference}): {_desc(c, row, CAS_FIELDS, 'casualty')} [" +
                 c.ev(D.CASUALTY, f"collision_index={cid}, casualty_reference={row.casualty_reference}",
                      f"casualty_class {row.casualty_class}, age {row.age_of_casualty}") + "].")
    v = veh[veh.collision_index == cid]
    for _, row in v.sort_values("vehicle_reference").iterrows():
        mark = (" (the casualty's associated vehicle)" if len(k) and row.vehicle_reference in set(k.vehicle_reference)
                else "")
        if vref and row.vehicle_reference != int(vref.group(1)) and not mark:
            continue
        c.gev("vehicle_type", row.vehicle_type, "vehicle",
              f"vehicle_type {row.vehicle_type} = {D.label(c.gp, 'vehicle_type', row.vehicle_type, 'vehicle')}")
        c.R.fact(f"Vehicle {cid} vehicle_reference {row.vehicle_reference}{mark}: "
                 f"{_desc(c, row, VEH_FIELDS, 'vehicle')} [" +
                 c.ev(D.VEHICLE, f"collision_index={cid}, vehicle_reference={row.vehicle_reference}",
                      f"vehicle_type {row.vehicle_type}, age_of_driver {row.age_of_driver}") + "].")
    if has(c.q.question, r"driver") and len(k):
        drv, dlab, _ = code_for(c, "casualty_class", r"^driver", "casualty")
        roles = set(k.casualty_class)
        assoc = v[v.vehicle_reference.isin(set(k.vehicle_reference))]
        ages = ", ".join(f"{a}" for a in assoc.age_of_driver)
        if drv not in roles:
            c.R.fact(f"Verdict: the casualty is not the driver (casualty_class is "
                     f"{', '.join(D.label(c.gp, 'casualty_class', x, 'casualty') for x in roles)}); age_of_casualty "
                     f"belongs to the casualty, while the associated vehicle's driver age (age_of_driver) is {ages}. "
                     "The casualty age must not be read as a driver age.")
            if len(k) == 1 and len(assoc) == 1 and int(assoc.age_of_driver.iloc[0]) >= 0:
                _record_answer(c, cid, k.iloc[0], assoc.iloc[0])
    p = c.amd(r"vehicle_reference together")
    if p:
        c.R.note(f"Analysis.md: \"{D.sentence(p[1], r'vehicle_reference together')}\" [{p[0]}]")
