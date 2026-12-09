"""UCI Bike Sharing (Capital Bikeshare, Washington D.C., 2011-2012): day.csv, hour.csv, Readme.txt, publisher metadata.

Each handler fires on question wording, parses its parameters (dates, hours, rates, codes, decimals) from the
text and computes from the files. Several handlers may fire; with none, an overview is written.
"""
from __future__ import annotations

import re
from datetime import date, timedelta

from ..core import Question, Retrieval, Sources, fmt, has, manifest, norm, numbers, DATA
from . import _bike_sharing_data as B
from ._bike_sharing_demand import (_readme_event, h_budget, h_daily_by_group, h_date_flags, h_extreme_day,
                                   h_hour_denominators, h_hour_profile)
from ._bike_sharing_docs import h_denorm, h_season, h_station, h_var_mean

DAY, HOUR, README, META = "day.csv", "hour.csv", "Readme.txt", "publisher_metadata.json"


def match(q: Question) -> bool:
    S = Sources(q.source_ids)
    return (S.has(DAY) and S.has(HOUR)) or ((S.has(DAY) or S.has(HOUR)) and (S.has(README) or S.has(META)))


class Ctx:
    def __init__(self, q, S, R):
        self.q, self.S, self.R, self.t = q, S, R, norm(q.question)
        anchor = DAY if S.has(DAY) else HOUR
        pub = manifest()[S.sid(anchor)]["Publisher"]
        self.sid = {}
        for n in (DAY, HOUR, README, META):  # guide files of the family may be read even when not listed
            self.sid[n] = S.sid(n) if S.has(n) else next(
                (k for k, r in manifest().items() if r["Original_File"] == n and r["Publisher"] == pub), None)
        p = {n: str(DATA / manifest()[s]["File"]) for n, s in self.sid.items() if s}
        self.path = p
        self.d, self.h = B.table(p[DAY]), B.table(p[HOUR])
        self.rf = B.readme_fields(p[README]) if README in p else {}
        self.rt = B.readme_text(p[README]) if README in p else ""
        self.meta = B.metadata(p[META]) if META in p else {}
        self.nd = B.parse_decimals(q.question)
        self.dates = B.parse_dates(q.question)
        self.hour = B.parse_hour(q.question)

    def ev(self, name, loc, claim):
        return self.R.ev(self.sid[name], loc, claim)

    def ev_readme(self, field, claim):
        return self.ev(README, f"section Dataset characteristics, field {field}", claim)

    def ev_meta(self, path, claim):
        return self.ev(META, path, claim)

    def ev_min_cnt(self):
        """Evidence that hour.csv records no zero-rental hour (or how many it does): (tag, minimum cnt, zero rows)."""
        lo, z = int(self.h.cnt.min()), int((self.h.cnt == 0).sum())
        return self.ev(HOUR, f"cnt column, all {len(self.h):,} rows", f"minimum cnt {lo}, {z} rows with cnt 0"), lo, z

    def day(self, iso):
        r = self.d[self.d.dteday == iso]
        return r.iloc[0] if len(r) else None


