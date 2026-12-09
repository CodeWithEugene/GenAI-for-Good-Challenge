"""Bike Sharing handlers for demand questions: budgets, extreme days, hourly profiles, group means, date flags.

Every value is computed from day.csv / hour.csv at run time; parameters are parsed from the question.
"""
from __future__ import annotations

import re
from datetime import date, timedelta

from ..core import fmt, has
from . import _bike_sharing_data as B

DAY, HOUR, README = "day.csv", "hour.csv", "Readme.txt"
GROUPS = {"workingday": r"working ?days?|workday", "holiday": r"holiday", "season": r"season",
          "weathersit": r"weather", "weekday": r"day of (the )?week|weekday"}


def _group(c) -> str:
    for col, pat in GROUPS.items():
        if re.search(pat, c.t):
            return col
    return "workingday"


def _group_label(col, v) -> str:
    if col == "workingday":
        return "working days (workingday=1)" if v == 1 else "other days (workingday=0)"
    return f"{col}={v}"


# ---------- handlers: each returns True when it wrote something ----------

def _readme_event(c, iso):
    """Quote a Readme sentence naming this date or an adjacent one (the Readme cites event dates as examples)."""
    day = date.fromisoformat(iso)
    for off, rel in ((0, "this date"), (1, "the next day"), (-1, "the previous day")):
        near = (day + timedelta(days=off)).isoformat()
        line = B.sentence(c.rt, near)
        if line:
            e = c.ev(README, "section Associated tasks, Event and Anomaly Detection", f"mentions {near} (event search example)")
            c.R.note(f"Readme, event detection, about {near} ({rel}): '{line}' [{e}]. That is external context the "
                     "Readme gives as a search example, not a field in the data.")
            return


def h_budget(c):
    rc = re.search(r"(\d+(?:\.\d+)?)\s*(?:credits?\s*)?per casual", c.t)
    rr = re.search(r"(\d+(?:\.\d+)?)\s*(?:credits?\s*)?(?:per|for each) registered", c.t)
    if not (rc or rr) or not c.dates:
        return False
    pc, pr = float(rc.group(1)) if rc else 0.0, float(rr.group(1)) if rr else 0.0
    fx = re.search(r"(\d+(?:\.\d+)?)\s*credits?\s*(?:for|per) (?:each|every)[^.]*?date", c.t)
    pf = float(fx.group(1)) if fx else 0.0
    rows = c.d[c.d.dteday.isin(c.dates)]
    cas, reg = int(rows.casual.sum()), int(rows.registered.sum())
    active = int((rows.cnt > 0).sum())
    for r in rows.itertuples():  # one locator per date
        e = c.ev(DAY, f"dteday={r.dteday}, instant {r.instant}, columns casual, registered, cnt",
                 f"casual {r.casual}, registered {r.registered}, cnt {r.cnt}")
        c.R.fact(f"{r.dteday}: casual {r.casual}, registered {r.registered}, cnt {r.cnt} (day.csv) [{e}].")
    tot = pc * cas + pr * reg + pf * active
    c.R.fact(f"Casual: {cas:,} x {pc:g} = {fmt(pc * cas, c.nd)}; registered: {reg:,} x {pr:g} = {fmt(pr * reg, c.nd)}; "
             f"fixed: {active} date(s) with at least one recorded rental x {pf:g} = {fmt(pf * active, c.nd)}.")
    c.R.fact(f"Total hypothetical budget = {fmt(tot, c.nd)} credits.")
    hs = c.h[c.h.dteday.isin(c.dates)]
    c.R.note(f"hour.csv gives the same counts for these dates (casual {int(hs.casual.sum())}, registered "
             f"{int(hs.registered.sum())}) although some hours are absent. Counts are rental events, not distinct customers.")
    if len(rows) == len(c.dates):
        parts = [f"{cas:,} x {rc.group(1)} = {fmt(pc * cas, c.nd)} for casual rentals" if rc else None,
                 f"{reg:,} x {rr.group(1)} = {fmt(pr * reg, c.nd)} for registered rentals" if rr else None,
                 f"{active} date{'s' if active != 1 else ''} with at least one recorded rental x {fx.group(1)} = "
                 f"{fmt(pf * active, c.nd)}" if fx else None]
        parts = [p for p in parts if p]
        c.R.answer(f"For {' and '.join(B.long_date(x) for x in c.dates)} there were {cas:,} casual and {reg:,} registered "
                   f"recorded rental events in day.csv.")
        c.R.answer(f"The budget is {', plus '.join(parts)}, for a total of {fmt(tot, c.nd)} credits.")
    return True


