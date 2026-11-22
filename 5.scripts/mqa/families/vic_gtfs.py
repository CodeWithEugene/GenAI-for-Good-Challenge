"""Transport Victoria metropolitan GTFS schedule snapshot (agency, routes, trips, stop_times, stops, shapes,
calendar, calendar_dates, transfers, pathways, levels) plus the organisers' ReadingGuide.txt.

Every value comes from the files at run time; parameters (trip ids, stop ids, dates, clock times, buffers,
radii) are parsed from the question, its Context and the other Contexts of the same case.
"""
from __future__ import annotations

import re
from datetime import datetime
from functools import cached_property
from zoneinfo import ZoneInfo

from ..core import Question, Retrieval, Sources, has, manifest, norm
from . import _vic_gtfs_service as svc
from . import _vic_gtfs_station as stn
from ._vic_gtfs_data import case_contexts, table

FEED = ("stop_times.txt", "pathways.txt", "transfers.txt", "stops.txt", "trips.txt", "calendar.txt")
GUIDE = "ReadingGuide.txt"


def match(q: Question) -> bool:
    S = Sources(q.source_ids)
    return all(S.has(f) for f in FEED)


class G:
    """Per-question handle: sources, retrieval, parsed text and cached tables."""

    def __init__(self, q: Question, S: Sources, R: Retrieval):
        self.q, self.S, self.R = q, S, R
        self.text = norm(q.question)
        self.own = q.context

    @cached_property
    def case(self) -> str:
        return case_contexts(self.q)

    def t(self, name: str):
        return table(str(self.S.path(name)))

    def path(self, name: str) -> str:
        return str(self.S.path(name))

    def ev(self, name: str, loc: str, claim: str) -> str:
        return self.R.ev(self.S.sid(name), loc, claim)

    @cached_property
    def stops(self):
        return self.t("stops.txt").set_index("stop_id", drop=False)

    @cached_property
    def year(self) -> int:
        m = re.search(r"dates are in (20\d\d)", self.own + " " + self.case)
        return int(m.group(1)) if m else int(self.t("calendar.txt").start_date.min()[:4])

    @cached_property
    def tz(self) -> str:
        return self.t("agency.txt").agency_timezone.iloc[0]

    def guide(self, pattern: str) -> str:
        """The ReadingGuide sentence matching pattern, quoted with an evidence tag ('' if absent)."""
        if not self.S.has(GUIDE):
            return ""
        raw = self.S.text(GUIDE)
        text = re.sub(r"([a-z])(\d)", r"\1 \2", re.sub(r"(\d)([A-Za-z])", r"\1 \2", raw))
        n, sec = 0, "opening paragraph"
        for s in re.split(r"(?<=\.)\s+|\):\s*|(?<=assumptions):\s*|(?<=\)):\s*", text):
            s = s.strip()
            head = re.match(r"(Reading conventions|Study assumptions)", s)
            if head:
                sec, n = head.group(1), 0
                continue
            n += 1
            if re.search(pattern, s, re.I):
                tag = self.ev(GUIDE, f"{sec}, sentence {n}", s[:85])
                return f'ReadingGuide.txt ({sec}, sentence {n}): "{s}" [{tag}]'
        return ""

    def note_guide(self, *patterns: str) -> None:
        for p in patterns:
            g = self.guide(p)
            if g and g not in self.R.notes:
                self.R.note(g)


def h_agency(g: G) -> None:
    a = g.t("agency.txt").iloc[0]
    pub = manifest()[g.S.sid("agency.txt")].get("Publisher", "")
    e = g.ev("agency.txt", f"agency_id={a.agency_id}, agency_name and agency_timezone",
             f"agency_name={a.agency_name}; agency_timezone={a.agency_timezone}")
    g.R.fact(f"agency.txt names the agency (publisher of the service data) as \"{a.agency_name}\" "
             f"(agency_url {a.agency_url.split('?')[0]}); its agency_timezone is {a.agency_timezone} [{e}].")
    if pub:
        g.R.fact(f"The source manifest lists the publisher of these feed files as: {pub}.")
    if "stop_timezone" not in g.t("stops.txt").columns:
        g.R.fact(f"stops.txt has no stop_timezone column, so every stop time uses the agency time zone "
                 f"{a.agency_timezone}.")
    cal = g.t("calendar.txt")
    offs = sorted({datetime.strptime(d, "%Y%m%d").replace(hour=12, tzinfo=ZoneInfo(a.agency_timezone)).strftime("%Z (UTC%z)")
                   for d in (cal.start_date.min(), cal.end_date.max())})
    offs = [re.sub(r"([+-]\d\d)(\d\d)\)$", r"\1:\2)", o) for o in offs]
    g.R.fact(f"Stop times are local clock times in {a.agency_timezone}; over the calendar span "
             f"{cal.start_date.min()}-{cal.end_date.max()} that zone is at {' / '.join(offs)}.")
    if len(g.t("agency.txt")) == 1:
        g.R.answer(f"agency.txt names {a.agency_name} as the agency of this feed"
                   + (f" (the source manifest lists the publisher as {pub})" if pub else "") + ".")
        g.R.answer(f"Its stop times should be read in the agency time zone, {a.agency_timezone}, as the reading guide "
                   f"instructs; over the feed's calendar span that zone is at {' / '.join(offs)}.")
    g.note_guide(r"agency time zone")


