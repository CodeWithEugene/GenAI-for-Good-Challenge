"""Seremban GTFS (two operator archives) plus Delft 3DBAG CityJSON pages, shipped together with SourceGuide.md.

Transport questions go to the GTFS handlers, building questions to the 3DBAG handlers. Every value is read
from the files at run time; stop names, times, routes, dates, thresholds and building ids come from the
question and Context text.
"""
from __future__ import annotations

import re
from datetime import timedelta

from ..core import Question, Retrieval, Sources, has
from . import _seremban_3dbag_bag as bag
from . import _seremban_3dbag_bus as bus
from . import _seremban_3dbag_gtfs as gt


def match(q: Question) -> bool:
    S = Sources(q.source_ids)
    return S.has("seremban_a.zip") or S.has("3dbag_page_a.json")


def _guide(b, pat, claim):
    g = bag.guide_sentence(b.S, b.R, pat, claim)
    if g:
        b.R.note(f"SourceGuide: \"{g[0]}\" [{g[1]}]")


def stops(b):
    import pandas as pd
    fr = {n: gt.feed(p)["stops"] for n, p in b.feeds.items()}
    al = pd.concat(fr.values())
    rows = " + ".join(f"{len(d):,} in {n}" for n, d in fr.items())
    names = list(fr)
    shared = set(fr[names[0]].stop_id) & set(fr[names[-1]].stop_id) if len(names) == 2 else set()
    u = al.drop_duplicates("stop_id")
    tags = [b.ev(n, "stops.txt, stop_id column", f"{len(d):,} stop rows") for n, d in fr.items()]
    b.R.fact(f"Concatenated stops.txt rows = {len(al):,} ({rows}) [{'] ['.join(tags)}]; distinct stop_id values = "
             f"{u.stop_id.nunique():,}, because {len(shared):,} stop_ids appear in both archives "
             f"({len(al):,} - {len(shared):,} = {len(al) - len(shared):,}).")
    same = al[al.stop_id.isin(shared)].drop_duplicates().stop_id.duplicated().sum() == 0
    if shared:
        b.R.fact(f"The shared stop_ids carry {'identical' if same else 'differing'} name and coordinates in both files, "
                 "so they are the same stop records listed twice, not different stops.")
    xy = u[["stop_lat", "stop_lon"]].drop_duplicates().shape[0]
    ex = u.groupby(["stop_name", "stop_lat", "stop_lon"]).stop_id.apply(list)
    ex = ex[ex.map(len) > 1]
    eg = f" e.g. {ex.index[0][0]}: {', '.join(ex.iloc[0][:4])}" if len(ex) else ""
    pcol = "parent_station" in al.columns and (al.parent_station.str.strip() != "").any()
    if len(names) == 2 and not pcol and xy < u.stop_id.nunique():
        b.ev(names[-1], f"stops.txt, stop_id values also present in {names[0]} stops.txt (e.g. {min(shared)})",
             f"{len(shared):,} shared stop_ids; {len(al):,} - {len(shared):,} = {u.stop_id.nunique():,} distinct stop_ids")
        for n, d in fr.items():
            b.ev(n, "stops.txt, columns stop_lat, stop_lon and parent_station",
                 f"{d[['stop_lat', 'stop_lon']].drop_duplicates().shape[0]:,} distinct coordinate pairs in this file "
                 f"({xy:,} across both files); parent_station empty in all {len(d):,} rows")
        n, grp = max(((n, d.groupby(["stop_name", "stop_lat", "stop_lon"]).stop_id.apply(list)) for n, d in fr.items()),
                     key=lambda t: t[1].map(len).max())
        ids, (nm, lat, lon) = max(grp, key=len), grp.map(len).idxmax()
        b.ev(n, f"stops.txt, rows with stop_id {', '.join(ids[:12])}",
             f"{len(ids)} stop_ids named {nm} share stop_lat {lat}, stop_lon {lon}")
    b.R.fact(f"Verdict: No, {u.stop_id.nunique():,} is a count of stop_id records, not physical stops. Many ids are "
             f"directional or bay variants sharing one name and point ({xy:,} distinct coordinate pairs, "
             f"{u.stop_name.nunique():,} distinct names;{eg}); parent_station is "
             f"{'used' if pcol else 'empty for every row'}, so the feed defines no grouping into physical stops.")
    if len(names) == 2 and not pcol and xy < u.stop_id.nunique():
        b.R.answer(f"The {len(al):,} concatenated stops.txt rows ({rows}) represent {u.stop_id.nunique():,} distinct "
                   f"stop IDs, because {len(shared):,} stop IDs appear in both archives with "
                   f"{'identical' if same else 'differing'} attributes.")
        b.R.answer("No, that is not the number of physical bus stops: many IDs are directional or bay variants with the "
                   f"same name and coordinates (only {xy:,} distinct coordinate pairs), and parent_station is empty, so "
                   "the feed does not group stop IDs into physical stops.")


