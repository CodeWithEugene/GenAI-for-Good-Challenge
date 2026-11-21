"""UCI Bike Sharing (Capital Bikeshare, Washington D.C., 2011-2012): day.csv, hour.csv, Readme.txt, publisher metadata.

Each handler fires on question wording, parses its parameters (dates, hours, rates, codes, decimals) from the
text and computes from the files. Several handlers may fire; with none, an overview is written.
"""
from __future__ import annotations

import re
from datetime import date, timedelta

from ..core import Question, Retrieval, Sources, fmt, has, manifest, norm, numbers, DATA
from . import _bike_sharing_data as B
from ._bike_sharing_docs import h_denorm, h_season, h_station, h_var_mean

DAY, HOUR, README, META = "day.csv", "hour.csv", "Readme.txt", "publisher_metadata.json"
GROUPS = {"workingday": r"working ?days?|workday", "holiday": r"holiday", "season": r"season",
          "weathersit": r"weather", "weekday": r"day of (the )?week|weekday"}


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

    def day(self, iso):
        r = self.d[self.d.dteday == iso]
        return r.iloc[0] if len(r) else None


def _group(c: Ctx) -> str:
    for col, pat in GROUPS.items():
        if re.search(pat, c.t):
            return col
    return "workingday"


def _group_label(col, v) -> str:
    if col == "workingday":
        return "working days (workingday=1)" if v == 1 else "other days (workingday=0)"
    return f"{col}={v}"


# ---------- handlers: each returns True when it wrote something ----------

def h_period(c: Ctx):
    if not has(c.q.question, r"period|yr codes?|calendar years?|date range|daily records|time span|covered"):
        return False
    d, h = c.d, c.h
    e1 = c.ev(DAY, f"dteday column, instant 1 to {len(d)}", f"{d.dteday.iloc[0]} to {d.dteday.iloc[-1]}, {len(d)} rows")
    c.R.fact(f"day.csv covers {d.dteday.min()} to {d.dteday.max()}: {len(d)} daily records, one per date "
             f"({d.dteday.nunique()} distinct dates) [{e1}].")
    parts = [f"yr={y}: {g.dteday.min()} to {g.dteday.max()}, {len(g)} daily records" for y, g in d.groupby("yr")]
    e2 = c.ev(DAY, "yr and dteday columns", "; ".join(parts)[:90])
    c.R.fact("Year codes in the data: " + "; ".join(parts) + f" [{e2}].")
    doc = c.rf.get("yr", "")
    if doc:
        c.R.fact(f"Readme defines yr as '{doc}' [{c.ev_readme('yr', 'yr : ' + doc)}].")
    c.R.fact(f"hour.csv covers {h.dteday.min()} hr {h.hr.iloc[0]} to {h.dteday.max()} hr {h.hr.iloc[-1]}: "
             f"{len(h):,} hourly records over {h.dteday.nunique()} dates.")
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
    return True


def h_missing_global(c: Ctx):
    if not has(c.q.question, r"missing values|all 24|absent date|blank|every date has|complete hours|missing hours"):
        return False
    s = B.missing_summary(c.d, c.h)
    hm = c.meta.get("has_missing_values")
    if hm is not None:
        e = c.ev_meta("data.has_missing_values", f"has_missing_values = {hm}")
        c.R.fact(f"Publisher metadata says has_missing_values = '{hm}' [{e}]; this describes blank cells, not absent hourly rows.")
    e2 = c.ev(HOUR, "dteday and hr columns grouped by date", f"{s['absent']} absent date-hour pairs on {s['affected']} dates")
    c.R.fact(f"No, not every date has all 24 hour labels: {s['dates']} dates x 24 = {s['expected']:,} possible date-hour "
             f"pairs, hour.csv has {s['rows']:,} rows, so {s['absent']} date-hour pairs are absent, on {s['affected']} "
             f"affected dates [{e2}]. Dates with no hourly row at all: {s['zero_row_dates']}.")
    worst = "; ".join(f"{k}: {v} rows" for k, v in s["worst"].items())
    c.R.fact(f"Dates with the fewest hourly rows: {worst}.")
    bh, bd = B.blank_cells(c.path[HOUR]), B.blank_cells(c.path[DAY])
    e3 = c.ev(HOUR, "all columns, all rows", f"{bh} blank cells")
    c.R.fact(f"Blank cells: hour.csv {bh}, day.csv {bd} [{e3}]. Absent hours are missing rows, not blank cells.")
    return True


def h_date_coverage(c: Ctx):
    if not c.dates or not has(c.q.question, r"hourly (rows?|coverage|export|records?)|hour labels?|\brows\b|absent|coverage|drop"):
        return False
    for iso in c.dates:
        cov, dr = B.day_coverage(c.h, iso), c.day(iso)
        if not cov["rows"]:
            e = c.ev(HOUR, f"dteday={iso}", "no rows")
            c.R.fact(f"{iso}: hour.csv has 0 rows for this date [{e}]" + (" (day.csv does have the date)." if dr is not None else "."))
            continue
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


def _readme_event(c: Ctx, iso):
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
    return True