def h_period(c: Ctx):
    if not has(c.q.question, r"period|yr codes?|calendar years?|date range|daily records|time span|covered"):
        return False
    d, h = c.d, c.h
    e1 = c.ev(DAY, f"dteday column, instant 1 to {len(d)}", f"{d.dteday.iloc[0]} to {d.dteday.iloc[-1]}, {len(d)} rows")
    c.R.fact(f"day.csv covers {d.dteday.min()} to {d.dteday.max()}: {len(d)} daily records, one per date "
             f"({d.dteday.nunique()} distinct dates) [{e1}].")
    parts = [f"yr={y}: {g.dteday.min()} to {g.dteday.max()}, {len(g)} daily records" for y, g in d.groupby("yr")]
    e2 = c.ev(DAY, "yr and dteday columns", "; ".join(parts))
    c.R.fact("Year codes in the data: " + "; ".join(parts) + f" [{e2}].")
    doc = c.rf.get("yr", "")
    if doc:
        c.R.fact(f"Readme defines yr as '{doc}' [{c.ev_readme('yr', 'yr : ' + doc)}].")
    e4 = c.ev(HOUR, f"dteday column, instant {h.instant.min()} to {h.instant.max()}",
              f"{h.dteday.min()} to {h.dteday.max()}, {len(h):,} rows, {h.dteday.nunique()} distinct dates")
    c.R.fact(f"hour.csv covers {h.dteday.min()} hr {h.hr.iloc[0]} to {h.dteday.max()} hr {h.hr.iloc[-1]}: "
             f"{len(h):,} hourly records over {h.dteday.nunique()} dates [{e4}].")
    ymaps = []
    for y, g in d.groupby("yr"):
        ys = set(g.dteday.str[:4])
        if len(ys) != 1:
            return True  # a yr code spans calendar years: leave the wording to the model
        ymaps.append(f"{y} to {ys.pop()} ({len(g)} records)")
    c.R.answer(f"The supplied files cover {B.long_date(d.dteday.min())} to {B.long_date(d.dteday.max())}, and day.csv "
               f"has {len(d)} daily records, one per date.")
    c.R.answer(f"The yr code maps {' and '.join(ymaps)}" + (", as the Readme states." if doc else "."))
    c.R.answer(f"hour.csv holds {len(h):,} hourly records over the same period.")
    return True


def h_record_counts(c: Ctx):
    if not has(c.q.question, r"catalog|num_instances|how many (hourly |daily )?(records|rows) .*(actually|in our)|records\? how many"):
        return False
    m, rc, n = c.meta.get("num_instances"), B.readme_record_counts(c.rt), len(c.h)
    asked = [x for x in numbers(c.q.question) if x > 1000]
    if m is not None:
        e = c.ev_meta("data.num_instances", f"num_instances = {m}")
        c.R.fact(f"Publisher metadata (catalogue) states num_instances = {m:,} [{e}].")
    e2 = c.ev(HOUR, f"data rows, instant {c.h.instant.min()} to {c.h.instant.max()}", f"{n} data rows")
    c.R.fact(f"hour.csv actually contains {n:,} hourly data rows (excluding the header) [{e2}]; day.csv has {len(c.d)} rows.")
    for ref in ([m] if m is not None else []) + [a for a in asked if a != m]:
        c.R.fact(f"Gap: {int(ref):,} - {n:,} = {int(ref) - n:,} records (the catalogue figure is {abs(int(ref) - n)} "
                 f"{'more' if ref > n else 'fewer'} than the rows in hour.csv).")
    if HOUR in rc:
        e3 = c.ev(README, "section Files", f"hour.csv: Records: {rc[HOUR]} hours")
        c.R.fact(f"The supplied Readme states hour.csv 'Records: {rc[HOUR]}' [{e3}], which "
                 f"{'matches' if rc[HOUR] == n else 'does not match'} the file; day.csv Readme count {rc.get(DAY)}.")
    c.R.note("A catalogue figure describes the publisher's listing, not this export; count the rows actually supplied.")
    ref = int(asked[0]) if asked else (int(m) if m is not None else None)
    if ref is not None:
        gap = ref - n
        c.R.answer(f"Our hour.csv actually contains {n:,} hourly records, against {ref:,} in the catalogue, so the counts "
                   f"are {abs(gap):,} records apart (the catalogue figure is {'higher' if gap > 0 else 'lower' if gap < 0 else 'the same'}).")
        if HOUR in rc:
            c.R.answer(f"The supplied Readme's own figure, {rc[HOUR]:,} hourly records, "
                       f"{'matches the file' if rc[HOUR] == n else 'does not match the file either'}.")
    return True


