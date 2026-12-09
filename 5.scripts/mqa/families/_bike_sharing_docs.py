"""Bike Sharing handlers about the documentation: normalised variables, season legends, data scope.

Rules are parsed from Readme.txt and publisher_metadata.json at run time.
"""
from __future__ import annotations

import re
from datetime import date, timedelta

from ..core import fmt, has
from . import _bike_sharing_data as B

DAY, HOUR, README, META = "day.csv", "hour.csv", "Readme.txt", "publisher_metadata.json"


def h_station(c):
    if not has(c.q.question, r"station|nearest|dock|availab|gps|coordinates|trip"):
        return False
    nost = not any(re.search(r"station|lat|lon|dock|avail", col, re.I) for col in list(c.h.columns) + list(c.d.columns))
    tail = " (no station, location or availability column)" if nost else ""
    e = c.ev(HOUR, "header row", "columns: " + ", ".join(c.h.columns) + tail)
    c.ev(DAY, "header row", "columns: " + ", ".join(c.d.columns) + tail)
    c.R.fact(f"No. hour.csv columns are only: {', '.join(c.h.columns)} [{e}]; day.csv has the same without hr. There is no "
             "station identifier, station location, bike or dock availability, or trip origin/destination field.")
    line = B.sentence(c.rt, "aggregated")
    if line:
        e2 = c.ev(README, "section Data Set", "data aggregated on hourly and daily basis")
        c.R.fact(f"Readme: '{line}' [{e2}]: counts are system-wide totals per hour or day, not per station.")
    c.R.fact("Still needed: a station list with coordinates; bike availability per station at the requested time (live "
             "or historical status feed); the resident's location and a walking route/distance to stations; ideally "
             "trip-level records with start and end stations.")
    if nost:
        when = f" at {c.hour:02d}:00" if c.hour is not None else ""
        agg = " (the Readme says the data were aggregated on an hourly and daily basis)" if line else ""
        c.R.answer(f"No: the files hold only system-wide hourly and daily rental counts with calendar and weather fields{agg}, "
                   "with no station identifier, station location or bike-availability field.")
        c.R.answer(f"We would still need a station list with coordinates, the number of bikes available at each station{when}, "
                   "the resident's location and walking routes to the stations, and ideally trip records with start and "
                   "end stations.")
    return True


def h_var_mean(c):
    var = B.mentioned_var(c.q.question)
    if not (c.dates and var and has(c.q.question, r"\bmean|average") and has(c.q.question, r"zero|24|daily")):
        return False
    nd = c.nd
    for iso in c.dates:
        s, r = c.h[c.h.dteday == iso], c.day(iso)
        rec, zero = s[var].mean(), s[var].sum() / 24
        e = c.ev(HOUR, f"dteday={iso}, {var} column", f"{len(s)} rows, sum {var} {s[var].sum():.4f}")
        c.R.fact(f"{iso}: mean {var} over the {len(s)} recorded hours = {s[var].sum():.4f} / {len(s)} = {fmt(rec, nd)}; "
                 f"inserting 0 for {24 - len(s)} absent hour(s) and dividing by 24 = {fmt(zero, nd)} [{e}].")
        if r is not None:
            ed = c.ev(DAY, f"dteday={iso}, {var}", f"daily {var} {r[var]}")
            hit = [n for n, x in (("the recorded-hours mean", rec), ("the zero-filled mean", zero)) if fmt(x, nd) == fmt(r[var], nd)]
            c.R.fact(f"day.csv {var} for {iso} = {fmt(r[var], nd)} [{ed}]; to {nd} decimals it matches {' and '.join(hit) or 'neither'}.")
    if len(c.dates) == 1:
        iso = c.dates[0]
        s, r = c.h[c.h.dteday == iso], c.day(iso)
        k = 24 - len(s)
        if len(s) and r is not None and k > 0:
            rec, zero = s[var].mean(), s[var].sum() / 24
            hit = [n for n, x in (("the recorded-hours mean", rec), ("the zero-filled mean", zero)) if fmt(x, nd) == fmt(r[var], nd)]
            c.R.answer(f"Over the {len(s)} recorded hours of {B.long_date(iso)}, the mean normalised {var} is {fmt(rec, nd)}, "
                       f"while inserting zero for the {k} absent hour{'s' if k != 1 else ''} and dividing by 24 gives "
                       f"{fmt(zero, nd)}.")
            c.R.answer(f"The daily {var} in day.csv is {fmt(r[var], nd)}, which matches "
                       f"{' and '.join(hit) if hit else 'neither mean'} to {nd} decimals.")
    return True