def h_fares(g: G) -> None:
    a = g.t("agency.txt").iloc[0]
    e = g.ev("agency.txt", f"agency_id={a.agency_id}, agency_fare_url", "agency_fare_url is a web link only")
    names = g.S.names()
    g.R.fact(f"No: the snapshot cannot price a ticket. agency_fare_url is only a web address "
             f"({a.agency_fare_url.split('?')[0]}), not a fare amount or pricing table [{e}].")
    g.R.fact(f"The supplied files are {', '.join(names)}; none is a fare table (no fare_attributes.txt, "
             f"fare_rules.txt, fare_products.txt or fare_leg_rules.txt), and "
             "no supplied table has a price, amount or currency column.")
    g.R.note("A fare would have to come from the external page behind the URL, which is outside the supplied "
             "snapshot and is not a computable table.")
    priced = [n for n in names if re.search(r"fare", n, re.I)] + [
        f"{n}.{c}" for n in names if n.endswith(".txt") and n not in (GUIDE, "shapes.txt", "stop_times.txt")
        for c in g.t(n).columns if re.search(r"price|amount|currency", c, re.I)]
    if not priced:
        g.R.answer(f"No. The agency_fare_url in agency.txt is only a web link ({a.agency_fare_url.split('?')[0]}), not a "
                   "fare amount or pricing table.")
        g.R.answer("The supplied snapshot has no fare files (such as fare_attributes.txt or fare_rules.txt) and no price, "
                   "amount or currency column, so a ticket price cannot be calculated from it alone.")


def h_static(g: G) -> None:
    names = g.S.names()
    e = g.ev("stop_times.txt", "columns arrival_time, departure_time", "scheduled times only")
    g.R.fact(f"No. The feed is a static GTFS schedule: stop_times.txt holds planned arrival_time/"
             f"departure_time values only [{e}]; there is no real-time, delay, vehicle-position or "
             f"service-alert file among the supplied files ({', '.join(names)}).")
    p = g.t("pathways.txt")
    e2 = g.ev("pathways.txt", "columns " + ", ".join(p.columns), "no operating-status field for lifts")
    g.R.fact(f"pathways.txt records lifts (pathway_mode 5: {int((p.pathway_mode == '5').sum())} records) with "
             f"fixed traversal times, but has no column for whether a lift is working at a given time [{e2}].")
    g.R.fact("So the feed cannot confirm that a train will actually arrive on time, or that lifts are running "
             "at that time; it gives only the timetable and the modelled station layout.")
    rt = [n for n in names if re.search(r"realtime|real_time|alert|vehicle|position|update", n, re.I)]
    status = [c for c in p.columns if re.search(r"status|operat|available", c, re.I)]
    if not rt and not status:
        g.R.answer("No. This is a static GTFS schedule: stop_times.txt gives only planned arrival and departure times, "
                   "and the snapshot has no real-time, delay or service-alert data.")
        g.R.answer("pathways.txt lists lifts with fixed traversal times but has no field saying whether a lift is "
                   "working, and the reading guide says model routes are not physical-accessibility or real-time "
                   "guarantees.")
    g.note_guide(r"not physical-accessibility or real-time")