def h_missing_global(c: Ctx):
    if not has(c.q.question, r"missing values|all 24|absent date|blank|every date has|complete hours|missing hours"):
        return False
    s = B.missing_summary(c.d, c.h)
    hm = c.meta.get("has_missing_values")
    if hm is not None:
        e = c.ev_meta("data.has_missing_values", f"has_missing_values = {hm}")
        c.R.fact(f"Publisher metadata says has_missing_values = '{hm}' [{e}]; this describes blank cells, not absent hourly rows.")
    e2 = c.ev(HOUR, "dteday and hr columns grouped by date",
              f"{s['expected']:,} possible pairs, {s['rows']:,} rows: {s['absent']} absent, on {s['affected']} dates")
    c.R.fact(f"No, not every date has all 24 hour labels: {s['dates']} dates x 24 = {s['expected']:,} possible date-hour "
             f"pairs, hour.csv has {s['rows']:,} rows, so {s['absent']} date-hour pairs are absent, on {s['affected']} "
             f"affected dates [{e2}]. Dates with no hourly row at all: {s['zero_row_dates']}.")
    worst = "; ".join(f"{k}: {v} rows" for k, v in s["worst"].items())
    c.R.fact(f"Dates with the fewest hourly rows: {worst}.")
    bh, bd = B.blank_cells(c.path[HOUR]), B.blank_cells(c.path[DAY])
    e3 = c.ev(HOUR, "all columns, all rows", f"{bh} blank cells")
    e4 = c.ev(DAY, "all columns, all rows", f"{bd} blank cells")
    c.R.fact(f"Blank cells: hour.csv {bh} [{e3}], day.csv {bd} [{e4}]. Absent hours are missing rows, not blank cells.")
    if s["absent"]:
        c.R.answer(f"No: {s['dates']} dates x 24 gives {s['expected']:,} possible date-hour pairs, but hour.csv has "
                   f"{s['rows']:,} rows, so {s['absent']} date-hour pairs are absent, on {s['affected']} affected dates.")
    else:
        c.R.answer(f"Yes: hour.csv has {s['rows']:,} rows, all 24 hour labels for each of the {s['dates']} dates.")
    meta_clause = (f", so the metadata's has_missing_values = '{hm}' refers to empty cells, not to absent hourly rows"
                   if hm is not None and str(hm).lower() == "no" and bh == 0 and s["absent"] else "")
    c.R.answer(f"There are {bh} blank cells in hour.csv (and {bd} in day.csv){meta_clause}.")
    return True


def h_date_coverage(c: Ctx):
    if not c.dates or not has(c.q.question, r"hourly (rows?|coverage|export|records?)|hour labels?|\brows\b|absent|coverage|drop"):
        return False
    drop = has(c.q.question, r"\bdrop")
    asks_rows = has(c.q.question, r"how many|\brows\b|coverage")
    asks_ends = has(c.q.question, r"\bfirst\b|\blast\b")
    for iso in c.dates:
        cov, dr = B.day_coverage(c.h, iso), c.day(iso)
        if not cov["rows"]:
            e = c.ev(HOUR, f"dteday={iso}", "no rows")
            c.R.fact(f"{iso}: hour.csv has 0 rows for this date [{e}]" + (" (day.csv does have the date)." if dr is not None else "."))
            c.R.answer(f"{'Yes: ' if drop else ''}hour.csv has no hourly rows at all for {B.long_date(iso)}.")
            continue
        lab, ab = B.long_date(iso), B.labels_text(cov["absent"])
        if drop:
            c.R.answer(f"No, the hourly export did not drop {lab} ({iso}) altogether: hour.csv has {cov['rows']} hourly "
                       f"rows for that date, and the labels present are {B.ranges(cov['hours'])}; {ab}"
                       + (f". day.csv carries that date with cnt {dr['cnt']:,} rentals, which equals the sum of those "
                          f"{cov['rows']} hourly rows" if dr is not None else "") + ".")
        elif asks_rows or asks_ends:
            c.R.answer(f"For {lab}, hour.csv has {cov['rows']} hourly rows, with first hour label {cov['hours'][0]} "
                       f"and last hour label {cov['hours'][-1]}; {ab}" + (" and those unrecorded hours are not filled in."
                                                                          if cov["absent"] else "."))
        else:
            c.R.answer(f"On {lab}, {ab} (hour.csv has {cov['rows']} hourly rows for that date).")
        lo, hi = cov["inst"]
        e = c.ev(HOUR, f"dteday={iso}, instant {lo}-{hi}, hr column", f"{cov['rows']} rows; absent hr {B.ranges(cov['absent']) or 'none'}")
        absent = (f"absent hour label(s): {B.ranges(cov['absent'])} ({len(cov['absent'])} label(s))" if cov["absent"]
                  else "no hour label absent")
        c.R.fact(f"{iso}: hour.csv has {cov['rows']} hourly rows (not dropped altogether), {absent}; first recorded "
                 f"hour label {cov['hours'][0]}, last {cov['hours'][-1]} [{e}]. Recorded rentals in those rows: {cov['cnt']:,}.")
        if dr is not None:
            ed = c.ev(DAY, f"dteday={iso}, cnt", f"daily cnt {int(dr.cnt)}")
            c.R.fact(f"{iso} in day.csv: cnt = {int(dr.cnt):,} [{ed}] (hourly sum {cov['cnt']:,}).")
        _readme_event(c, iso)
    c.R.note("An absent hour label is an unrecorded hour: it is not a recorded zero and should not be filled in. "
             "Neither file nor the Readme explains why hours are absent.")
    return True


