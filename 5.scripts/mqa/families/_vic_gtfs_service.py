"""vic_gtfs handlers on trips, calendars, transfers, routes and stop times."""
from __future__ import annotations

import re
from datetime import date, timedelta

from ..core import norm
from ._vic_gtfs_data import DAYS, civil, dur, gtfs_secs, hms, nice_date, parse_dates, say_dur, services_on, ymd

BIKES = {"": "blank = no information", "0": "0 = no information", "1": "1 = at least one bicycle can be carried",
         "2": "2 = no bicycles allowed"}
WHEEL = {"": "blank = no information", "0": "0 = no information",
         "1": "1 = the vehicle can accommodate at least one rider in a wheelchair",
         "2": "2 = no riders in wheelchairs can be accommodated"}
TRIP_RE = r"\b\d{2}-[A-Z]{3}-[\w+-]*\w"
BIKE_ANS = {"1": ("Yes", "bicycles are allowed", "1 (at least one bicycle can be carried)"),
            "2": ("No", "bicycles are not allowed", "2 (no bicycles allowed)")}
WHEEL_ANS = {"1": "1, meaning the vehicle can accommodate at least one rider in a wheelchair",
             "2": "2, meaning no riders in wheelchairs can be accommodated"}


def _and(items: list[str]) -> str:
    return items[0] if len(items) == 1 else ", ".join(items[:-1]) + " and " + items[-1]


def _sentences(text: str) -> list[str]:
    return [s for s in re.split(r"(?<=[.;])\s+(?=[A-Z])", text) if s.strip()]


def pick(g, pattern: str, valid=None) -> tuple[list[str], str]:
    """Ids matching pattern from the Context sentence whose label best matches the question
    (own Context first, then the case's other Contexts). Returns (ids, sentence)."""
    words = {w for w in re.findall(r"[a-z]{4,}", g.text)} - {"that", "this", "with", "from", "selected"}
    for ctx in (g.own + " " + g.q.question, g.case):
        cands = []
        for s in _sentences(ctx):
            ids = [i for i in dict.fromkeys(re.findall(pattern, s)) if valid is None or i in valid]
            if ids:
                label = norm(s.split(":")[0]) if ":" in s else ""
                cands.append((sum(w in label for w in words), -len(cands), ids, s))
        if cands:
            _, _, ids, s = max(cands)
            return ids, s
    return [], ""


def trips_idx(g):
    return g.t("trips.txt").set_index("trip_id", drop=False)


def service_day(g, sentence: str = ""):
    """Service day from the chosen sentence, else the question, else the Contexts."""
    for txt in (sentence, g.q.question, g.own, g.case):
        ds = parse_dates(txt, g.year)
        if ds:
            return ds[0]
    return None


def active(g, d):
    cal, cd = g.t("calendar.txt"), g.t("calendar_dates.txt")
    sv = services_on(cal, cd, d)
    tr = g.t("trips.txt")
    return sv, tr[tr.service_id.isin(sv["final"])]


def svc_line(g, sid: str) -> str:
    c = g.t("calendar.txt").set_index("service_id").loc[sid]
    days = [d[:3].title() for d in DAYS if c[d] == "1"]
    return f"{sid} ({'/'.join(days) or 'no weekdays'}, {c.start_date}-{c.end_date})"


def is_active(g, trip, d) -> str:
    sv, _ = active(g, d)
    s = trip.service_id
    if s in sv["final"]:
        return f"active on {nice_date(d)} (service {svc_line(g, s)})"
    why = "removed by a calendar_dates exception" if s in sv["removed"] else "its weekday flags/window exclude it"
    return f"NOT active on {nice_date(d)} (service {svc_line(g, s)}; {why})"


def active_bool(g, trip, d) -> bool:
    return trip.service_id in active(g, d)[0]["final"]


def trip_route(g, trip) -> str:
    r = g.t("routes.txt").set_index("route_id").loc[trip.route_id]
    return f"route {trip.route_id} ({r.route_short_name}{' / ' + r.route_long_name if r.route_long_name else ''})"


