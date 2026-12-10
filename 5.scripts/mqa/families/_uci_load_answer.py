"""Composed final answers for the uci_load_diagrams family (round 2).

compose(x) picks ONE question type by wording and parameters, recomputes the figures it needs from the CSV and
writes R.answer sentences. When a type is not recognised, or a value it needs is missing or ambiguous (ties,
unexpected row counts, absent metadata sentence), it writes nothing and the model fallback answers.
"""
import re

from ..core import fmt, has
from . import _uci_load_data as D


def _join(items):
    items = list(items)
    return items[0] if len(items) == 1 else ", ".join(items[:-1]) + " and " + items[-1]


def _price(p):
    return f"{p:.2f}" if round(p, 2) == p else f"{p:g}"


def _eur(v):
    return f"€{v:,.0f}" if float(v).is_integer() else f"€{fmt(v)}"


def compose(x):
    t = x.t
    sav, budget = D.parse_savings(t), D.parse_budget(t)
    bands, cap = D.parse_tariff(t), D.parse_cap(t)
    one = len(x.cs) == 1 and len(x.dates) == 1
    if x.missing:
        return
    if sav and budget is not None and x.dates:
        return _knapsack(x, sav, budget)
    if bands and one:
        return _tariff(x, bands)
    if cap is not None and len(x.cs) > 1 and len(x.dates) == 1:
        return _cap(x, cap)
    if len(x.cs) > 1 and len(x.dates) == 1 and has(t, r"simultaneous|combined|maxima|together"):
        return _combined(x)
    if x.labels and x.cs and has(t, r"agree|blanket|statement|claim|all points"):
        return _label(x)
    win = D.parse_window(t)
    if win and one and has(t, r"zero"):
        return _window(x, win)
    if len(x.cs) == 1 and len(x.dates) == 2:
        return _compare(x)
    if one and has(t, r"\bmean\b|average") and has(t, r"zero"):
        return _mean_zero(x)
    if one and has(t, r"\bmean\b|average") and has(t, r"divid|/ ?96|colleague"):
        return _mean_colleague(x)
    if has(t, r"six.figure|decimal|separator") or re.search(r"\d,\d{4,}", t):
        return _decimal(x)
    if one and has(t, r"highest|peak|maximum"):
        return _peak(x)
    if one and has(t, r"energy|kwh"):
        return _energy(x)
    if has(t, r"how many (client|series|column|customer|meter)|client series"):
        return _series(x)
    if has(t, r"how many rows|rows carry") and has(t, r"duplicat") and not x.dates:
        return _year_rows(x)
    if has(t, r"96 readings|readings per (day|date)|every date label"):
        return _per_date(x)
    if has(t, r"first and last timestamp|year label|(19|20)\d\d row"):
        return _endpoints(x)
    if len(x.cs) == 1 and has(t, r"first positive|first non.?zero") and has(t, r"operating|demand|report"):
        return _first_positive(x)
    if len(x.cs) == 1 and has(t, r"last positive|last non.?zero|ends with zero") and has(t, r"clos"):
        return _closure(x)
    if has(t, r"municipal|ward|identif|address|locat"):
        return _identity(x)
    if has(t, r"missing value") and has(t, r"zero"):
        return _missing(x)
    if has(t, r"autumn|october|repeated") and has(t, r"duplicat|recover"):
        return _autumn(x)
    if has(t, r"prove|uniform|one.to.one|physical|elapsed") and x.dates:
        return _dst_prove(x)


def _day(x, c=None, d=None):
    dd = D.day(x.df, d or x.dates[0])
    return dd, dd[c or x.cs[0]]


def _knapsack(x, sav, budget):
    d = x.dates[0]
    if any(c not in x.all for c, _, _ in sav):
        return
    dd = D.day(x.df, d)
    items = [(c, D.kwh(dd[c]) * pct / 100, cost) for c, pct, cost in sav]
    rows = D.knapsack(items, budget)
    feas = [r for r in rows if r[3] and r[0]]
    if not feas or (len(feas) > 1 and abs(feas[0][1] - feas[1][1]) < 1e-9):
        return
    best = feas[0]
    alone = " alone" if len(best[0]) == 1 else ""
    x.R.answer(f"Within the {_eur(budget)} budget, the subset that maximises the saving is {_join(best[0])}{alone}, "
               f"saving {fmt(best[1])} kWh for {_eur(best[2])}.")
    base = "; ".join(f"{c} {fmt(D.kwh(dd[c]))} kWh x {pct:g}% = {fmt(D.kwh(dd[c]) * pct / 100)} kWh "
                     f"({_eur(cost)})" for c, pct, cost in sav)
    x.R.answer(f"The savings use each client's energy on the rows labelled {d} (sum of kW values / 4): {base}.")
    if len(feas) > 1:
        nxt = feas[1]
        x.R.answer(f"The next best affordable option, {_join(nxt[0])}, saves only {fmt(nxt[1])} kWh for "
                   f"{_eur(nxt[2])}, and every combination that would save more exceeds the budget.")