def _rows(n) -> str:
    return f"{n} hourly row{'s' if n != 1 else ''}"


def _no_proof(c, cov) -> str:
    """Why absent hourly rows prove nothing about closure, from the columns and the cnt values actually present."""
    for name, t in ((DAY, c.d), (HOUR, c.h)):
        c.ev(name, "header row", "columns: " + ", ".join(t.columns) + " (no service-status or closure column)")
    _, lo, z = c.ev_min_cnt()
    n = len(cov["absent"])
    zero = (f"no row in hour.csv has cnt 0 (the minimum is {lo})" if z == 0
            else f"hour.csv records zero-rental hours as rows with cnt 0 ({z:,} such rows)")
    return (f"the files contain no service-status or closure column, the other {n} hour label{'s' if n != 1 else ''} "
            f"of that date simply have no row, and {zero}, so an absent row cannot distinguish closure, zero rentals "
            "or an unrecorded hour")


def h_extreme_day(c):
    if not has(c.q.question, r"which (supplied |single |calendar )?(date|day)\b|(highest|lowest|busiest|quietest|peak) (recorded )?daily"):
        return False
    low = bool(re.search(r"lowest|least|quietest|fewest|minimum", c.t))
    col = "casual" if re.search(r"most casual|highest casual", c.t) else "registered" if re.search(r"most registered|highest registered", c.t) else "cnt"
    v = c.d[col].min() if low else c.d[col].max()
    for r in c.d[c.d[col] == v].itertuples():
        cov = B.day_coverage(c.h, r.dteday)
        e = c.ev(DAY, f"dteday={r.dteday}, columns casual, registered, cnt", f"cnt {r.cnt}, casual {r.casual}, registered {r.registered}")
        c.R.fact(f"{'Lowest' if low else 'Highest'} daily {col} in day.csv: {r.dteday} ({B.weekday_name(r.dteday)}), cnt = "
                 f"{r.cnt:,} rentals (casual {r.casual:,}, registered {r.registered:,}) [{e}].")
        c.R.fact(f"Casual share = {r.casual:,} / {r.cnt:,} = {fmt(r.casual / r.cnt * 100, c.nd)}%; registered share = "
                 f"{fmt(r.registered / r.cnt * 100, c.nd)}%." if r.cnt else "cnt is 0.")
        if cov["rows"]:
            a, b = cov["inst"]
            eh = c.ev(HOUR, f"dteday={r.dteday}, instant {a if a == b else f'{a} to {b}'}, hr and cnt columns",
                      f"{_rows(cov['rows'])}, hr {B.ranges(cov['hours'])}, cnt {cov['cnt']:,}"
                      + (f"; hr {B.ranges(cov['absent'])} have no row" if cov["absent"] else ""))
            c.R.fact(f"{r.dteday} in hour.csv: {_rows(cov['rows'])}, hour label(s) {B.ranges(cov['hours'])}; "
                     f"{len(cov['absent'])} hour labels absent [{eh}].")
        if cov["absent"] and re.search(r"clos|proof|shut|missing", c.t):
            c.R.fact(f"No, the missing hourly rows are not proof of closure: {_no_proof(c, cov)}.")
    if re.search(r"unique|visitor|people|customer|person", c.t):
        c.R.note(f"Readme: cnt = '{c.rf.get('cnt', '')}', casual = '{c.rf.get('casual', '')}' [{c.ev_readme('cnt', 'cnt: ' + c.rf.get('cnt', ''))}]. "
                 "There is no customer identifier, so counts are rentals, not unique visitors.")
    hits = c.d[c.d[col] == v]
    if len(hits) == 1:
        r = hits.iloc[0]
        cov = B.day_coverage(c.h, r.dteday)
        what = {"cnt": "daily demand (cnt)", "casual": "daily casual rentals", "registered": "daily registered rentals"}[col]
        s1 = (f"The {'lowest' if low else 'highest'} recorded {what} was on {B.long_date(r.dteday)} "
              f"({B.weekday_name(r.dteday)}), with {int(r.cnt):,} rentals in total")
        if r.cnt and has(c.q.question, r"share|casual|registered|proportion|percent"):
            s1 += (f", of which {int(r.casual):,} ({fmt(r.casual / r.cnt * 100, c.nd)}%) were casual and "
                   f"{int(r.registered):,} ({fmt(r.registered / r.cnt * 100, c.nd)}%) registered")
        else:
            s1 += f" ({int(r.casual):,} casual, {int(r.registered):,} registered)"
        c.R.answer(s1 + ".")
        if has(c.q.question, r"hourly|\brows?\b"):
            c.R.answer(f"hour.csv has {cov['rows']} hourly row{'s' if cov['rows'] != 1 else ''} for that date "
                       f"(hour label{'s' if cov['rows'] != 1 else ''} {B.ranges(cov['hours'])}).")
        if cov["absent"] and re.search(r"clos|proof|shut", c.t):
            c.R.answer(f"No, the {len(cov['absent'])} missing hourly rows are not proof that the service was closed: "
                       f"{_no_proof(c, cov)}.")
        if re.search(r"unique|visitor|people|customer|person", c.t):
            doc = f" (the Readme defines cnt as the '{c.rf['cnt']}')" if c.rf.get("cnt") else ""
            c.R.answer(f"These are counts of rentals{doc} and the files have no customer identifier, so they are not "
                       "unique visitors.")
    return True