def routes(b, answer=False):
    ids = {n: list(gt.feed(p)["routes"].route_id) for n, p in b.feeds.items()}
    names = list(ids)
    for n in names:
        tag = b.ev(n, "routes.txt, route_id column", f"{len(ids[n])} routes: {', '.join(ids[n])}"[:90])
        ag = gt.feed(b.feeds[n])["agency"].agency_name.iloc[0]
        b.R.fact(f"{n} (agency {ag}): {len(ids[n])} route_ids: {', '.join(ids[n])} [{tag}].")
    if len(names) == 2:
        a, c = set(ids[names[0]]), set(ids[names[1]])
        b.R.fact(f"Verdict: No, operator A alone is not the complete package. {names[1]} adds {len(c - a)} route_ids not "
                 f"in {names[0]} (overlap {len(a & c)}); combined total {len(a | c)} distinct route_ids.")
    _guide(b, r"two separate operators", "Seremban uses two separate operators/endpoints")
    if len(names) == 2 and answer:
        ag = [gt.feed(b.feeds[n])["agency"].agency_name.iloc[0] for n in names]
        if c - a:
            b.R.answer(f"No. Operator A ({names[0]}, {ag[0]}) has {len(a)} route IDs, and operator B ({names[1]}, "
                       f"{ag[1]}) contributes {len(c - a)} additional route IDs not in A (overlap {len(a & c)}), for "
                       f"{len(a | c)} distinct route IDs in the package.")
            if any("separate operators" in n for n in b.R.notes):
                b.R.answer("The SourceGuide notes that Seremban uses two separate operators/endpoints.")
        else:
            b.R.answer(f"Yes. Operator B ({names[1]}) adds no route IDs beyond the {len(a)} in operator A ({names[0]}).")


def calendar(b, answer=False):
    for n, p in b.feeds.items():
        cal = gt.feed(p)["calendar"]
        for _, r in cal.iterrows():
            flags = "".join(r[d] for d in gt.DAYS)
            tag = b.ev(n, f"calendar.txt, service_id={r.service_id}",
                       f"days {flags}, start_date {r.start_date}, end_date {r.end_date}")
            b.R.fact(f"{n} calendar.txt service_id {r.service_id}: monday-sunday flags {flags}, start_date "
                     f"{r.start_date}, end_date {r.end_date} [{tag}]; calendar_dates.txt "
                     f"{'present' if 'calendar_dates' in gt.feed(p) else 'absent'}.")
    nxt = b.day + timedelta(days=1)
    on = {n: gt.active_services(gt.feed(p), nxt) for n, p in b.feeds.items()}
    b.R.fact(f"Verdict: No. The weekday flags only apply inside start_date-end_date; the service is valid on "
             f"{b.day_txt()} only. Tomorrow ({nxt:%A} {nxt.day} {nxt:%B %Y}) is outside that range, so "
             f"{'no' if not any(on.values()) else 'some'} service is defined for it in these archives.")
    _guide(b, r"historical scheduled snapshots", "historical scheduled snapshots, not real-time predictions")
    if answer and not any(on.values()):
        rows = [r for p in b.feeds.values() for _, r in gt.feed(p)["calendar"].iterrows()]
        rng = {(r.start_date, r.end_date) for r in rows}
        allon = all("".join(r[d] for d in gt.DAYS) == "1111111" for r in rows)
        nocd = all("calendar_dates" not in gt.feed(p) for p in b.feeds.values())
        if len(rng) == 1 and allon:
            sd, ed = next(iter(rng))
            b.R.answer(f"No. calendar.txt in {' and '.join(b.feeds)} has all seven day flags set to 1, but start_date "
                       f"{sd} and end_date {ed} limit service to {b.day_txt() if sd == ed else sd + '-' + ed}.")
            b.R.answer(f"Tomorrow ({nxt:%A} {nxt.day} {nxt:%B %Y}) is outside that range"
                       + (" and there is no calendar_dates.txt" if nocd else "")
                       + ", so these timetables do not define any service for it; the feeds are historical scheduled "
                       "snapshots.")