def _tariff(x, bands):
    c, d = x.cs[0], x.dates[0]
    dd, v = _day(x)
    out, left = D.tariff_cost(dd, c, bands)
    if left or any(o[3] == 0 for o in out):
        return
    total = sum(o[5] for o in out)
    parts = [f"the {n} labels from {a} to {b} use {fmt(e)} kWh at €{_price(p)}/kWh (€{fmt(cost)})"
             for p, a, b, n, e, cost in out]
    x.R.answer(f"The total charge for {c} on the rows labelled {d}, using the literal labels without shifting and "
               f"excluding tax and fixed charges, is €{fmt(total)}.")
    x.R.answer(f"Energy is each kW value divided by 4; {_join(parts)}, out of {fmt(D.kwh(v))} kWh for the date; "
               "the total is rounded once at the end.")


def _cap(x, cap):
    d = x.dates[0]
    dd = D.day(x.df, d)
    s = D.cap_stats(dd, x.cs, cap)
    who = _join(x.cs)
    if has(x.t, r"energy|remov|kwh"):
        if s["n_over"] == 0:
            x.R.answer(f"No energy is removed: the combined reported power of {who} on the rows labelled {d} peaks at "
                       f"{fmt(s['max_total'])} kW, which never exceeds the {fmt(cap)} kW cap.")
            return
        x.R.answer(f"Capping the combined reported power of {who} at {fmt(cap)} kW on the rows labelled {d} removes "
                   f"{fmt(s['removed_kwh'])} kWh, with no rebound.")
        x.R.answer(f"The cap binds at {s['n_over']} of {len(dd)} quarter-hour labels ({s['first_over'][11:16]} to "
                   f"{s['last_over'][11:16]}); the excess power sums to {fmt(s['removed_kwh'] * 4)} kW, divided by 4 "
                   f"for kWh, and the largest excess is {fmt(s['max_excess'])} kW at label {s['max_label']}.")
        return
    if s["n_over"] == 0:
        x.R.answer(f"Yes. The combined reported power of {who} on the rows labelled {d} peaks at "
                   f"{fmt(s['max_total'])} kW at label {s['max_label']}, so a {fmt(cap)} kW cap covers every label.")
        return
    lab = "one label" if s["n_over"] == 1 else f"{s['n_over']} of {len(dd)} labels"
    x.R.answer(f"No. The combined reported power of {who} on the rows labelled {d} exceeds {fmt(cap)} kW at {lab}; "
               f"the largest excess is {fmt(s['max_excess'])} kW at label {s['max_label']}, where the combined power "
               f"is {fmt(s['max_total'])} kW.")


def _combined(x):
    d = x.dates[0]
    dd = D.day(x.df, d)
    tot = D.combined(dd, x.cs)
    i = tot.idxmax()
    maxes = [(c, dd[c].max(), dd.at[dd[c].idxmax(), "hm"]) for c in x.cs]
    smax = sum(m for _, m, _ in maxes)
    if smax - tot.max() < 1e-9:
        return
    x.R.answer(f"The highest simultaneous reported total of {_join(x.cs)} on the rows labelled {d} is "
               f"{fmt(tot.max())} kW at label {dd.at[i, 'timestamp']}.")
    x.R.answer("Adding the separate maxima (" + ", ".join(f"{c} {fmt(m)} kW at {h}" for c, m, h in maxes)
               + f") gives {fmt(smax)} kW, which is {fmt(smax - tot.max())} kW ({fmt((smax - tot.max()) / tot.max() * 100)}%) "
               "higher, because the clients do not peak at the same label.")