def h_hour_denominators(c):
    if c.hour is None or not has(c.q.question, r"denominator|as zero|every (working )?date|recorded rows"):
        return False
    col = _group(c)
    val = 0 if re.search(r"non-?working|other days|weekend", c.t) else 1
    dates = c.d[c.d[col] == val].dteday
    rows = c.h[(c.h[col] == val) & (c.h.hr == c.hour)]
    s = int(rows.cnt.sum())
    lack = sorted(set(dates) - set(rows.dteday))
    e = c.ev(HOUR, f"{col}={val} and hr={c.hour}, cnt column", f"{len(rows)} rows, sum cnt {s:,}")
    e2 = c.ev(DAY, f"{col}={val}", f"{len(dates)} dates")
    lab = _group_label(col, val)
    c.R.fact(f"Hour {c.hour} on {lab}: {len(rows)} recorded hourly rows, total cnt {s:,} [{e}]; {len(dates)} such dates in day.csv [{e2}].")
    c.R.fact(f"Mean over recorded rows: {s:,} / {len(rows)} = {fmt(s / len(rows), c.nd)}.")
    c.R.fact(f"Mean over every {lab.split(' (')[0][:-1]} date, treating an absent hour {c.hour} as zero: {s:,} / {len(dates)} = "
             f"{fmt(s / len(dates), c.nd)}.")
    tags = []
    for x in lack[:5]:  # locators for the dates that make the denominators differ
        cov, dr = B.day_coverage(c.h, x), c.d[c.d.dteday == x].iloc[0]
        tags.append(c.ev(HOUR, f"dteday={x}, hr column", f"{_rows(cov['rows'])}"
                         + (f", hr {B.ranges(cov['hours'])}" if cov["rows"] else "") + f"; no row with hr={c.hour}"))
        tags.append(c.ev(DAY, f"dteday={x}, instant {dr.instant}, {col} column", f"{col} = {dr[col]}"))
    c.R.fact(f"Dates lacking an hour-{c.hour} row: {', '.join(lack) or 'none'}" + (f" [{', '.join(tags)}]." if tags else "."))
    c.R.note("The two means answer different questions: the recorded-row mean is the average of hours actually recorded; "
             "the per-date mean assumes an absent hour had zero rentals, which the sources do not state, so it is an "
             "explicit assumption (absent rows are unrecorded hours, not recorded zeros).")
    if col == "workingday" and len(rows) and len(dates):
        grp = "working" if val == 1 else "non-working"
        both = (f"at hour {c.hour} on {grp} days there are {len(rows)} recorded hourly rows (total cnt {s:,}) and "
                f"{len(dates)} {grp} dates, so the mean over recorded rows is {s:,} / {len(rows)} = "
                f"{fmt(s / len(rows), c.nd)} rentals, while the mean over every {grp} date, treating an absent hour "
                f"as zero, is {s:,} / {len(dates)} = {fmt(s / len(dates), c.nd)}.")
        if lack:
            c.R.answer("Use the recorded rows for the mean of observed demand; the per-date figure holds only under "
                       "the hypothetical that an absent hour had zero rentals, which the sources do not state.")
            c.R.answer(both[0].upper() + both[1:])
            c.R.answer(f"The denominators differ because {len(lack)} {grp} date{'s' if len(lack) != 1 else ''} "
                       f"({', '.join(B.long_date(x) for x in lack[:5])}) {'has' if len(lack) == 1 else 'have'} no "
                       f"hour-{c.hour} row.")
        else:
            c.R.answer(both[0].upper() + both[1:])
            c.R.answer(f"No {grp} date lacks an hour-{c.hour} row, so both denominators and both means are the same.")
    return True