def h_trip_attrs(g) -> None:
    T = trips_idx(g)
    ids, sent = pick(g, TRIP_RE, set(T.index))
    d = service_day(g, sent)
    for tid in ids:
        t = T.loc[tid]
        e = g.ev("trips.txt", f"trip_id={tid}, bikes_allowed and wheelchair_accessible",
                 f"bikes_allowed={t.bikes_allowed}; wheelchair_accessible={t.wheelchair_accessible}")
        bike = "No, bicycles are prohibited" if t.bikes_allowed == "2" else (
            "Yes, bicycles are allowed" if t.bikes_allowed == "1" else "Not stated")
        g.R.fact(f"Trip {tid} ({trip_route(g, t)}, headsign \"{t.trip_headsign}\"): {bike}: bikes_allowed = "
                 f"{BIKES.get(t.bikes_allowed, t.bikes_allowed)}. Vehicle wheelchair flag wheelchair_accessible = "
                 f"{WHEEL.get(t.wheelchair_accessible, t.wheelchair_accessible)} [{e}].")
        if d:
            g.R.fact(f"Trip {tid} is {is_active(g, t, d)}.")
        if len(ids) == 1 and t.bikes_allowed in BIKE_ANS and t.wheelchair_accessible in WHEEL_ANS:
            yn, verdict, code = BIKE_ANS[t.bikes_allowed]
            rname = g.t("routes.txt").set_index("route_id").loc[t.route_id].route_short_name
            g.R.answer(f"{yn}, {verdict} on trip {tid} ({rname}, headsign {t.trip_headsign}): its bikes_allowed "
                       f"value in trips.txt is {code}.")
            g.R.answer(f"The vehicle wheelchair flag wheelchair_accessible is {WHEEL_ANS[t.wheelchair_accessible]}.")
    g.note_guide(r"bike flag", r"wheelchair vehicle flag")
    g.R.note("The wheelchair flag describes the vehicle on that trip, not step-free access at the stops.")


def _pair_rows(g):
    """Transfer records whose two trips are both named in one Context (own first, then the case's)."""
    T = trips_idx(g)
    tf = g.t("transfers.txt")
    for ctx in (g.own + " " + g.q.question, g.case):
        for sent in _sentences(ctx):
            ids = [i for i in re.findall(TRIP_RE, sent) if i in T.index]
            rows = tf[tf.from_trip_id.isin(ids) & tf.to_trip_id.isin(ids)]
            if len(rows):
                return ids, sent, rows, T
    return [], "", tf.iloc[:0], T


def _stop_time(g, trip_id, stop_id):
    st = g.t("stop_times.txt")
    r = st[(st.trip_id == trip_id) & (st.stop_id == stop_id)]
    return r.iloc[0] if len(r) else None