def h_denorm(c):
    var = B.mentioned_var(c.q.question)
    if not var or not has(c.q.question, r"celsius|undo|de-?normali|percent|physical unit|metres|meters|m/s|km/h|raw|convention|dashboard show"):
        return False
    t = c.t
    idx = -1 if re.search(r"\blast\b", t) else 0
    which = "last" if idx == -1 else "first"
    row = c.h.iloc[idx]
    if c.dates and c.hour is not None:
        hit = c.h[(c.h.dteday == c.dates[0]) & (c.h.hr == c.hour)]
        if len(hit):
            row, which = hit.iloc[0], f"{c.dates[0]} hr {c.hour}"
    v = float(row[var])
    e = c.ev(HOUR, f"instant={row.instant} ({which} row), {var}", f"{var} = {v:g}")
    c.R.fact(f"hour.csv {which} row (instant {row.instant}, {row.dteday} hr {row.hr}): stored {var} = {v:g} [{e}].")
    out, conv = [], []
    for label, desc, loc in (("Readme", c.rf.get(var, ""), None),
                             ("publisher metadata", B.meta_var(c.meta, var).get("description", ""), f"data.variables[name={var}].description")):
        kind, p = B.conversion(desc)
        if not kind:
            continue
        # the whole rule: the min-max constants sit at the end of the description
        tag = c.ev_readme(var, f"{var}: {desc}"[:240]) if loc is None else c.ev_meta(loc, f"{var}: {desc}"[:240])
        raw = B.denorm(v, kind, p)
        out.append(raw)
        conv.append((label, kind, p, raw))
        unit = "%" if var == "hum" else (" deg C" if var in ("temp", "atemp") else "")
        c.R.fact(f"{label} says '{desc}' [{tag}] -> {describe(kind, p, v)} = {raw:.6g}{unit}"
                 f" ({fmt(raw, c.nd)} to {c.nd} decimals){'' if unit else '; no unit stated'}.")
    if len(out) == 2:
        if abs(out[0] - out[1]) < 1e-9:
            c.R.fact(f"Both documents give the same rule, so the value is {out[0]:.6g} ({fmt(out[0], c.nd)})"
                     f"{'% relative humidity' if var == 'hum' else ''}.")
        else:
            c.R.fact(f"The two conventions disagree by {fmt(abs(out[0] - out[1]), c.nd)}{' deg C' if var in ('temp', 'atemp') else ''} for the same stored value "
                     f"(Readme {fmt(out[0], c.nd)} vs metadata {fmt(out[1], c.nd)}).")
            if c.meta.get("last_updated"):
                e = c.ev_meta("data.last_updated", f"last_updated = {c.meta['last_updated']}")
                c.R.note(f"The publisher metadata is the later document (last_updated {c.meta['last_updated']}) [{e}]; "
                         "the Readme is the original file shipped with the data.")
    units = B.meta_var(c.meta, var).get("units")
    eu = c.ev_meta(f"data.variables[name={var}].units", f"units = {units if units else 'null'}")
    c.R.fact(f"Metadata units field for {var}: {units if units else 'null (no unit given)'} [{eu}].")
    unit_words = r"celsius|m/s|km/h|mph|knots?|metres?|meters?|kilomet|miles|per second|per hour"
    if not units and not re.search(unit_words, c.rf.get(var, ""), re.I) and has(c.q.question, r"\bunits?\b|metres|meters|m/s|km/h"):
        c.R.fact(f"No: neither the Readme ('{c.rf.get(var, '')}') nor the metadata (units null) states a physical unit "
                 f"for {var}, so a unit such as metres per second is not established; only the divisor is documented.")
    _denorm_answer(c, var, v, row, which, conv, units, unit_words)
    return True


def _val(x, nd):
    """Unrounded value, plus the rounded one when rounding changes it: '8.9981 (9.00 to 2 decimals)'."""
    s = f"{x:.6g}"
    return s if abs(x - round(x, nd)) < 1e-9 else f"{s} ({fmt(x, nd)} to {nd} decimals)"


def _rule(kind, p):
    return f"divided by {p:g}" if kind == "div" else f"(t - t_min) / (t_max - t_min) with t_min = {p[0]:g} and t_max = {p[1]:g}"