def h_hour_profile(c):
    if not has(c.q.question, r"(which hour|hour labels?) (label )?(has|had|with) the (highest|lowest|most|largest)|peak hour|busiest hour"):
        return False
    col = _group(c)
    stat = c.h.groupby([col, "hr"]).cnt.agg(["mean", "size"])
    for v in sorted(c.h[col].unique()):
        s = stat.loc[v].sort_values("mean", ascending=False, kind="stable")
        hr, top = s.index[0], s.iloc[0]
        e = c.ev(HOUR, f"{col}={v} and hr={hr}, cnt column", f"mean cnt {fmt(top['mean'], c.nd)} over {int(top['size'])} rows")
        c.R.fact(f"{_group_label(col, v)}: highest mean cnt at hour label {hr} = {fmt(top['mean'], c.nd)} "
                 f"(over {int(top['size'])} recorded rows) [{e}]; next: hour {s.index[1]} = {fmt(s.iloc[1]['mean'], c.nd)}.")
    c.R.note("Means are over recorded hourly rows only; absent hours are not filled.")
    if col == "workingday" and not re.search(r"lowest|least|fewest", c.t) and set(stat.index.get_level_values(0)) == {0, 1}:
        parts = []
        for v, name in ((1, "working days"), (0, "other days")):
            s = stat.loc[v].sort_values("mean", ascending=False, kind="stable")
            if len(s) > 1 and s.iloc[0]["mean"] == s.iloc[1]["mean"]:
                return True  # tie at the top: leave it to the model
            parts.append(f"the hour label with the highest mean cnt on {name} is {s.index[0]}, with a mean of "
                         f"{fmt(s.iloc[0]['mean'], c.nd)} rentals over {int(s.iloc[0]['size'])} recorded rows")
        c.R.answer(f"Averaging only recorded hourly rows, {parts[0]}, and {parts[1]}.")
    return True