def h_annual(c: Ctx):
    if not has(c.q.question, r"annual|grow|growth|per year|year-on-year|year over year"):
        return False
    tot = c.d.groupby("yr").cnt.sum()
    htot = c.h.groupby("yr").cnt.sum()
    ymap = {int(k): v for k, v in re.findall(r"(\d)\s*:\s*(\d{4})", c.rf.get("yr", ""))}
    lab = {k: ymap.get(int(k), f"yr={k}") for k in tot.index}
    e = c.ev(DAY, "cnt summed by yr", "; ".join(f"{lab[k]}: {int(v):,}" for k, v in tot.items()))
    c.R.fact("Recorded annual rentals (sum of day.csv cnt): " + "; ".join(f"{lab[k]} = {int(v):,}" for k, v in tot.items())
             + f" [{e}]. hour.csv gives the same totals: " + ", ".join(f"{int(v):,}" for v in htot) + ".")
    ks = list(tot.index)
    for a, b in zip(ks, ks[1:]):
        ch = int(tot[b] - tot[a])
        c.R.fact(f"Change {lab[a]} to {lab[b]}: {ch:+,} rentals = {fmt(ch / tot[a] * 100, c.nd)}% growth with {lab[a]} "
                 f"as the baseline (({int(tot[b]):,} - {int(tot[a]):,}) / {int(tot[a]):,} x 100).")
    c.R.note("These are recorded rental counts (cnt), not distinct users.")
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
    return True


def h_identity(c: Ctx):
    if not has(c.q.question, r"casual (plus|\+|and) registered|registered (plus|\+) casual|equal.*casual"):
        return False
    for name, df in ((DAY, c.d), (HOUR, c.h)):
        bad = int((df.casual + df.registered != df.cnt).sum())
        e = c.ev(name, "columns casual, registered, cnt, all rows", f"{bad} of {len(df)} rows where cnt != casual+registered")
        c.R.fact(f"{name}: cnt = casual + registered holds on {len(df) - bad:,} of {len(df):,} rows; mismatches: {bad} [{e}].")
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
    return True


def h_budget(c: Ctx):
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
    e = c.ev(DAY, f"dteday {', '.join(c.dates)}, columns casual, registered, cnt",
             "; ".join(f"{r.dteday}: cas {r.casual}, reg {r.registered}" for r in rows.itertuples())[:90])
    for r in rows.itertuples():
        c.R.fact(f"{r.dteday}: casual {r.casual}, registered {r.registered}, cnt {r.cnt} (day.csv) [{e}].")
    tot = pc * cas + pr * reg + pf * active
    c.R.fact(f"Casual: {cas:,} x {pc:g} = {fmt(pc * cas, c.nd)}; registered: {reg:,} x {pr:g} = {fmt(pr * reg, c.nd)}; "
             f"fixed: {active} date(s) with at least one recorded rental x {pf:g} = {fmt(pf * active, c.nd)}.")
    c.R.fact(f"Total hypothetical budget = {fmt(tot, c.nd)} credits.")
    hs = c.h[c.h.dteday.isin(c.dates)]
    c.R.note(f"hour.csv gives the same counts for these dates (casual {int(hs.casual.sum())}, registered "
             f"{int(hs.registered.sum())}) although some hours are absent. Counts are rental events, not distinct customers.")
    return True


def h_extreme_day(c: Ctx):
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
        eh = c.ev(HOUR, f"dteday={r.dteday}, hr column", f"{cov['rows']} hourly rows")
        c.R.fact(f"{r.dteday} in hour.csv: {cov['rows']} hourly row(s), hour label(s) {B.ranges(cov['hours'])}; "
                 f"{len(cov['absent'])} hour labels absent [{eh}].")
        if cov["absent"] and re.search(r"clos|proof|shut|missing", c.t):
            c.R.fact("No, the missing hourly rows are not proof of closure: the files have no service-status or "
                     f"closure field, an absent row is only an unrecorded hour, and {r.cnt} rentals were still recorded that day.")
        _readme_event(c, r.dteday)
    if re.search(r"unique|visitor|people|customer|person", c.t):
        c.R.note(f"Readme: cnt = '{c.rf.get('cnt', '')}', casual = '{c.rf.get('casual', '')}' [{c.ev_readme('cnt', 'cnt counts rental bikes')}]. "
                 "There is no customer identifier, so counts are rentals, not unique visitors.")
    return True


def h_hour_denominators(c: Ctx):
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
    c.R.fact(f"Dates lacking an hour-{c.hour} row: {', '.join(lack) or 'none'}.")
    c.R.note("The two means answer different questions: the recorded-row mean is the average of hours actually recorded; "
             "the per-date mean assumes an absent hour had zero rentals, which the sources do not state, so it is an "
             "explicit assumption (absent rows are unrecorded hours, not recorded zeros).")
    return True


def h_hour_profile(c: Ctx):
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
    return True


def h_daily_by_group(c: Ctx):
    if not has(c.q.question, r"(average|mean) daily|daily (cnt|average|mean)|(by|per|each|across) (season|weather|weekday|holiday)", r"working|holiday|season|weather|weekday|weekend"):
        return False
    col = _group(c)
    g = c.d.groupby(col).cnt.agg(["mean", "size", "sum"])
    for v, r in g.iterrows():
        e = c.ev(DAY, f"{col}={v}, cnt column", f"{int(r['size'])} dates, sum {int(r['sum']):,}")
        c.R.fact(f"{_group_label(col, v)}: mean daily cnt = {int(r['sum']):,} / {int(r['size'])} dates = {fmt(r['mean'], c.nd)} [{e}].")
    c.R.note("One observation per date from day.csv (its cnt equals the sum of that date's hourly rows).")
    return True


def h_date_flags(c: Ctx):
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
            c.R.note(f"Readme: {f} = '{c.rf[f]}' [{c.ev_readme(f, (f + ': ' + c.rf[f])[:88])}].")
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