def _label(x):
    lab = x.labels[0]
    r = x.df[x.df["timestamp"] == lab]
    if r.empty:
        return
    r = r.iloc[0]
    zero = [c for c in x.cs if r[c] == 0]
    nonzero = [c for c in x.cs if r[c] != 0]
    vals = ", ".join(f"{c} is {fmt(r[c])} kW" for c in x.cs)
    n_nz = sum(r[c] != 0 for c in x.all)
    if not nonzero:
        x.R.answer(f"Yes. At label {lab}, {vals}, which agrees with the statement that all points are zero.")
        return
    lead = "No, not both" if zero else "No"
    agree = f"{_join(zero)} agree{'s' if len(zero) == 1 else ''}, but " if zero else ""
    x.R.answer(f"{lead}. At label {lab}, {vals}: {agree}{_join(nonzero)} "
               f"{'does' if len(nonzero) == 1 else 'do'} not.")
    k = D.dst_days(x.df).get(lab[:10])
    if k and k[0] == "spring" and "01:00" <= lab[11:16] < "02:00":
        x.R.answer(f"Across all {len(x.all)} clients, {n_nz} {'is' if n_nz == 1 else 'are'} non-zero at that label, so "
                   "the publisher's statement that the March clock-change hour is zero for all points is not literally "
                   "true in this file.")


def _window(x, win):
    c, d = x.cs[0], x.dates[0]
    dd, v = _day(x)
    z = dd[v == 0]
    lo, hi = win
    inside = z[(z["hm"] >= lo) & (z["hm"] < hi)]
    outside = z.drop(inside.index)
    x.R.answer(f"{c} has {len(z)} zero rows on the rows labelled {d}" + (f" ({', '.join(z['hm'])})." if len(z) else "."))
    if z.empty:
        return
    if outside.empty:
        x.R.answer(f"Yes, all of them fall in the labels from {lo} up to but not including {hi}.")
    else:
        x.R.answer(f"No, they are not all confined to {lo} up to but not including {hi}: {len(inside)} fall in that "
                   f"window and {len(outside)} more are at {_join(list(outside['hm']))}.")


def _compare(x):
    c = x.cs[0]
    a, b = sorted(x.dates)
    ea, eb = (D.kwh(D.day(x.df, d)[c]) for d in (a, b))
    pct = (eb - ea) / ea * 100
    if has(x.t, r"proof|prove|retrofit|caus"):
        x.R.answer(f"No. {c} used {fmt(ea)} kWh on the rows labelled {a} ({D.weekday(a)}) and {fmt(eb)} kWh on {b} "
                   f"({D.weekday(b)}), a change of {fmt(pct)}%, but two single dates cannot show that a retrofit worked.")
        g = x.df[x.df["date"].str[:7].isin({a[:7], b[:7]})].groupby("date")[c].sum() / 4
        rng = "; ".join(f"in {m} it ranged from {fmt(g[g.index.str[:7] == m].min())} to "
                        f"{fmt(g[g.index.str[:7] == m].max())} kWh" for m in sorted({a[:7], b[:7]}))
        x.R.answer("The file contains only quarter-hour power values, with no record of any intervention, weather, "
                   f"occupancy or operating changes, the weekdays differ, and daily energy varies widely ({rng}).")
        return
    x.R.answer(f"{c} used {fmt(ea)} kWh on the rows labelled {a} and {fmt(eb)} kWh on the rows labelled {b} "
               f"(sum of kW values / 4), a change of {fmt(eb - ea)} kWh, or {fmt(pct)}% relative to the {a} value.")


def _mean_zero(x):
    c, d = x.cs[0], x.dates[0]
    dd, v = _day(x)
    if not (v > 0).any():
        return
    nz = v[v > 0]
    nzero = int((v == 0).sum())
    if nzero == 0:
        x.R.answer(f"For {c} on the rows labelled {d}, there are no zero values, so both means equal {fmt(v.mean())} kW.")
        return
    a, b = v.mean(), nz.mean()
    x.R.answer(f"For {c} on the rows labelled {d}, the mean of all {len(v)} reported values is {fmt(a)} kW, while the "
               f"mean after dropping the {nzero} zero values ({len(nz)} values left) is {fmt(b)} kW, {fmt(b - a)} kW higher.")
    dst = D.dst_days(x.df).get(d)
    extra = ("; on this March clock-change day the zeros include the 01:00 to 02:00 hour that the publisher fills with "
             "zeros for all points") if dst and dst[0] == "spring" else ""
    x.R.answer("No, they do not measure the same thing: the first is the average power over the whole date label "
               f"including zero rows, the second only over intervals with non-zero readings{extra}.")


def _mean_colleague(x):
    c, d = x.cs[0], x.dates[0]
    dd, v = _day(x)
    if len(v) != 96:
        return
    e = D.kwh(v)
    x.R.answer(f"The mean of the {len(v)} reported {c} power values on the rows labelled {d} is {fmt(v.mean())} kW.")
    x.R.answer(f"Your colleague's {fmt(e)} kWh / 96 = {fmt(e / 96)} kWh is the average energy per quarter-hour, not "
               f"power; mean power is the daily energy divided by 24 hours, {fmt(e)} / 24 = {fmt(e / 24)} kW.")