def h_through(g) -> None:
    ids, sent, rows, T = _pair_rows(g)
    d = service_day(g, sent)
    stops = g.stops
    for r in rows.itertuples(index=False):
        e = g.ev("transfers.txt", f"from_trip_id={r.from_trip_id}, to_trip_id={r.to_trip_id}",
                 f"transfer_type={r.transfer_type} at stop {r.from_stop_id}; min_transfer_time blank")
        ok = "Yes" if r.transfer_type == "4" else "Not as an in-seat transfer"
        g.R.fact(f"{ok}: transfers.txt has a trip-specific record {r.from_trip_id} -> {r.to_trip_id} at stop "
                 f"{r.from_stop_id} ({stops.loc[r.from_stop_id].stop_name}) with transfer_type = {r.transfer_type}"
                 f"{' (in-seat continuation: the rider can stay on board)' if r.transfer_type == '4' else ''}; "
                 f"min_transfer_time = {r.min_transfer_time or 'blank'} [{e}].")
        a, b = _stop_time(g, r.from_trip_id, r.from_stop_id), _stop_time(g, r.to_trip_id, r.to_stop_id)
        if a is not None and b is not None:
            gap = gtfs_secs(b.departure_time) - gtfs_secs(a.arrival_time)
            e2 = g.ev("stop_times.txt", f"trip_id={r.from_trip_id}, stop_id={r.from_stop_id}, stop_sequence="
                      f"{a.stop_sequence}, arrival_time", f"incoming arrival {a.arrival_time}")
            e3 = g.ev("stop_times.txt", f"trip_id={r.to_trip_id}, stop_id={r.to_stop_id}, stop_sequence="
                      f"{b.stop_sequence}, departure_time", f"onward departure {b.departure_time}")
            g.R.fact(f"Incoming trip {r.from_trip_id} arrives at stop {r.from_stop_id} at {a.arrival_time} [{e2}]; "
                     f"onward trip {r.to_trip_id} departs stop {r.to_stop_id} at {b.departure_time} [{e3}]. "
                     f"Scheduled separation = {dur(gap)}.")
            if len(rows) == 1 and gap >= 0:
                sname = stops.loc[r.from_stop_id].stop_name
                if r.transfer_type == "4":
                    g.R.answer(f"Yes: transfers.txt has a trip-specific transfer_type 4 record from trip {r.from_trip_id} "
                               f"to trip {r.to_trip_id} at stop {r.from_stop_id} ({sname}), which permits an in-seat "
                               "continuation, so the rider can remain on board.")
                else:
                    g.R.answer(f"No: the transfers.txt record from trip {r.from_trip_id} to trip {r.to_trip_id} at stop "
                               f"{r.from_stop_id} ({sname}) has transfer_type {r.transfer_type}, not the in-seat "
                               "continuation type 4.")
                g.R.answer(f"The incoming trip arrives at {a.arrival_time} and the onward trip departs at "
                           f"{b.departure_time}, a scheduled separation of {say_dur(gap)}.")
        if d:
            for tid in (r.from_trip_id, r.to_trip_id):
                g.R.fact(f"Trip {tid} is {is_active(g, T.loc[tid], d)}.")
    if not len(rows):
        g.R.fact(f"No transfers.txt record links the trips {', '.join(ids) or '(none found in the Context)'}.")
    g.note_guide(r"type ?4 transfer")


def h_transfer_empty(g) -> None:
    ids, sent, rows, T = _pair_rows(g)
    tf = g.t("transfers.txt")
    for r in rows.itertuples(index=False):
        e = g.ev("transfers.txt", f"from_trip_id={r.from_trip_id}, to_trip_id={r.to_trip_id}",
                 f"transfer_type={r.transfer_type}; min_transfer_time blank")
        g.R.fact(f"No. The selected record ({r.from_trip_id} -> {r.to_trip_id}, stop {r.from_stop_id} -> "
                 f"{r.to_stop_id}) is transfer_type {r.transfer_type}, a trip-specific in-seat continuation for "
                 f"that one trip pair, not a walking transfer; its min_transfer_time is blank (empty), which is "
                 f"not a value of zero seconds [{e}].")
        at = tf[(tf.from_stop_id == r.from_stop_id) | (tf.to_stop_id == r.from_stop_id)]
        types = at.transfer_type.value_counts().sort_index()
        e2 = g.ev("transfers.txt", f"rows with from_stop_id or to_stop_id={r.from_stop_id}",
                  f"{len(at)} records; {int((at.min_transfer_time == '').sum())} blank min_transfer_time")
        g.R.fact(f"transfers.txt has {len(at):,} records involving stop {r.from_stop_id} "
                 f"({g.stops.loc[r.from_stop_id].stop_name}); by transfer_type: "
                 + ", ".join(f"type {k}: {v:,}" for k, v in types.items())
                 + f"; {int(at.from_trip_id.ne('').sum()):,} of them are tied to specific trips [{e2}]. "
                 "Each record covers only its own stop/route/trip pair, so one record cannot set a rule for "
                 "every connection at the station.")
        if len(rows) == 1 and r.transfer_type == "4" and r.min_transfer_time == "":
            sname = g.stops.loc[r.from_stop_id].stop_name
            g.R.answer(f"No. The selected record (trip {r.from_trip_id} to trip {r.to_trip_id} at stop {r.from_stop_id}, "
                       f"{sname}) is a trip-specific transfer_type 4 in-seat continuation for that one trip pair, not a "
                       "walking transfer, and its blank min_transfer_time is an empty field, not zero seconds (the "
                       "reading guide says empty numeric fields are not zero).")
            g.R.answer(f"Stop {r.from_stop_id} ({sname}) appears in {len(at):,} separate transfer records in transfers.txt, "
                       "each covering only its own trips, so this record sets no rule for every connection there.")
    g.R.fact(f"Whole file: {len(tf):,} transfer records; transfer_type counts "
             + ", ".join(f"{k}: {v:,}" for k, v in tf.transfer_type.value_counts().sort_index().items())
             + f"; min_transfer_time blank in {int((tf.min_transfer_time == '').sum()):,}.")
    g.note_guide(r"Empty numeric", r"type ?4 transfer")