def h_instant(c: Ctx):
    if not re.search(r"\binstant\b", c.t):
        return False
    ns = [int(x) for x in numbers(c.q.question) if x == int(x) and 1 <= x <= len(c.d)] or [1]
    for n in ns[:2]:
        dr, hr = c.d[c.d.instant == n], c.h[c.h.instant == n]
        ed = c.ev(DAY, f"instant={n}", f"dteday {dr.dteday.iloc[0]}" if len(dr) else "absent")
        eh = c.ev(HOUR, f"instant={n}", f"dteday {hr.dteday.iloc[0]}, hr {hr.hr.iloc[0]}" if len(hr) else "absent")
        txt = f"instant {n}: in day.csv it is date {dr.dteday.iloc[0]} [{ed}]" if len(dr) else f"instant {n}: not in day.csv"
        if len(hr):
            txt += f"; in hour.csv it is date {hr.dteday.iloc[0]}, hour label {hr.hr.iloc[0]} [{eh}]"
        c.R.fact(txt + ". They refer to different things, so instant is not a join key.")
    doc = c.rf.get("instant", "record index")
    c.R.fact(f"Readme: instant = '{doc}' [{c.ev_readme('instant', 'instant: ' + doc)}], numbered separately in each file "
             f"(day.csv 1-{len(c.d)}, hour.csv 1-{len(c.h)}). Join hourly rows to daily rows on dteday instead "
             "(many hourly rows per date).")
    n = ns[0]
    dr, hr = c.d[c.d.instant == n], c.h[c.h.instant == n]
    if len(dr) and len(hr):
        c.R.answer(f"No: instant is only a record index (Readme: '{doc}') numbered separately in each file, so instant {n} "
                   f"is the date {B.long_date(dr.dteday.iloc[0])} in day.csv but {B.long_date(hr.dteday.iloc[0])} hour "
                   f"{hr.hr.iloc[0]} in hour.csv.")
        c.R.answer("Join the hourly rows to the daily rows on the date (dteday) instead.")
    return True


