"""Seremban GTFS static archives (one per operator), read in memory from the zip, plus a two-leg planner.

Times are GTFS service-day times: 24:06:00 is 00:06 the next calendar morning of the same service day.
"""
from __future__ import annotations

import io
import zipfile
from datetime import date
from functools import lru_cache

import pandas as pd

DAYS = ("monday", "tuesday", "wednesday", "thursday", "friday", "saturday", "sunday")


@lru_cache(maxsize=None)
def feed(path: str) -> dict:
    """member name without .txt -> DataFrame of strings."""
    with zipfile.ZipFile(path) as z:
        return {n[:-4]: pd.read_csv(io.BytesIO(z.read(n)), dtype=str, keep_default_na=False, encoding="utf-8-sig")
                for n in z.namelist() if n.endswith(".txt")}


def mins(t: str) -> int:
    h, m, *s = (int(x) for x in t.strip().split(":"))
    return h * 60 + m


def hhmm(m: int) -> str:
    s = f"{m // 60:02d}:{m % 60:02d}"
    return s + (f" (= {(m // 60) % 24:02d}:{m % 60:02d} next calendar day)" if m >= 1440 else "")


def active_services(f: dict, d: date) -> set:
    """service_ids running on d: calendar weekday flag and start/end range, then calendar_dates exceptions."""
    ymd = d.strftime("%Y%m%d")
    out = set()
    cal = f.get("calendar")
    if cal is not None:
        for _, r in cal.iterrows():
            if r[DAYS[d.weekday()]] == "1" and r.start_date <= ymd <= r.end_date:
                out.add(r.service_id)
    cd = f.get("calendar_dates")
    if cd is not None:
        for _, r in cd[cd.date == ymd].iterrows():
            (out.add if r.exception_type == "1" else out.discard)(r.service_id)
    return out


@lru_cache(maxsize=None)
def timetable(path: str) -> pd.DataFrame:
    """stop_times joined to trips, routes and stops, with integer minutes, sorted by trip and sequence."""
    f = feed(path)
    st = f["stop_times"].copy()
    st["seq"] = st.stop_sequence.astype(int)
    st["arr"] = st.arrival_time.map(mins)
    st["dep"] = st.departure_time.map(mins)
    st = st.merge(f["trips"], on="trip_id").merge(f["routes"][["route_id", "route_short_name", "route_long_name"]],
                                                  on="route_id", how="left")
    st = st.merge(f["stops"][["stop_id", "stop_name"]], on="stop_id", how="left")
    st["name"] = st.stop_name.str.strip().str.upper()
    return st.sort_values(["trip_id", "seq"]).reset_index(drop=True)


def legs(feeds: dict, origin: set, dest: set, d: date, routes: set | None = None) -> list[dict]:
    """Every scheduled ride from a stop named in origin to a later stop named in dest, on service day d.

    feeds: label -> path. Boarding needs pickup_type != 1, alighting drop_off_type != 1. Per trip the first
    reachable destination stop is used, boarding at the last origin stop before it.
    """
    out = []
    for label, path in feeds.items():
        tt = timetable(path)
        tt = tt[tt.service_id.isin(active_services(feed(path), d))]
        if routes:
            tt = tt[tt.route_id.isin(routes)]
        cand = tt[tt.name.isin(origin | dest)]
        for trip, g in cand.groupby("trip_id", sort=False):
            board = None
            for _, r in g.iterrows():
                if r["name"] in dest and board is not None and r.drop_off_type != "1":
                    out.append({"feed": label, "trip": trip, "route": r.route_id, "dir": r.direction_id,
                                "o_stop": board.stop_id, "o_seq": board.seq, "dep": board.dep,
                                "d_stop": r.stop_id, "d_seq": r.seq, "arr": r.arr, "o_name": board["name"],
                                "d_name": r["name"], "long": r.route_long_name})
                    break
                if r["name"] in origin and r.pickup_type != "1":
                    board = r
    return sorted(out, key=lambda x: (x["dep"], x["arr"]))


def plan(feeds: dict, a: set, b: set, c: set, d: date, t0: int, transfer: int, late: dict | None = None) -> list:
    """Itineraries a -> c (direct) or a -> b -> c, departing at or after t0; returns [(arr, [legs])] best first.

    late: {(route, scheduled dep at a) -> minutes} delays applied to that leg's arrival.
    """
    late = late or {}

    def arr(lg):
        return lg["arr"] + late.get((lg["route"], lg["dep"]), 0)

    its = [(arr(l1), [l1]) for l1 in legs(feeds, a, c, d) if l1["dep"] >= t0]
    second = legs(feeds, b, c, d)
    for l1 in legs(feeds, a, b, d):
        if l1["dep"] < t0:
            continue
        ok = [l2 for l2 in second if l2["dep"] >= arr(l1) + transfer and l2["trip"] != l1["trip"]]
        if ok:
            l2 = min(ok, key=lambda x: (arr(x), x["dep"]))
            its.append((arr(l2), [l1, l2]))
    # earliest arrival, then latest departure, then fewest legs
    return sorted(its, key=lambda it: (it[0], -it[1][0]["dep"], len(it[1])))