def _is_repl(routes):
    return (routes.route_short_name.str.contains("replacement", case=False)
            | routes.route_long_name.str.contains("replacement", case=False) | routes.route_id.str.contains(r"-R:?$"))


def h_route_type(g) -> None:
    ro = g.t("routes.txt")
    rep = ro[_is_repl(ro)]
    vc = ro.route_type.value_counts()
    e = g.ev("routes.txt", "column route_type, all rows", "route_type " + ", ".join(f"{k}: {v} rows" for k, v in vc.items()))
    e2 = g.ev("routes.txt", "rows with route_short_name=Replacement Bus (route_id suffix -R)",
              f"{len(rep)} replacement-bus routes, route_type {', '.join(sorted(rep.route_type.unique()))}")
    m = re.search(r"route_type\s*=\s*(\d+)", g.text)
    val = m.group(1) if m else ro.route_type.mode().iloc[0]
    kept = rep[rep.route_type == val]
    g.R.fact(f"No. routes.txt has {len(ro)} route records and route_type is " + ", ".join(
        f"{k} for {v}" for k, v in vc.items()) + f" of them [{e}].")
    g.R.fact(f"{len(rep)} route records are replacement buses (route_short_name \"Replacement Bus\", route_id "
             f"ending in -R, route_color {', '.join(sorted(rep.route_color.unique()))}) and they carry route_type "
             f"{', '.join(sorted(rep.route_type.unique()))}, so {len(kept)} replacement-bus route records would slip "
             f"through a route_type={val} filter [{e2}].")
    g.R.fact(f"The {len(ro) - len(rep)} train-line routes and the {len(rep)} replacement-bus routes can only be "
             "told apart by route_short_name / route_id suffix (or colour), not by route_type.")
    if len(kept) and len(rep):
        n_val = int((ro.route_type == val).sum())
        first = (f"all {len(ro)} route records in routes.txt have route_type {val}" if n_val == len(ro)
                 else f"{n_val} of the {len(ro)} route records in routes.txt have route_type {val}")
        which = f"all {len(rep)}" if len(kept) == len(rep) else f"{len(kept)} of the {len(rep)}"
        g.R.answer(f"No: {first}, including {which} replacement-bus routes (route_short_name "
                   f"\"{rep.route_short_name.mode().iloc[0]}\", route_id ending in -R), so keeping only route_type={val} "
                   f"lets {len(kept)} replacement-bus route records slip through.")
        g.R.answer("Replacement buses have to be removed by route_short_name or route_id, not by route_type.")