def h_annual(c: Ctx):
    if not has(c.q.question, r"annual|grow|growth|per year|year-on-year|year over year"):
        return False
    tot = c.d.groupby("yr").cnt.sum()
    htot = c.h.groupby("yr").cnt.sum()
    ymap = {int(k): v for k, v in re.findall(r"(\d)\s*:\s*(\d{4})", c.rf.get("yr", ""))}
    lab = {k: ymap.get(int(k), f"yr={k}") for k in tot.index}
    e = ", ".join(c.ev(DAY, f"yr={k} (instant {g.instant.min()} to {g.instant.max()}), cnt column summed",
                       f"{lab[k]}: {len(g)} daily records, total cnt {int(g.cnt.sum()):,}") for k, g in c.d.groupby("yr"))
    c.R.fact("Recorded annual rentals (sum of day.csv cnt): " + "; ".join(f"{lab[k]} = {int(v):,}" for k, v in tot.items())
             + f" [{e}]. hour.csv gives the same totals: " + ", ".join(f"{int(v):,}" for v in htot) + ".")
    ks = list(tot.index)
    for a, b in zip(ks, ks[1:]):
        ch = int(tot[b] - tot[a])
        c.R.fact(f"Change {lab[a]} to {lab[b]}: {ch:+,} rentals = {fmt(ch / tot[a] * 100, c.nd)}% growth with {lab[a]} "
                 f"as the baseline (({int(tot[b]):,} - {int(tot[a]):,}) / {int(tot[a]):,} x 100).")
    c.R.note("These are recorded rental counts (cnt), not distinct users.")
    years = re.findall(r"\b(20\d\d)\b", c.t)
    pick = [k for k in ks if lab[k] in years] if len(set(years)) >= 2 else ks
    if len(pick) == 2 and all(re.fullmatch(r"\d{4}", lab[k]) for k in pick):
        a, b = pick
        ch = int(tot[b] - tot[a])
        c.R.answer(f"Recorded annual rentals (sum of daily cnt) were {int(tot[a]):,} in {lab[a]} and {int(tot[b]):,} in "
                   f"{lab[b]}, {'an increase' if ch >= 0 else 'a decrease'} of {abs(ch):,} rentals, which is "
                   f"{fmt(abs(ch) / tot[a] * 100, c.nd)}% {'growth' if ch >= 0 else 'decline'} with {lab[a]} as the baseline.")
    return True


def h_reconcile(c: Ctx):
    if not has(c.q.question, r"reconcil|totals? (agree|match|disagree)|dates where .*(disagree|differ)"):
        return False
    hs = c.h.groupby("dteday")[["casual", "registered", "cnt"]].sum().reindex(c.d.dteday, fill_value=0)
    dd = c.d.set_index("dteday")
    diff = {k: int((hs[k] != dd[k]).sum()) for k in ("cnt", "casual", "registered")}
    e1 = c.ev(DAY, "cnt column, all rows", f"sum cnt = {int(dd.cnt.sum()):,}")
    e2 = c.ev(HOUR, "cnt column, all rows (summed by dteday)", f"sum cnt = {int(c.h.cnt.sum()):,}")
    c.R.fact(f"Total rentals: day.csv cnt sum = {int(dd.cnt.sum()):,} [{e1}]; hour.csv cnt sum = {int(c.h.cnt.sum()):,} [{e2}]; "
             f"difference {int(dd.cnt.sum() - c.h.cnt.sum()):,}.")
    c.R.fact(f"Dates where the daily cnt differs from the sum of that date's hourly cnt: {diff['cnt']} of {len(dd)} "
             f"(casual: {diff['casual']}, registered: {diff['registered']}).")
    c.R.note("Matching totals do not mean every hour is present: dates with absent hourly rows still reconcile, so "
             "absent hours carried no recorded rentals in the daily total.")
    td, th = int(dd.cnt.sum()), int(c.h.cnt.sum())
    if td == th and diff["cnt"] == 0:
        gaps = B.missing_summary(c.d, c.h)["affected"]
        c.R.answer(f"The daily and hourly files reconcile: day.csv and hour.csv both total {td:,} rentals, and there are "
                   f"0 dates (of {len(dd)}) where the daily cnt differs from the sum of that date's hourly cnt"
                   + (", even on the dates with absent hours." if gaps else "."))
    else:
        c.R.answer(f"day.csv totals {td:,} rentals and hour.csv totals {th:,} (a difference of {td - th:,}), and the daily "
                   f"cnt differs from the sum of that date's hourly cnt on {diff['cnt']} of {len(dd)} dates.")
    return True