def _denorm_answer(c, var, v, row, which, conv, units, unit_words):
    if not conv:
        return
    unit = "%" if var == "hum" else (" °C" if var in ("temp", "atemp") else "")
    pos = f"the {which} hourly row" if which in ("first", "last") else "the hourly row"
    where = f"{pos} ({B.long_date(row.dteday)} hour {row.hr})"
    if len(conv) == 2 and abs(conv[0][3] - conv[1][3]) > 1e-9:
        (l1, k1, p1, r1), (l2, k2, p2, r2) = conv
        c.R.answer(f"For {where}, the stored normalised {var} is {v:g}.")
        c.R.answer(f"Under the {l1}'s convention ({_rule(k1, p1)}) that is {describe(k1, p1, v)} = {fmt(r1, c.nd)}{unit}, "
                   f"while under the {l2}'s convention ({_rule(k2, p2)}) it is {describe(k2, p2, v)} = {fmt(r2, c.nd)}{unit}.")
        c.R.answer(f"The two conventions disagree by {fmt(abs(r1 - r2), c.nd)}{unit} for the same stored value.")
    else:
        label, kind, p, raw = conv[0]
        who = "Both the Readme and the publisher metadata say" if len(conv) == 2 else f"The {label} says"
        tail = " relative humidity" if var == "hum" else ""
        c.R.answer(f"{who} {var} values are {_rule(kind, p)}, so the stored {var} of {v:g} in {where} corresponds to "
                   f"{describe(kind, p, v)} = {_val(raw, c.nd)}{unit}{tail}.")
    if has(c.q.question, r"\bunits?\b|metres|meters|m/s|km/h"):
        if not units and not re.search(unit_words, c.rf.get(var, ""), re.I):
            named = ("metres per second" if has(c.q.question, r"metres per second|meters per second|m/s") else
                     "kilometres per hour" if has(c.q.question, r"km/h|kilometres per hour|kilometers per hour") else
                     "any particular physical unit")
            c.R.answer(f"No: neither the Readme ('{c.rf.get(var, '').rstrip('.')}') nor the publisher metadata (whose units "
                       f"field is null) states a physical unit for {var}, so {named} is not established; only the "
                       "normalisation is documented.")
        elif units:
            c.R.answer(f"The publisher metadata gives its unit as '{units}'.")


def describe(kind, p, v):
    return f"{v:g} x {p:g}" if kind == "div" else f"{p[0]:g} + {v:g} x ({p[1]:g} - ({p[0]:g}))"


def h_season(c):
    if not (re.search(r"season", c.t) and re.search(r"spring|winter|summer|fall|autumn|legend|label", c.t)):
        return False
    rd, md = c.rf.get("season", ""), B.meta_var(c.meta, "season").get("description", "")
    if rd:
        c.R.fact(f"Readme.txt: season = '{rd}' [{c.ev_readme('season', 'season: ' + rd)}].")
    if md:
        c.R.fact(f"publisher_metadata.json: season = '{md}' [{c.ev_meta('data.variables[name=season].description', 'season: ' + md)}]"
                 + ("; its additional_info.variable_info repeats this." if md.split(",")[0] in c.meta.get("additional_info", {}).get("variable_info", "") else "."))
    a, b = B.code_map(rd), B.code_map(md)
    if a and b:
        c.R.fact("Code by code: " + "; ".join(f"{k}: Readme '{a.get(k)}' vs metadata '{b.get(k)}'" for k in sorted(a)) + ".")
    d = c.d
    starts = d[d.season != d.season.shift()]
    e = c.ev(DAY, "season and dteday columns", "season code changes: " + "; ".join(f"{r.dteday} -> {r.season}" for r in starts.iloc[1:].itertuples()))
    c.R.fact("In day.csv the season code changes on: " + "; ".join(f"{r.dteday} -> {r.season}" for r in starts.itertuples())
             + f" [{e}]. Season 1 holds months " + ", ".join(map(str, sorted(d[d.season == 1].mnth.unique()))) + ".")
    c.R.note("The codes are the same numbers in both documents; only the legend words differ. Season 1 covers roughly "
             "21 December to 20 March in the data, i.e. astronomical winter, which agrees with the metadata legend.")
    if not (rd and md and a and b):
        return True
    k = int(re.search(r"season (\d)", c.t).group(1)) if re.search(r"season (\d)", c.t) else 1
    def lbl(x):  # a misspelt legend word gets its plain season name: 'springer' (spring)
        plain = next((s for s in ("spring", "summer", "autumn", "fall", "winter") if str(x).lower().startswith(s)), None)
        return f"'{x}'" + (f" (that is, {plain})" if plain and plain != str(x).lower() else "")

    c.R.answer(f"The two documents use the same season codes but different labels: the Readme gives season as "
               f"'{rd}', while the publisher metadata gives '{md}', so code {k} is {lbl(a.get(k))} in the Readme and "
               f"{lbl(b.get(k))} in the publisher metadata.")
    # span of code k in the data: from a change into k to the day before the next change (first full run)
    runs = list(starts.itertuples())
    for i, r in enumerate(runs):
        if r.season == k and i > 0 and i + 1 < len(runs):
            end = (date.fromisoformat(runs[i + 1].dteday) - timedelta(days=1)).isoformat()
            name = {12: "winter", 3: "spring", 6: "summer", 9: "fall"}.get(int(r.dteday[5:7]))
            fits = [lbl for lbl, m in (("publisher metadata", b), ("Readme", a)) if name and m.get(k, "").lower().startswith(name)]
            if len(fits) == 1:
                span = f"{B.long_date(r.dteday)[:-5]} to {B.long_date(end)[:-5]}"
                c.R.answer(f"In day.csv, code {k} runs from {span}, which matches the {fits[0]}'s '{name}' label.")
            break
    return True