def _decimal(x):
    tok = re.search(r"\d+,\d{4,}", x.t)
    if not tok:
        return
    v = float(tok.group().replace(",", "."))
    for c in x.cs or x.all:
        hit = x.df[(x.df[c] - v).abs() < 1e-9]
        if len(hit):
            r = hit.iloc[0]
            x.R.answer(f"No. The CSV is semicolon-delimited and uses a decimal comma, so {tok.group()} means "
                       f"{fmt(v)} kW, {c}'s value at {r['timestamp']}, not a six-figure load.")
            x.R.answer(f"The field is the average power in kW over that 15-minute interval; the publisher converts it "
                       f"to energy by dividing by 4, so it represents {fmt(v / 4)} kWh.")
            return


def _peak(x):
    c, d = x.cs[0], x.dates[0]
    dd, v = _day(x)
    if int((v == v.max()).sum()) != 1:
        return
    x.R.answer(f"{c} reaches its highest reported load on the rows labelled {d} at the file label "
               f"{dd.at[v.idxmax(), 'timestamp']}, with {fmt(v.max())} kW (average power over that quarter-hour).")


def _energy(x):
    c, d = x.cs[0], x.dates[0]
    dd, v = _day(x)
    x.R.answer(f"The {len(v)} rows labelled {d} represent {fmt(D.kwh(v))} kWh for {c}.")
    x.R.answer(f"The power column sums to {fmt(v.sum())} kW values; because each value is kW over 15 minutes, the "
               "publisher's convention divides by 4 to get kWh.")


def _series(x):
    n = x.meta.get("num_instances")
    if not n:
        return
    x.R.answer(f"The supplied CSV contains {len(x.all)} client series ({_join(x.all)}), while the original "
               f"{x.meta.get('name')} dataset describes {n} clients.")


def _year_rows(x):
    years = sorted({int(y) for y in re.findall(r"\b(20[01]\d)\b", x.t)})
    if len(years) != 1:
        return
    y = years[0]
    sel = x.df["timestamp"].str[:4] == str(y)
    n, days = int(sel.sum()), x.df.loc[sel, "date"].nunique()
    dup = int(x.df["timestamp"].duplicated().sum())
    leap = (y % 4 == 0 and y % 100 != 0) or y % 400 == 0
    if dup or n != days * 96 or not leap or days != 366:
        return
    x.R.answer(f"{n:,} rows carry a {y} timestamp, 96 for each of its {days} date labels.")
    x.R.answer(f"No, the excess over a 365-day year (365 x 96 = {365 * 96:,}) is not evidence of duplicates: {y} is a "
               f"leap year, so 366 x 96 = {366 * 96:,} quarter-hours are expected, and the file has no duplicate "
               "timestamps.")


def _per_date(x):
    vc = x.df["date"].value_counts()
    odd = vc[vc != 96].sort_index()
    first, last = x.df["timestamp"].iloc[0], x.df["timestamp"].iloc[-1]
    if odd.empty:
        x.R.answer(f"Yes. All {len(vc)} date labels in the file have exactly 96 rows, including the endpoints.")
        return
    if set(odd.index) - {first[:10], last[:10]}:
        return
    exc = _join([f"{d} has {n} row{'s' if n != 1 else ''}" for d, n in odd.items()])
    x.R.answer(f"No. {int((vc == 96).sum()):,} of the {len(vc):,} date labels have exactly 96 rows, but {exc}, because "
               f"the file starts at {first} and ends at {last}.")
    dst = D.dst_days(x.df)
    if dst and all(n == 96 for _, n in dst.values()):
        x.R.answer("The clock-change days also have 96 rows, although the publisher says the March day had only 23 "
                   "hours and the October day 25, so their rows are not 96 literal quarter-hour readings.")


def _endpoints(x):
    df = x.df
    first, last = df["timestamp"].iloc[0], df["timestamp"].iloc[-1]
    ly = last[:4]
    n_last = int((df["timestamp"].str[:4] == ly).sum())
    if n_last != 1 or last[11:16] != "00:00" or first[11:16] != "00:15":
        return
    x.R.answer(f"No. The first timestamp is {first} and the last is {last}, so {ly} has a single row.")
    x.R.answer(f"Because the series starts at 00:15, each label marks the end of its quarter-hour, so the {last} row "
               f"closes the last quarter-hour of {int(ly) - 1}; the {ly} year label covers no {ly} consumption period.")