def h_identity(c: Ctx):
    if not has(c.q.question, r"casual (plus|\+|and) registered|registered (plus|\+) casual|equal.*casual"):
        return False
    res = []
    for name, df in ((DAY, c.d), (HOUR, c.h)):
        bad = int((df.casual + df.registered != df.cnt).sum())
        res.append((name, bad, len(df)))
        e = c.ev(name, "columns casual, registered, cnt, all rows", f"{bad} of {len(df)} rows where cnt != casual+registered")
        c.R.fact(f"{name}: cnt = casual + registered holds on {len(df) - bad:,} of {len(df):,} rows; mismatches: {bad} [{e}].")
    if all(b == 0 for _, b, _ in res):
        c.R.answer("Yes: cnt equals casual plus registered on " + " and ".join(f"all {n:,} rows of {f}" for f, _, n in res)
                   + ", with 0 mismatches in either file.")
    else:
        c.R.answer("No: cnt differs from casual plus registered on " + " and ".join(f"{b:,} of {n:,} rows in {f}" for f, b, n in res) + ".")
    doc = c.rf.get("cnt")
    if doc:
        c.R.note(f"Readme: cnt = '{doc}' [{c.ev_readme('cnt', 'cnt: ' + doc[:70])}].")
    return True


def h_month(c: Ctx):
    if not (re.search(r"\bmonths?\b", c.t) and re.search(r"most|highest|lowest|least|peak|busiest|quietest|fewest", c.t)):
        return False
    years = [int(y) for y in re.findall(r"\b(20\d\d)\b", c.t)]
    d = c.d.assign(ym=c.d.dteday.str[:7])
    if years:
        d = d[d.dteday.str[:4].astype(int).isin(years)]
    tot = d.groupby("ym").cnt.sum().sort_values(ascending=False, kind="stable")
    low = bool(re.search(r"lowest|least|quietest|fewest", c.t))
    best = tot.index[-1] if low else tot.index[0]
    mname = B.calendar.month_name[int(best[5:])]
    e = c.ev(DAY, f"cnt summed over dteday {best}-01 to {best}-{B.calendar.monthrange(int(best[:4]), int(best[5:]))[1]}",
             f"{best} total cnt {int(tot[best]):,}")
    c.R.fact(f"{'Lowest' if low else 'Highest'} month{' in ' + ', '.join(map(str, years)) if years else ''}: {mname} "
             f"{best[:4]} with {int(tot[best]):,} recorded rentals (sum of day.csv cnt) [{e}].")
    c.R.fact("Monthly totals, ranked: " + "; ".join(f"{k}: {int(v):,}" for k, v in tot.items()) + ".")
    runner = (tot.iloc[-2] if low else tot.iloc[1]) if len(tot) > 1 else None
    if runner is None or runner != tot[best]:
        c.R.answer(f"{mname} {best[:4]} had the {'fewest' if low else 'most'} recorded rentals"
                   f"{' in ' + ', '.join(map(str, years)) if years else ''}, with a total of {int(tot[best]):,} "
                   "(sum of daily cnt).")
    return True