def h_bike_count(g) -> None:
    d = service_day(g)
    if not d:
        return
    tr = g.t("trips.txt")
    sv, act = active(g, d)
    nb = int((act.bikes_allowed == "2").sum())
    whole = int((tr.bikes_allowed == "2").sum())
    e = g.ev("trips.txt", f"service_id in {sorted(sv['final'])}, bikes_allowed=2",
             f"{nb:,} of {len(act):,} trips active on {ymd(d)} prohibit bikes")
    e2 = g.ev("trips.txt", "all rows, bikes_allowed=2", f"{whole:,} of {len(tr):,} trip records prohibit bikes")
    g.R.fact(f"Active on {nice_date(d)}: {len(act):,} trips (services {', '.join(svc_line(g, s) for s in sorted(sv['final']))}); "
             f"{nb:,} of them prohibit bicycles (bikes_allowed = 2) [{e}].")
    g.R.fact(f"The whole trips.txt has {whole:,} bike-prohibited records out of {len(tr):,} trips [{e2}], but those "
             f"cover every service window and weekday pattern in calendar.txt "
             f"({g.t('calendar.txt').start_date.min()} to {g.t('calendar.txt').end_date.max()}), not one day; "
             f"using it would overstate the day's count by {whole - nb:,}.")
    cal = g.t("calendar.txt")
    g.R.answer(f"On {nice_date(d)}, {nb:,} of the {len(act):,} active trips prohibit bicycles (bikes_allowed = 2 in "
               "trips.txt).")
    if whole > nb:
        g.R.answer(f"The whole trip table has {whole:,} bike-prohibited records, but it pools every service window and "
                   f"weekday pattern in calendar.txt ({cal.start_date.min()} to {cal.end_date.max()}) rather than the "
                   f"trips active on one day, so it would overstate that day's count by {whole - nb:,}.")
    _calendar_note(g)
    g.note_guide(r"bike flag")


def _calendar_note(g) -> None:
    g.note_guide(r"weekday/service windows")


def h_trip_count(g) -> None:
    d = service_day(g)
    tr = g.t("trips.txt")
    e = g.ev("trips.txt", "all data rows, column trip_id", f"{len(tr):,} rows; {tr.trip_id.nunique():,} distinct trip_id")
    g.R.fact(f"trips.txt has {len(tr):,} trip records with {tr.trip_id.nunique():,} distinct trip_id values "
             f"(across {tr.service_id.nunique()} service_ids) [{e}].")
    if d:
        sv, act = active(g, d)
        e2 = g.ev("calendar.txt", f"service_id {', '.join(sorted(sv['final']))}: {DAYS[d.weekday()]}=1, window covers {ymd(d)}",
                  f"services active on {ymd(d)}")
        g.R.fact(f"On {nice_date(d)} only {len(act):,} trip IDs are active, from services "
                 f"{', '.join(svc_line(g, s) for s in sorted(sv['final']))} [{e2}]"
                 f"{'; removed by exceptions: ' + ', '.join(sorted(sv['removed'])) if sv['removed'] else ''}.")
        g.R.fact(f"No, the full-file count ({len(tr):,}) cannot stand in for one day: it is {len(tr) / len(act):.1f} "
                 f"times the {len(act):,} trips of {nice_date(d)}, because it pools every weekday pattern and "
                 "service window of the snapshot.")
        if 0 < len(act) < len(tr):
            g.R.answer(f"trips.txt contains {tr.trip_id.nunique():,} distinct trip IDs, but only {len(act):,} are active "
                       f"on {nice_date(d)} (services {', '.join(sorted(sv['final']))}).")
            g.R.answer(f"No, the full-file count cannot stand in for that day: it pools every weekday pattern and service "
                       f"window of the snapshot and is {len(tr) / len(act):.1f} times the one-day count.")
    _calendar_note(g)