def h_shapes(g: G) -> None:
    sh = table(g.path("shapes.txt"), ("shape_id",))
    n, k = len(sh), sh.shape_id.nunique()
    e = g.ev("shapes.txt", "all data rows, column shape_id", f"{n:,} point rows; {k:,} distinct shape_id")
    g.R.fact(f"shapes.txt has {n:,} coordinate records (data rows, header excluded) and {k:,} distinct "
             f"shape_id values [{e}].")
    tr = g.t("trips.txt")
    used = tr.shape_id[tr.shape_id != ""].nunique()
    g.R.fact(f"trips.txt references {used:,} distinct shape_id values: shapes are the drawn paths that trips "
             "follow, one ordered point sequence per shape_id (shape_pt_sequence, shape_dist_traveled).")
    st = g.t("stops.txt")
    e2 = g.ev("stops.txt", "all data rows", f"{len(st):,} location records")
    g.R.fact(f"No: the shape points are not station locations. Locations are the {len(st):,} records of "
             f"stops.txt [{e2}]; shapes.txt has no stop_id or location_type column.")
    with open(g.path("shapes.txt"), encoding="utf-8-sig") as f:
        header = f.readline()
    if not re.search(r"\b(stop_id|location_type)\b", header):
        g.R.answer(f"shapes.txt has {n:,} coordinate records and {k:,} distinct shape IDs.")
        g.R.answer("No, they are not additional station locations: the reading guide says shape points describe "
                   f"vehicle alignments (the paths trips follow), while locations are the {len(st):,} records of "
                   "stops.txt.")
    g.note_guide(r"shape points")


def h_overview(g: G) -> None:
    rows = []
    for n in g.S.names():
        if n.endswith(".txt") and n != GUIDE:
            df = table(g.path(n), ("shape_id",)) if n == "shapes.txt" else g.t(n)
            rows.append(f"{n} {len(df):,} rows")
    g.R.fact("Feed tables (data rows): " + "; ".join(rows) + ".")
    cal = g.t("calendar.txt")
    e = g.ev("calendar.txt", "start_date and end_date", f"{cal.start_date.min()} to {cal.end_date.max()}")
    g.R.fact(f"calendar.txt service windows run from {cal.start_date.min()} to {cal.end_date.max()} "
             f"({len(cal)} service_ids) [{e}].")
    a = g.t("agency.txt").iloc[0]
    g.R.fact(f"Agency: {a.agency_name}; time zone {a.agency_timezone}.")
    g.note_guide(r"weekday/service windows", r"beyond ?24", r"Location types", r"Empty numeric",
                 r"Pathway modes", r"not physical-accessibility")


ROUTES = [
    (r"fare|ticket|price", h_fares),
    (r"actually arrive|real[- ]?time|delay|lifts? (are|is) running|ridership|crowd", h_static),
    (r"time ?zone|who publishes|publisher", h_agency),
    (r"shapes\.txt|shape id|coordinate records", h_shapes),
    (r"wheelchair_boarding|station-level flag|parent record|inherit", stn.h_inherit),
    (r"within \d+ ?(m|metres|meters)\b", stn.h_radius),
    (r"fastest|which entrance wins", stn.h_route),
    (r"closest|nearest|straight line", stn.h_nearest),
    (r"level index|indices|metre drop", stn.h_levels),
    (r"break down stops|stops\.txt|boarding platforms", stn.h_stops),
    (r"min_transfer_time", svc.h_transfer_empty),
    (r"traversal_time is zero|zero values", stn.h_zero),
    (r"bidirectional|walking-only|same route time|each direction|without stairs|mode restrictions|"
     r"lift links|time budget|latest start|step-free", stn.h_route),
    (r"route_type", svc.h_route_type),
    (r"remain on board|through pair|in-seat|stay on board", svc.h_through),
    (r"how many .*(bicycle|bike)|(bicycle|bike).*how many", svc.h_bike_count),
    (r"bicycle|bike|wheelchair flag", svc.h_trip_attrs),
    (r"latest end date|end date", svc.h_end_date),
    (r"boxing day|christmas|holiday|exception|as an ordinary", svc.h_day_exception),
    (r"trip table|how many trip ids|trip ids", svc.h_trip_count),
    (r"utc|27:|\d\d:\d\d.*(date|clock)|meeting this train|service day|sunday|end-to-end|overnight|arrival",
     svc.h_overnight),
]


def retrieve(q: Question, S: Sources, R: Retrieval) -> None:
    g = G(q, S, R)
    for pat, fn in ROUTES:
        if has(q.question, pat):
            fn(g)
            if R.facts:
                return
    h_overview(g)