def h_daily_by_group(c):
    if not has(c.q.question, r"(average|mean) daily|daily (cnt|average|mean)|(by|per|each|across) (season|weather|weekday|holiday)", r"working|holiday|season|weather|weekday|weekend"):
        return False
    col = _group(c)
    g = c.d.groupby(col).cnt.agg(["mean", "size", "sum"])
    for v, r in g.iterrows():
        e = c.ev(DAY, f"{col}={v}, cnt column", f"{int(r['size'])} dates, sum {int(r['sum']):,}")
        c.R.fact(f"{_group_label(col, v)}: mean daily cnt = {int(r['sum']):,} / {int(r['size'])} dates = {fmt(r['mean'], c.nd)} [{e}].")
    c.R.note("One observation per date from day.csv (its cnt equals the sum of that date's hourly rows).")
    if col == "workingday" and set(g.index) == {0, 1}:
        w, o = g.loc[1], g.loc[0]
        c.R.answer(f"Using the workingday flag and one day.csv row per date, the average daily cnt is {fmt(w['mean'], c.nd)} "
                   f"rentals on working days ({int(w['sum']):,} / {int(w['size'])} dates) and {fmt(o['mean'], c.nd)} on "
                   f"other days ({int(o['sum']):,} / {int(o['size'])} dates).")
    else:
        c.R.answer("Using one day.csv row per date, the average daily cnt is " + "; ".join(
            f"{fmt(r['mean'], c.nd)} for {col} code {v} ({int(r['size'])} dates)" for v, r in g.iterrows()) + ".")
    return True


def h_date_flags(c):
    if not c.dates or not has(c.q.question, r"working ?day|holiday|weekend"):
        return False
    for iso in c.dates:
        r = c.day(iso)
        if r is None:
            c.R.fact(f"{iso} is not in day.csv.")
            continue
        e = c.ev(DAY, f"dteday={iso}, columns holiday, weekday, workingday",
                 f"holiday={r.holiday}, weekday={r.weekday}, workingday={r.workingday}")
        hw = c.h[c.h.dteday == iso].workingday.unique().tolist()
        verdict = "a working day" if r.workingday == 1 else "not a working day"
        why = " because it is flagged as a holiday" if r.holiday == 1 else " because it is a weekend day" if r.workingday == 0 else ""
        c.R.fact(f"{iso} ({B.weekday_name(iso)}): holiday = {r.holiday}, weekday code = {r.weekday}, workingday = "
                 f"{r.workingday} in day.csv [{e}]; hour.csv rows for the date carry workingday = {hw}. So it is {verdict}{why}.")
    for f in ("workingday", "holiday"):
        if c.rf.get(f):
            c.R.note(f"Readme: {f} = '{c.rf[f]}' [{c.ev_readme(f, (f + ': ' + c.rf[f])[:240])}].")
    r = c.day(c.dates[0]) if len(c.dates) == 1 else None
    if r is None:
        return True
    lab, wd = B.long_date(c.dates[0]), B.weekday_name(c.dates[0])
    flags = f"holiday = {int(r.holiday)}, weekday code = {int(r.weekday)} and workingday = {int(r.workingday)}"
    if has(c.q.question, r"working ?day"):
        if int(r.workingday) == 1:
            c.R.answer(f"Yes: {lab} ({wd}) has {flags} in the supplied flags, so it is a working day in this dataset.")
        else:
            if int(r.holiday) == 1:
                why = f"{lab} is a {wd} (weekday code {int(r.weekday)}), but it is flagged as a holiday"
            elif wd in ("Saturday", "Sunday"):
                why = f"{lab} falls on a {wd}, a weekend day"
            else:
                return True  # workingday 0 without holiday or weekend: unexplained, leave to the model
            c.R.answer(f"No: {why}, so its supplied flags are {flags}; it is not a working day in this dataset.")
        if c.rf.get("workingday"):
            c.R.answer(f"The Readme defines workingday as: '{c.rf['workingday'].rstrip('.')}'.")
    elif has(c.q.question, r"holiday"):
        c.R.answer(f"{'Yes' if int(r.holiday) == 1 else 'No'}: {lab} ({wd}) has {flags} in day.csv.")
    return True