def h_day_exception(g) -> None:
    d = service_day(g)
    if not d:
        return
    cd = g.t("calendar_dates.txt")
    tr = g.t("trips.txt")
    sv, act = active(g, d)
    n_base = int(tr.service_id.isin(sv["base"]).sum())
    per = tr.service_id.value_counts()
    g.R.fact(f"{nice_date(d)}: ordinary {DAYS[d.weekday()].title()} flags and service windows select "
             + ", ".join(f"{svc_line(g, s)} = {per.get(s, 0):,} trips" for s in sorted(sv["base"]))
             + f"; ignoring exceptions that gives {n_base:,} trip IDs.")
    for s in sorted(sv["removed"] | sv["added"]):
        row = cd[(cd.service_id == s) & (cd.date == ymd(d))].iloc[0]
        e = g.ev("calendar_dates.txt", f"service_id={s}, date={ymd(d)}", f"exception_type={row.exception_type}")
        verb = "removes" if row.exception_type == "2" else "adds"
        g.R.fact(f"calendar_dates.txt {verb} service {s} on {ymd(d)} (exception_type {row.exception_type}) [{e}].")
    rem = sorted(sv["final"])
    e2 = g.ev("trips.txt", f"service_id in {rem}", f"{len(act):,} trips active on {ymd(d)}")
    g.R.fact(f"After exceptions the remaining service{'s' if len(rem) != 1 else ''} on {nice_date(d)}: "
             + (", ".join(f"{svc_line(g, s)} with {per.get(s, 0):,} trips" for s in rem) or "none")
             + f"; total {len(act):,} active trip IDs [{e2}] (versus {n_base:,} if exceptions were ignored, "
             f"a difference of {n_base - len(act):,}).")
    if len(act):
        ro = g.t("routes.txt").set_index("route_id")
        names = sorted({ro.loc[r].route_short_name + (" (" + ro.loc[r].route_long_name + ")" if ro.loc[r].route_long_name else "")
                        for r in act.route_id.unique()})
        g.R.fact(f"Routes of the remaining trips: {'; '.join(names[:8])}{' ...' if len(names) > 8 else ''}.")
    changes = [f"removes service {s} (exception_type 2)" for s in sorted(sv["removed"])] + \
              [f"adds service {s} (exception_type 1)" for s in sorted(sv["added"])]
    if changes and rem:
        svc = (f"only service {rem[0]} remains" if len(rem) == 1 else f"services {', '.join(rem)} remain")
        g.R.answer(f"On {nice_date(d)}, calendar_dates.txt {' and '.join(changes)}, so after exceptions {svc}, giving "
                   f"{len(act):,} active trip IDs.")
        g.R.answer(f"Using the ordinary {DAYS[d.weekday()].title()} flags and ignoring exceptions would select services "
                   f"{_and(sorted(sv['base']))}, giving {n_base:,} trip IDs, which is {n_base - len(act):,} more than the "
                   f"{len(act):,} trip IDs actually active.")
    _calendar_note(g)