def _first_positive(x):
    c = x.cs[0]
    p = D.positive_profile(x.df, c)
    txt, _ = x.summary(r"created after")
    if not p or not txt:
        return
    years = sorted({int(y) for y in re.findall(r"\b(20[01]\d)\b", x.t)})
    ys = x.df["timestamp"].str[:4]
    if not years or any(((ys == str(y)) & (x.df[c] > 0)).any() for y in years) or int(p["first"][:4]) <= max(years):
        return
    v = x.df.at[p["first_line"] - 2, c]
    x.R.answer(f"No. The publisher states that some clients were created after 2011 and that their consumption was "
               f"then considered zero, so {c}'s zeros in {_join([str(y) for y in years])} mark the period before it "
               "entered the series, not a customer operating with no demand.")
    x.R.answer(f"Its first positive value is at {p['first']} ({fmt(v)} kW).")


def _closure(x):
    c = x.cs[0]
    p = D.positive_profile(x.df, c)
    if not p or not p["trailing_zeros"]:
        return
    v = x.df.at[p["last_line"] - 2, c]
    x.R.answer(f"{c}'s last positive value is at {p['last']} ({fmt(v)} kW), followed by {p['trailing_zeros']:,} zero "
               f"rows (about {fmt(p['trailing_zeros'] / 96, 1)} days) to the end of the file.")
    tail = ""
    if p["longest_inner"] and p["longest_inner"][2] > p["trailing_zeros"]:
        a, b, n = p["longest_inner"]
        tail = (f", and {c} earlier had a longer run of {n:,} zero rows ({x.df.at[a, 'timestamp']} to "
                f"{x.df.at[b, 'timestamp']}) after which readings resumed")
    x.R.answer("No, it cannot be called a confirmed closure date: the file and metadata contain no closure or status "
               f"information, and zeros are also used as fill{tail}.")


def _identity(x):
    m = x.meta
    if not m or m.get("variables") or m.get("demographics"):
        return
    x.R.answer(f"No. The CSV contains only a timestamp and anonymous client columns ({_join(x.all)}), and the "
               "publisher metadata lists no variables or demographics and describes the clients only as points/clients.")
    x.R.answer("So the clients cannot be identified as municipal offices or mapped to wards from the supplied fields; "
               "that would need an external key.")


def _missing(x):
    t1, _ = x.summary(r"created after")
    t2, _ = x.summary(r"March")
    if str(x.meta.get("has_missing_values", "")).lower() != "no" or not t1 or not t2:
        return
    lead = []
    for c in x.all:
        p = D.positive_profile(x.df, c)
        if p and p["leading_zeros"]:
            lead.append(f"{c} before its first positive value at {p['first']}")
    eg = f" (for example the leading zero blocks of {_join(lead)})" if lead else ""
    x.R.answer("No. 'No missing values' only means there are no blank cells: the publisher fills zeros for clients "
               "created after 2011 and for the 01:00 to 02:00 hour of the March clock-change day.")
    x.R.answer(f"So many zeros are placeholders rather than observed zero load{eg}, and the file has no flag that "
               "separates them from genuine zero readings.")


def _autumn(x):
    txt, _ = x.summary(r"October")
    autumn = [n for k, n in D.dst_days(x.df).values() if k == "autumn"]
    if not txt or not autumn or any(n != 96 for n in autumn):
        return
    x.R.answer("According to the publisher, the October clock-change day has 25 hours but is still stored as 96 "
               "quarter-hour rows, and the values between 1:00 and 2:00 aggregate the consumption of the two "
               "repeated hours.")
    x.R.answer("No, duplicating the supplied rows cannot recover two separate observed hour profiles: each of the four "
               "01:00 to 01:45 rows already holds the combined two-hour consumption, and the split is not in the file.")


def _dst_prove(x):
    dst = D.dst_days(x.df)
    ds = [d for d in x.dates if d in dst]
    if not ds or len(ds) != len(x.dates) or any(dst[d][1] != 96 for d in ds):
        return
    kinds = {dst[d][0] for d in ds}
    if ("spring" in kinds and not x.summary(r"March")[0]) or ("autumn" in kinds and not x.summary(r"October")[0]):
        return
    desc = {"spring": "had only 23 hours, with the 1:00 to 2:00 values set to zero",
            "autumn": "had 25 hours, with the 1:00 to 2:00 values aggregating two hours"}
    parts = [f"{d} {desc[dst[d][0]]}" for d in ds]
    x.R.answer(f"No. {_join(ds)} {'each have' if len(ds) > 1 else 'has'} 96 rows, but the publisher states that "
               f"{_join(parts)}, so the rows do not map one-to-one onto elapsed quarter-hours.")