def h_weather(c: Ctx):
    m = re.search(r"weather(?:sit)?(?: category| code| situation| class)?\s*=?\s*(\d)", c.t)
    if not m:
        return False
    k = int(m.group(1))
    rows = c.h[c.h.weathersit == k]
    desc = B.readme_weather(c.rt).get(k)
    if desc:
        c.R.fact(f"Readme weathersit {k} = '{desc}' [{c.ev_readme('weathersit', f'{k}: {desc}'[:88])}].")
    if not len(rows):
        c.R.fact(f"hour.csv has no rows with weathersit = {k}.")
        return True
    lst = "; ".join(f"{r.dteday} hr {r.hr}: cnt {r.cnt} (casual {r.casual}, registered {r.registered})" for r in rows.itertuples())
    e = c.ev(HOUR, f"weathersit={k}, instant {', '.join(map(str, rows.instant))}"[:120], f"{len(rows)} rows, mean cnt {fmt(rows.cnt.mean(), c.nd)}")
    c.R.fact(f"hour.csv rows with weathersit = {k}: {len(rows)} [{e}] ({lst if len(rows) <= 8 else 'listing omitted'}).")
    c.R.fact(f"Mean cnt over those {len(rows)} rows = {int(rows.cnt.sum()):,} / {len(rows)} = {fmt(rows.cnt.mean(), c.nd)}; "
             f"min {rows.cnt.min()}, max {rows.cnt.max()}. Rows with cnt = 0: {int((rows.cnt == 0).sum())}.")
    if rows.cnt.min() > 0:
        c.R.fact(f"So no: weathersit {k} does not mean zero rentals; every recorded example has rentals.")
    nd = int((c.d.weathersit == k).sum())
    c.R.fact(f"day.csv dates with daily weathersit = {k}: {nd}.")
    small = f"only {len(rows)} hourly examples, so the mean is not a reliable estimate; " if len(rows) < 30 else ""
    c.R.note(f"Limits: {small}the weather code is a "
             "label per hour (Readme: weather extracted from freemeteo.com), counts are system-wide aggregates, and an "
             "association does not show what weather causes. It says nothing about hours that were not recorded.")
    n, tot, zeros = len(rows), int(rows.cnt.sum()), int((rows.cnt == 0).sum())
    eg = (" (" + "; ".join(f"{B.long_date(r.dteday)} hour {r.hr}: {r.cnt} rentals" for r in rows.itertuples()) + ")"
          if n <= 5 else "")
    stat = f"their mean cnt is {tot:,} / {n:,} = {fmt(rows.cnt.mean(), c.nd)} rentals per hour"
    if has(c.q.question, r"no rentals|zero|without rentals|none"):
        if zeros == 0:
            c.R.answer(f"No: hour.csv has {n:,} recorded hourly rows with weathersit {k}{eg}, all with rentals, and {stat}.")
        elif zeros == n:
            c.R.answer(f"Yes: all {n:,} recorded hourly rows with weathersit {k} have cnt 0.")
        else:
            c.R.answer(f"Not always: {zeros:,} of the {n:,} recorded hourly rows with weathersit {k} have cnt 0, and {stat}.")
    else:
        c.R.answer(f"hour.csv has {n:,} recorded hourly rows with weathersit {k}{eg}, and {stat}.")
    few = f"only {n} examples are too few for a reliable estimate, " if n < 30 else ""
    if has(c.q.question, r"limit|evidence|reliab|conclude|prove|caveat"):
        _, lo, z = c.ev_min_cnt()
        s = B.missing_summary(c.d, c.h)
        gap = ""
        if z == 0 and s["absent"]:  # a zero-rental hour could only be an absent row, never a recorded one
            c.ev(HOUR, "dteday and hr columns grouped by date", f"{s['absent']} absent date-hour pairs on {s['affected']} dates")
            gap = (f" (no row in hour.csv has cnt 0, the minimum is {lo}, and {s['absent']} date-hours have no row, so "
                   "the recorded rows cannot show an hour without rentals)")
        c.R.answer(f"As evidence this is limited: {few}they cover recorded hours only{gap}, and an association with the "
                   "weather label does not show what the weather causes.")
    return True


def overview(c: Ctx):
    s = B.missing_summary(c.d, c.h)
    e = c.ev(DAY, "dteday column", f"{c.d.dteday.min()} to {c.d.dteday.max()}, {len(c.d)} rows")
    c.R.fact(f"day.csv: {len(c.d)} daily rows, {c.d.dteday.min()} to {c.d.dteday.max()} [{e}]; hour.csv: {len(c.h):,} hourly "
             f"rows ({s['absent']} date-hour pairs absent on {s['affected']} dates).")
    tot = c.d.groupby("yr").cnt.sum()
    c.R.fact("Total rentals by yr code: " + "; ".join(f"yr={k}: {int(v):,}" for k, v in tot.items())
             + f"; overall {int(c.d.cnt.sum()):,} (casual {int(c.d.casual.sum()):,}, registered {int(c.d.registered.sum()):,}).")
    c.R.note("Readme fields: " + "; ".join(f"{k}: {v}" for k, v in c.rf.items() if v and (k in c.d.columns or k == "hr"))[:1500])


HANDLERS = (h_period, h_record_counts, h_missing_global, h_date_coverage, h_instant, h_annual, h_reconcile, h_identity,
            h_month, h_weather, h_station, h_budget, h_extreme_day, h_hour_denominators, h_hour_profile,
            h_daily_by_group, h_date_flags, h_var_mean, h_denorm, h_season)


def retrieve(q: Question, S: Sources, R: Retrieval) -> None:
    c = Ctx(q, S, R)
    fired = [h(c) for h in HANDLERS]
    if not any(fired):
        overview(c)