def h_end_date(g) -> None:
    cal, tr = g.t("calendar.txt"), g.t("trips.txt")
    end = cal.end_date.max()
    last = cal[cal.end_date == end]
    dend = date(int(end[:4]), int(end[4:6]), int(end[6:]))
    e = g.ev("calendar.txt", f"column end_date, service_id {', '.join(last.service_id)}", f"latest end_date {end}")
    g.R.fact(f"The latest end_date in calendar.txt is {end} ({nice_date(dend)}), "
             f"held by {len(last)} of {len(cal)} service_ids: {', '.join(svc_line(g, s) for s in last.service_id)} [{e}].")
    early = cal[cal.end_date < end]
    g.R.fact(f"The other {len(early)} service_ids end earlier ({', '.join(sorted(early.end_date.unique()))}), and every "
             "service runs only on its flagged weekdays inside its own window.")
    ro = g.t("routes.txt")
    r_last = set(tr[tr.service_id.isin(last.service_id)].route_id)
    miss = ro[~ro.route_id.isin(r_last)]
    mrep = miss[_is_repl(miss)]
    other = miss[~miss.route_id.isin(mrep.route_id)]
    e1 = g.ev("trips.txt", f"route_id and service_id; services ending {end}", f"{len(r_last)} of {len(ro)} routes have such trips")
    g.R.fact(f"Only {len(r_last)} of {len(ro)} routes have any trips on the services that reach {end} [{e1}]; "
             f"{len(miss)} routes have trips only on earlier-ending services: {len(mrep)} replacement-bus routes"
             + (f" and {', '.join(f'{r.route_long_name or r.route_short_name} ({r.route_id})' for r in other.itertuples())}"
                if len(other) else "") + ".")
    cd = g.t("calendar_dates.txt")
    rem = cd[cd.exception_type == "2"]
    e2 = g.ev("calendar_dates.txt", "all rows, exception_type=2", f"{len(rem)} service removals")
    g.R.fact(f"calendar_dates.txt also removes services on {len(rem)} service-dates (e.g. "
             + ", ".join(f"{r.service_id} on {r.date}" for r in rem.head(3).itertuples()) + f") [{e2}].")
    sv, act = active(g, dend)
    g.R.fact(f"On the end date itself ({nice_date(dend)}) {len(act):,} trips on {act.route_id.nunique()} of {len(ro)} routes are "
             f"active. So no: the end date does not mean every route runs on every date up to then.")
    if len(miss) or len(rem) or len(early):
        g.R.answer(f"The latest end_date in calendar.txt is {end} ({nice_date(dend)}).")
        why = [f"{len(early)} of the {len(cal)} service_ids end earlier" if len(early) else "",
               f"calendar_dates.txt removes services on {len(rem)} service-dates" if len(rem) else ""]
        g.R.answer("No, that does not mean every route runs on every date up to then: "
                   + _and(["each service runs only on its flagged weekdays inside its own window"] + [w for w in why if w])
                   + ".")
        if len(miss):
            who = (f"{len(mrep)} replacement-bus routes" if len(mrep) else "") + (
                (" and " if len(mrep) else "") + ", ".join(r.route_long_name or r.route_short_name for r in other.itertuples())
                if len(other) else "")
            g.R.answer(f"Only {len(r_last)} of the {len(ro)} routes have any trips on services that reach {end}; the other "
                       f"{len(miss)} ({who}) do not.")
    _calendar_note(g)


def h_overnight(g) -> None:
    T = trips_idx(g)
    ids, sent = pick(g, TRIP_RE, set(T.index))
    if not ids:
        return
    tid = ids[0]
    t = T.loc[tid]
    d = service_day(g, sent)
    st = g.t("stop_times.txt")
    rows = st[st.trip_id == tid].assign(seq=lambda x: x.stop_sequence.astype(int)).sort_values("seq")
    first, last = rows.iloc[0], rows.iloc[-1]
    dest_ids = [s for s in re.findall(r"stop (\w+)", sent) if s in set(rows.stop_id)]
    dest = rows[rows.stop_id == dest_ids[0]].iloc[-1] if dest_ids else last
    g.R.fact(f"Trip {tid} ({trip_route(g, t)}, headsign \"{t.trip_headsign}\") uses service_id {svc_line(g, t.service_id)}.")
    if d:
        g.R.fact(f"Service day {nice_date(d)}: the trip is {is_active(g, t, d)}.")
        nxt = d + timedelta(days=1)
        g.R.fact(f"On the next calendar date, {nice_date(nxt)}, the same trip_id is {is_active(g, t, nxt)}. Times "
                 "past 24:00 belong to the service day on which the trip starts, so filter on that service day, "
                 "not on the date the clock reaches.")
    e1 = g.ev("stop_times.txt", f"trip_id={tid}, stop_sequence={first.stop_sequence}, departure_time",
              f"first stop {first.stop_id} departs {first.departure_time}")
    e2 = g.ev("stop_times.txt", f"trip_id={tid}, stop_sequence={dest.stop_sequence}, arrival_time",
              f"stop {dest.stop_id} arrives {dest.arrival_time}")
    a0, a1 = gtfs_secs(first.departure_time), gtfs_secs(dest.arrival_time)
    g.R.fact(f"First position (stop_sequence {first.stop_sequence}): stop {first.stop_id} "
             f"({g.stops.loc[first.stop_id].stop_name}) departure_time {first.departure_time} [{e1}]. "
             f"{'Last' if dest is last else 'Destination'} position (stop_sequence {dest.stop_sequence}): stop "
             f"{dest.stop_id} ({g.stops.loc[dest.stop_id].stop_name}) arrival_time {dest.arrival_time} [{e2}].")
    g.R.fact(f"Scheduled end-to-end time = {dest.arrival_time} - {first.departure_time} = {dur(a1 - a0)} "
             f"= {a1 - a0} seconds.")
    if d:
        for label, secs in (("departure", a0), ("arrival", a1)):
            loc, utc = civil(d, secs, g.tz)
            nd = (loc.date() - d).days
            g.R.fact(f"{label.title()} {hms(secs)} on service day {d.isoformat()} = local {g.tz} time "
                     f"{loc.strftime('%H:%M:%S')} on {nice_date(loc.date())} ({loc.tzname()}, UTC{loc.strftime('%z')[:3]}:"
                     f"{loc.strftime('%z')[3:]}); {'the following calendar date' if nd == 1 else 'the same calendar date' if nd == 0 else f'{nd} days later'}. "
                     f"In UTC: {utc.strftime('%Y-%m-%d %H:%M:%S')} UTC ({nice_date(utc.date())}).")
        _overnight_answer(g, t, d, first, dest, a0, a1)
    g.note_guide(r"beyond ?24", r"agency time zone")