def fares(b):
    has_f = {n: [k for k in gt.feed(p) if k.startswith("fare")] for n, p in b.feeds.items()}
    b.R.fact(bus.members(b) + ".")
    b.R.fact("No fare_attributes.txt, fare_rules.txt or other fare file is in either archive, so the journey price "
             "cannot be stated from these files." if not any(has_f.values()) else f"Fare files: {has_f}.")
    b.R.fact("Verdict: No, a missing fare file does not mean the trip is free; GTFS fare files are optional, so the "
             "feed is simply silent on price. Check the operators' published fares.")
    _guide(b, r"historical scheduled snapshots", "feeds are historical scheduled snapshots")
    if not any(has_f.values()):
        b.R.answer("The cost cannot be determined from these files: neither " + " nor ".join(b.feeds) +
                   " contains fare_attributes.txt, fare_rules.txt or any other fare file.")
        b.R.answer("No, a missing fare file does not mean the journey is free; GTFS fare files are optional, so the "
                   "feed is simply silent on price.")


def access(b):
    cols = {n: (list(gt.feed(p)["trips"].columns), list(gt.feed(p)["stops"].columns)) for n, p in b.feeds.items()}
    for n, (tc, sc) in cols.items():
        tag = b.ev(n, "trips.txt and stops.txt header rows",
                   f"trips.txt: {', '.join(tc)}; stops.txt: {', '.join(sc)}")
        b.R.fact(f"{n}: trips.txt columns {', '.join(tc)}; stops.txt columns {', '.join(sc)} [{tag}].")
    found = any("wheelchair" in c for tc, sc in cols.values() for c in tc + sc)
    b.R.fact("Verdict: No, we cannot promise it. Neither archive has wheelchair_accessible (trips.txt) or "
             "wheelchair_boarding (stops.txt), so accessibility is unknown from these files, neither confirmed nor "
             "ruled out." if not found else "Wheelchair fields are present; see the columns above.")
    _guide(b, r"historical scheduled snapshots", "historical scheduled snapshots, not real-time")
    if not found:
        b.R.answer("No, we cannot promise a wheelchair-accessible bus from these files: neither " + " nor ".join(b.feeds)
                   + " has a wheelchair_accessible column in trips.txt or wheelchair_boarding in stops.txt.")
        b.R.answer("Accessibility for that journey is therefore unknown, neither confirmed nor ruled out.")


def overview(b):
    routes(b)
    for n, p in b.feeds.items():
        f = gt.feed(p)
        b.R.fact(f"{n}: {len(f['trips'])} trips, {len(f['stops'])} stops, {len(f['stop_times'])} stop_times rows.")
    calendar(b)


def transport(q, S, R):
    b = bus.Bus(q, S, R)
    t = b.qt
    if has(t, r"wheelchair|accessib|step-free"):
        access(b)
    elif has(t, r"\bcost|\bfare|price|free\b|ticket"):
        fares(b)
    elif has(t, r"tomorrow|weekday flags|calendar|another day|other days"):
        calendar(b, answer=True)
    elif has(t, r"stop ids?|stop count|physical (bus )?stops"):
        stops(b)
    elif has(t, r"routes?\b|route ids"):
        routes(b, answer=True)
    elif re.search(r"legs?:", b.ct) and (b.times() or has(t, r"late|delay")):
        bus.journey(b)
    elif has(t, r"first and last|first .* last") and len(b.places(q.question)) >= 2:
        bus.first_last(b)
    elif has(t, r"how many") and has(t, r"departure"):
        bus.window(b)
    elif b.routes() and len(b.places(q.question)) >= 2:
        bus.direct(b)
    else:
        overview(b)


def retrieve(q: Question, S: Sources, R: Retrieval) -> None:
    gtfs = S.has("seremban_a.zip") or S.has("seremban_b.zip")
    city = S.has("3dbag_page_a.json") or S.has("3dbag_page_b.json")
    text = q.question + " " + q.context
    is_bus = has(text, r"\bbus|gtfs|stop|route|timetable|depart|fare|journey|terminal|\bn\d{2}") or \
        q.domain == "transport"
    is_bld = has(text, r"building|roof|lod|3dbag|volume|panel|ridge|cityjson")
    if gtfs and (is_bus and not (is_bld and q.domain != "transport") or not city):
        transport(q, S, R)
    elif city:
        bag.retrieve(q, S, R)
