"""vic_gtfs readers and calculators: cached tables, service days, GTFS clock times, pathway graph, distances."""
from __future__ import annotations

import heapq
import re
from datetime import date, datetime, timedelta
from functools import lru_cache
from zoneinfo import ZoneInfo

import pandas as pd
from pyproj import Geod

from ..core import load_questions, norm

GEOD = Geod(ellps="WGS84")
DAYS = ["monday", "tuesday", "wednesday", "thursday", "friday", "saturday", "sunday"]
MONTHS = ["january", "february", "march", "april", "may", "june", "july", "august", "september",
          "october", "november", "december"]
MODES = {"1": "walkway", "2": "stairs", "3": "moving walkway", "4": "escalator", "5": "lift (elevator)",
         "6": "fare gate", "7": "exit gate"}
LOCTYPE = {"0": "stop/platform", "1": "station", "2": "entrance/exit", "3": "generic node", "4": "boarding area"}
STEP_FREE = {"1", "5", "6", "7"}


@lru_cache(maxsize=None)
def table(path: str, usecols: tuple | None = None) -> pd.DataFrame:
    """A GTFS text file with every column as string; blanks stay '' (empty is not zero)."""
    return pd.read_csv(path, dtype=str, keep_default_na=False, encoding="utf-8-sig",
                       usecols=list(usecols) if usecols else None)


def ymd(d: date) -> str:
    return d.strftime("%Y%m%d")


def nice_date(d: date) -> str:
    return f"{d.strftime('%A')} {d.day} {d.strftime('%B %Y')}"


def parse_dates(text: str, year: int) -> list[date]:
    """Dates named in text: '4 November 2026', 'November 4', 'Boxing Day', 'Christmas Day'."""
    t = norm(text)
    out = []
    for m in re.finditer(r"\b(\d{1,2})(?:st|nd|rd|th)? (" + "|".join(MONTHS) + r")(?: (\d{4}))?", t):
        out.append(date(int(m.group(3) or year), MONTHS.index(m.group(2)) + 1, int(m.group(1))))
    for m in re.finditer(r"\b(" + "|".join(MONTHS) + r") (\d{1,2})\b(?:,? (\d{4}))?", t):
        out.append(date(int(m.group(3) or year), MONTHS.index(m.group(1)) + 1, int(m.group(2))))
    if "boxing day" in t:
        out.append(date(year, 12, 26))
    if "christmas day" in t:
        out.append(date(year, 12, 25))
    if "new year's day" in t:
        out.append(date(year + 1, 1, 1))
    return list(dict.fromkeys(out))


def services_on(cal: pd.DataFrame, cdates: pd.DataFrame, d: date) -> dict:
    """Weekday/window services, then calendar_dates additions (1) and removals (2)."""
    k = ymd(d)
    base = set(cal[(cal[DAYS[d.weekday()]] == "1") & (cal.start_date <= k) & (cal.end_date >= k)].service_id)
    day = cdates[cdates.date == k]
    added = set(day[day.exception_type == "1"].service_id)
    removed = set(day[day.exception_type == "2"].service_id)
    return {"base": base, "added": added, "removed": removed, "final": (base | added) - removed}


def gtfs_secs(t: str) -> int:
    h, m, s = (int(x) for x in t.strip().split(":"))
    return h * 3600 + m * 60 + s


def hms(secs: int) -> str:
    sign = "-" if secs < 0 else ""
    secs = abs(int(secs))
    return f"{sign}{secs // 3600:02d}:{secs % 3600 // 60:02d}:{secs % 60:02d}"


def civil(service_day: date, secs: int, tz: str) -> tuple[datetime, datetime]:
    """GTFS time = seconds after 'noon minus 12h' of the service day in the agency zone -> (local, UTC)."""
    z = ZoneInfo(tz)
    ref = datetime(service_day.year, service_day.month, service_day.day, 12, tzinfo=z).astimezone(ZoneInfo("UTC"))
    utc = ref - timedelta(hours=12) + timedelta(seconds=secs)
    return utc.astimezone(z), utc


def dur(secs: int) -> str:
    m, s = divmod(int(secs), 60)
    return f"{int(secs)} s ({m} min {s} s)" if m else f"{int(secs)} s"


def say_dur(secs: int) -> str:
    """Answer wording: '330 seconds (5 minutes 30 seconds)'."""
    secs = int(secs)
    m, s = divmod(secs, 60)
    if not m:
        return f"{secs} second{'s' if secs != 1 else ''}"
    parts = f"{m} minute{'s' if m != 1 else ''}" + (f" {s} second{'s' if s != 1 else ''}" if s else "")
    return f"{secs:,} seconds ({parts})"


def mode_name(m: str) -> str:
    return MODES.get(m, f"mode {m}").split(" (")[0]


def geodist(lat1, lon1, lat2, lon2) -> float:
    return GEOD.inv(float(lon1), float(lat1), float(lon2), float(lat2))[2]


@lru_cache(maxsize=None)
def graph(path: str, modes: frozenset | None, all_bidir: bool = False) -> dict:
    """Directed adjacency {node: [(to, secs, mode, pathway_id, reversed)]}; reverse only is_bidirectional=1
    records (or every record when all_bidir). Blank traversal_time links are skipped (not zero)."""
    adj: dict = {}
    for r in table(path).itertuples(index=False):
        if (modes is not None and r.pathway_mode not in modes) or r.traversal_time == "":
            continue
        t = int(r.traversal_time)
        adj.setdefault(r.from_stop_id, []).append((r.to_stop_id, t, r.pathway_mode, r.pathway_id, False))
        if r.is_bidirectional == "1" or all_bidir:
            adj.setdefault(r.to_stop_id, []).append((r.from_stop_id, t, r.pathway_mode, r.pathway_id, True))
    return adj


def shortest(adj: dict, src: str, dst: str):
    """Dijkstra -> (seconds, [(from, to, secs, mode, pathway_id, reversed)]) or (None, [])."""
    best, prev, pq = {src: 0}, {}, [(0, src)]
    while pq:
        d, u = heapq.heappop(pq)
        if u == dst:
            break
        if d > best.get(u, 1e18):
            continue
        for v, t, mode, pid, rev in adj.get(u, ()):
            nd = d + t
            if nd < best.get(v, 1e18):
                best[v], prev[v] = nd, (u, v, t, mode, pid, rev)
                heapq.heappush(pq, (nd, v))
    if dst not in best:
        return None, []
    legs, n = [], dst
    while n != src:
        legs.append(prev[n])
        n = prev[n][0]
    return best[dst], legs[::-1]


def case_contexts(q) -> str:
    """Contexts of the other questions in the same case (parameters the case states once)."""
    for split in ("Test", "Train"):
        try:
            qs = load_questions(split)
        except FileNotFoundError:
            continue
        ctx = [x.context for x in qs if x.case_id == q.case_id and x.id != q.id]
        if any(x.id == q.id for x in qs):
            return " ".join(dict.fromkeys(ctx))
    return ""