def _overnight_answer(g, t, d, first, dest, a0, a1) -> None:
    loc, utc = civil(d, a1, g.tz)
    off = loc.strftime("%z")
    zone = f"{loc.tzname()}, UTC{off[:3]}:{off[3:]}"
    dname = g.stops.loc[dest.stop_id].stop_name
    row = f"arrival_time {dest.arrival_time} at stop {dest.stop_id}, {dname}, on service day {nice_date(d)}"
    nd = (loc.date() - d).days
    if re.search(r"\butc\b", g.text):
        g.R.answer(f"The destination row, {row}, corresponds to {utc.strftime('%H:%M:%S')} UTC on "
                   f"{nice_date(utc.date())}.")
        g.R.answer(f"That is {loc.strftime('%H:%M:%S')} local {g.tz} time ({zone}) on {nice_date(loc.date())}.")
    elif re.search(r"end-to-end|how long|duration", g.text):
        fname = g.stops.loc[first.stop_id].stop_name
        g.R.answer(f"Trip {t.trip_id} departs stop {first.stop_id} ({fname}) at {first.departure_time} and arrives at stop "
                   f"{dest.stop_id} ({dname}) at {dest.arrival_time}, so the scheduled end-to-end trip is "
                   f"{say_dur(a1 - a0)}.")
        if nd >= 1:
            g.R.answer(f"Yes, the arrival falls on the following calendar date: {loc.strftime('%H:%M:%S')} local time on "
                       f"{nice_date(loc.date())}, because hours beyond 24 extend the service day of {nice_date(d)}.")
        else:
            g.R.answer(f"No, the arrival is on the same calendar date, {nice_date(loc.date())}, at "
                       f"{loc.strftime('%H:%M:%S')} local time.")
    elif re.search(r"sunday|monday|tuesday|wednesday|thursday|friday|saturday|service day|filter", g.text):
        on = active_bool(g, t, d)
        nxt_on = active_bool(g, t, d + timedelta(days=1))
        g.R.answer(f"They should check service day {nice_date(d)}, not {nice_date(d + timedelta(days=1))}: times beyond "
                   "24:00 belong to the service day on which the trip starts.")
        g.R.answer(f"Trip {t.trip_id} (service_id {t.service_id}) is {'active' if on else 'not active'} on "
                   f"{nice_date(d)}, and it is {'also active' if nxt_on else 'not active'} on the next calendar date.")
    elif re.search(r"calendar date|clock|meet", g.text) and nd >= 1:
        g.R.answer(f"{dest.arrival_time} on service day {nice_date(d)} means {nice_date(loc.date())} at "
                   f"{loc.strftime('%H:%M')} local {g.tz} time ({zone}), because hours beyond 24 extend the service day "
                   "on which the trip started.")
