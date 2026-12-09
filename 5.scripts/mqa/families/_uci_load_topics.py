"""Coverage, label, zero and clock-change topics for the uci_load_diagrams family (wording-routed)."""
import re

from ..core import fmt, has
from . import _uci_load_data as D


def _series_count(x):
    m = x.meta
    tag = x.col_ev(x.all, f"header: timestamp + {len(x.all)} client columns", loc="header row (line 1)")
    x.R.fact(f"The supplied CSV has {len(x.all)} client series (columns {', '.join(x.all)}) plus the timestamp "
             f"column [{tag}].")
    if m:
        t2 = x.R.ev(x.S.sid("PublisherMetadata.json"), "data.abstract and data.num_instances",
                    f"{m.get('abstract', '').strip()} num_instances = {m.get('num_instances')}")
        x.R.fact(f"The original dataset ({m.get('name')}) describes {m.get('num_instances')} clients: "
                 f"\"{m.get('abstract', '').strip()}\" [{t2}]. The file is an {len(x.all)}-client projection.")


def _year_rows(x, years):
    df = x.df
    vc = df["timestamp"].str[:4].value_counts()
    dup = int(df["timestamp"].duplicated().sum())
    for y in years:
        n = int(vc.get(str(y), 0))
        days = df.loc[df["timestamp"].str[:4] == str(y), "date"].nunique()
        tag = x.R.ev(x.sid, f"column timestamp, rows starting {y}-", f"{n} rows with a {y} timestamp")
        leap = (y % 4 == 0 and y % 100 != 0) or y % 400 == 0
        x.R.fact(f"Rows with a {y} timestamp: {n} [{tag}], over {days} date labels; {y} is "
                 f"{'a leap year (366 days)' if leap else 'not a leap year (365 days)'}; 365 x 96 = 35,040 and "
                 f"366 x 96 = 35,136.")
    x.R.fact(f"Duplicate timestamps in the file: {dup}. Rows per year label: "
             + ", ".join(f"{k}: {v}" for k, v in sorted(vc.items())) + ".")


def _per_date(x):
    vc = x.df["date"].value_counts()
    odd = vc[vc != 96].sort_index()
    tag = x.R.ev(x.sid, "column timestamp, rows grouped by date label",
                 f"{int((vc == 96).sum())} of {len(vc)} date labels have 96 rows"
                 + "".join(f"; {d} has {n}" for d, n in odd.items()))
    x.R.fact(f"Rows per date label: {int((vc == 96).sum())} of {len(vc)} date labels have exactly 96 rows; "
             "exceptions: " + ("; ".join(f"{d} has {n} row{'s' if n != 1 else ''}" for d, n in odd.items()) or "none")
             + f" [{tag}].")
    first, last = x.df.iloc[0], x.df.iloc[-1]
    x.R.fact(f"Endpoints: the file starts at {first['timestamp']} (line {first['line']}), so the first date label "
             f"lacks 00:00:00; it ends with the single row {last['timestamp']} (line {last['line']}).")


def _endpoints(x):
    df = x.df
    first, last = df.iloc[0], df.iloc[-1]
    tag = x.R.ev(x.sid, f"column timestamp, lines {first['line']} and {last['line']}",
                 f"first {first['timestamp']}, last {last['timestamp']}")
    ly = last["timestamp"][:4]
    n_last = int((df["timestamp"].str[:4] == ly).sum())
    x.R.fact(f"First timestamp {first['timestamp']}, last timestamp {last['timestamp']} [{tag}]; rows labelled "
             f"{ly}: {n_last}.")
    x.R.fact(f"Interpretation: the series begins at 00:15, so each label marks the end of its 15-minute interval; "
             f"the final {last['timestamp']} row closes the last quarter-hour of the previous day. A {ly} year label "
             f"on {n_last} row(s) is not a year (or even a day) of {ly} consumption.")


def _profiles(x, cs, years):
    df = x.df
    for c in cs:
        p = D.positive_profile(df, c)
        if p is None:
            x.R.fact(f"{c}: no positive value anywhere in the file [{x.col_ev([c], f'{c} all zero')}].")
            continue
        t1 = x.row_ev([c], p["first"], p["first_line"], f"{c} first positive value: {fmt(df.at[p['first_line'] - 2, c])} kW")
        t2 = x.row_ev([c], p["last"], p["last_line"], f"{c} last positive value: {fmt(df.at[p['last_line'] - 2, c])} kW")
        tail = (f"followed by {p['trailing_zeros']} trailing zero rows (about {fmt(p['trailing_zeros'] / 96, 1)} days) "
                "to the end of the file") if p["trailing_zeros"] else "which is the file's final row"
        x.R.fact(f"{c}: first positive value at {p['first']} ({fmt(df.at[p['first_line'] - 2, c])} kW) [{t1}], after "
                 f"{p['leading_zeros']} leading zero rows; last positive value at {p['last']} "
                 f"({fmt(df.at[p['last_line'] - 2, c])} kW) [{t2}], {tail}.")
        if p["longest_inner"]:
            a, b, n = p["longest_inner"]
            t3 = x.R.ev(x.sid, f"column {c}, timestamp {df.at[a, 'timestamp']} to {df.at[b, 'timestamp']} "
                               f"(lines {df.at[a, 'line']}-{df.at[b, 'line']})", f"{c} longest interior zero run: {n} rows")
            x.R.fact(f"{c}: {p['interior_zero_rows']} zero rows lie between its first and last positive values; the "
                     f"longest interior zero run is {n} rows ({fmt(n / 96, 1)} days), {df.at[a, 'timestamp']} to "
                     f"{df.at[b, 'timestamp']}, after which positive values resumed [{t3}].")
        if years:
            ys = df["timestamp"].str[:4]
            x.R.fact(f"{c} positive rows by year label: " + ", ".join(
                f"{y}: {int(((ys == str(y)) & (df[c] > 0)).sum())} of {int((ys == str(y)).sum())}" for y in years) + ".")


def _identity(x):
    m = x.meta
    tag = x.col_ev(x.all, "only timestamp and anonymous MT_ client columns", loc="header row (line 1)")
    x.R.fact(f"The CSV fields are only: timestamp, {', '.join(x.all)} [{tag}]. There is no client name, type, "
             "sector, address, coordinate or ward field.")
    if m:
        t2 = x.R.ev(x.S.sid("PublisherMetadata.json"), "data.variables, data.demographics, data.abstract",
                    "variables [], demographics []; abstract: 370 points/clients")
        x.R.fact(f"Publisher metadata lists no variables ({m.get('variables')}) and no demographics "
                 f"({m.get('demographics')}); clients are only described as \"points/clients\" [{t2}]. So the file "
                 "cannot identify municipal offices or map clients to wards; that would need an external key.")


def _zero_counts(x):
    z = {c: int((x.df[c] == 0).sum()) for c in x.all}
    tag = x.col_ev(x.all, "zero rows per client: " + ", ".join(f"{c} {n}" for c, n in z.items()))
    x.R.fact(f"Zero values per client over {len(x.df)} rows: " + ", ".join(f"{c} {n}" for c, n in z.items()) + f" [{tag}].")
    lead, later = [], []
    for c in x.all:
        p = D.positive_profile(x.df, c)
        if p and p["leading_zeros"] > 0:
            lead.append(f"{c} zero until {p['first']} ({p['leading_zeros']} rows)")
        if p and p["interior_zero_rows"] + p["trailing_zeros"]:
            later.append(f"{c} {p['interior_zero_rows'] + p['trailing_zeros']}")
    if lead:
        x.R.fact("Leading zero blocks (client not yet created, per the publisher): " + "; ".join(lead) + ".")
    if later:
        x.R.fact("Zeros after each client's first positive value (the creation rule does not cover these; the publisher "
                 "explains only the spring clock-change-hour zeros among them): " + ", ".join(later) + ".")


def _label_values(x, label):
    df = x.df
    r = df[df["timestamp"] == label]
    if r.empty:
        x.R.fact(f"No row is labelled {label} in the file.")
        return
    r = r.iloc[0]
    cs = x.cs or x.all
    tag = x.row_ev(x.all, label, r["line"], "values at this label: " + ", ".join(f"{c} {fmt(r[c])}" for c in cs) + " kW")
    x.R.fact(f"At label {label} (line {r['line']}): " + ", ".join(
        f"{c} = {fmt(r[c])} kW" + (" (zero)" if r[c] == 0 else " (NOT zero)") for c in cs) + f" [{tag}].")
    others = [c for c in x.all if c not in cs]
    if others:
        x.R.fact(f"Other clients at {label}: " + ", ".join(f"{c} {fmt(r[c])} kW" for c in others)
                 + f"; non-zero clients at this label: {sum(r[c] != 0 for c in x.all)} of {len(x.all)}.")


def _zero_window(x, c, d, win):
    dd = D.day(x.df, d)
    z = dd[dd[c] == 0]
    lo, hi = win
    inside = z[(z["hm"] >= lo) & (z["hm"] < hi)]
    outside = z.drop(inside.index)
    tag = x.day_ev([c], d, f"{c} {d}: {len(z)} zero rows")
    x.R.fact(f"{c} on {d}: {len(z)} zero rows ({', '.join(z['hm'])}); {len(inside)} fall in {lo} up to (not "
             f"including) {hi}, {len(outside)} fall outside" + (f" ({', '.join(outside['hm'])})" if len(outside) else "")
             + f". Verdict: {'all confined to the window' if outside.empty else 'NOT all confined to the window'} [{tag}].")


def _dst(x, dst):
    kinds = [k for k in ("spring", "autumn") if has(x.t, {"spring": r"spring|march|missing hour|23 hour",
                                                          "autumn": r"autumn|october|repeated|25 hour"}[k])] \
        or ["spring", "autumn"]
    for k in kinds:
        ds = [d for d, (kk, _) in dst.items() if kk == k]
        if not ds:
            continue
        tag = x.R.ev(x.sid, "column timestamp, date labels " + ", ".join(ds), f"{k} clock-change days, 96 rows each")
        x.R.fact(f"{k.capitalize()} clock-change dates in the file (last Sunday of {'March' if k == 'spring' else 'October'}"
                 f"): " + ", ".join(f"{d} ({dst[d][1]} rows)" for d in ds)
                 + f"; each has one row per label, 4 rows for 01:00-01:45, no duplicated labels [{tag}].")
        for d in [d for d in x.dates if d in ds]:
            w = D.day(x.df, d)
            w = w[(w["hm"] >= "01:00") & (w["hm"] < "02:00")]
            zc = [c for c in x.all if (w[c] == 0).all()]
            x.R.fact(f"On {d}, labels 01:00-01:45: all four values zero for {', '.join(zc) or 'no client'}; "
                     f"not all zero for {', '.join(c for c in x.all if c not in zc) or 'none'}.")
    if "spring" in kinds:
        x.meta_note(r"March")
    if "autumn" in kinds:
        x.meta_note(r"October")
    x.meta_note((r"Portuguese hour", r"96 measures"))


def topics(x) -> bool:
    t, R = x.t, x.R
    hit = False
    years = sorted({int(y) for y in re.findall(r"\b(20[01]\d)\b", t)})
    if has(t, r"how many (client|series|column|customer|meter)|client series|series are"):
        _series_count(x)
        hit = True
    if has(t, r"how many rows|rows carry|rows (have|with)") and years and not x.dates:
        _year_rows(x, years)
        R.note("A leap year has 366 days x 96 quarter-hours; extra rows over a 365-day year are not duplicates when "
               "every timestamp is unique.")
        hit = True
    if has(t, r"96 readings|readings per (day|date)|every date|endpoint|per date label"):
        _per_date(x)
        hit = True
    if has(t, r"first and last timestamp|year label|(19|20)\d\d row|endpoint|year of (19|20)\d\d"):
        _endpoints(x)
        hit = True
    if x.cs and has(t, r"first positive|last positive|first non.?zero|last non.?zero|ends with zero|all zero|"
                       r"closure|clos(ed|ing)|operating|started|connected"):
        _profiles(x, x.cs, years)
        x.meta_note((r"created after", r"considered zero"))
        R.note("The metadata gives no client start, closure or disconnection dates; a run of zeros is not a confirmed "
               "operational status (zeros also fill periods before a client existed and the spring clock-change hour).")
        hit = True
    if has(t, r"municipal|ward|map (them|clients)|identity|identif|address|locat|which (of these )?clients are"):
        _identity(x)
        hit = True
    if has(t, r"missing value|observed zero|zero load"):
        x.meta_note(r"missing")
        _zero_counts(x)
        x.meta_note((r"created after", r"considered zero"), "Zeros as fill: ")
        x.meta_note(r"March", "Zeros as fill: ")
        R.note("So 'no missing values' means no blank cells: some zeros are placeholders (client not yet created, "
               "spring clock-change hour), not observed zero load; the file has no flag separating the two.")
        hit = True
    for lab in x.labels:
        _label_values(x, lab)
        hit = True
    win = D.parse_window(t)
    if win and has(t, r"zero") and x.cs and x.dates:
        for c in x.cs:
            for d in x.dates:
                _zero_window(x, c, d, win)
        hit = True
    dst = D.dst_days(x.df)
    if has(t, r"clock|daylight|\bdst\b|missing hour|repeated|autumn hour|spring|physical hour|time change|"
              r"elapsed quarter"):
        _dst(x, dst)
        if has(t, r"duplicat|recover|separate"):
            R.note("The repeated autumn hour is stored as one set of four rows whose values aggregate two hours; "
                   "duplicating those rows would copy the same aggregate, not recover two observed hour profiles.")
        if has(t, r"prove|uniform|one.to.one|physical|elapsed"):
            R.note("96 rows on a clock-change day do not mean 96 elapsed quarter-hours: the spring day had 23 hours "
                   "(01:00-02:00 rows are placeholders) and the autumn day 25 hours (01:00-02:00 rows hold two hours).")
        hit = True
    else:
        for d in [d for d in x.dates if d in dst]:
            k = dst[d][0]
            x.R.fact(f"{d} is the {k} clock-change day (last Sunday of {'March' if k == 'spring' else 'October'}); "
                     f"it still has {dst[d][1]} rows.")
            x.meta_note(r"March" if k == "spring" else r"October")
    if has(t, r"decimal|six.figure|separator|comma") or re.search(r"\d,\d{4,}", t):
        _decimal(x)
        hit = True
    if has(t, r"\bmean\b|average") and x.cs and x.dates and has(t, r"zero"):
        for c in x.cs:
            for d in x.dates:
                v = D.day(x.df, d)[c]
                if (v == 0).any() and (v > 0).any():
                    a, b = v.mean(), v[v > 0].mean()
                    x.R.fact(f"{c} {d}: mean of all {len(v)} values {fmt(a)} kW vs mean of {int((v > 0).sum())} "
                             f"non-zero values {fmt(b)} kW; dropping zeros raises the mean by {fmt(b - a)} kW "
                             f"({fmt((b - a) / a * 100)}%).")
        R.note("The all-values mean includes zero rows; the non-zero mean drops them and so describes only the "
               "intervals with recorded consumption. They answer different questions and are not interchangeable.")
    return hit


def _decimal(x):
    tok = re.search(r"\d+,\d{4,}", x.t)
    cs = x.cs or x.all
    x.meta_note((r"kW of each", r"kWh"), "")
    tv = x.R.ev(x.S.sid("PublisherMetadata.json"), "data.variable_info", "semicolon-separated; values are kW floats")
    if not tok:
        x.R.fact(f"The CSV uses ';' as delimiter and ',' as decimal separator [{tv}].")
        return
    v = float(tok.group().replace(",", "."))
    df = x.df
    for c in cs:
        hit = df[(df[c] - v).abs() < 1e-9]
        if len(hit):
            r = hit.iloc[0]
            tag = x.row_ev([c], r["timestamp"], r["line"], f"{c} = {tok.group()} (decimal comma) = {v:.6f} kW")
            x.R.fact(f"{tok.group()} is written with a decimal comma (the CSV delimiter is ';' [{tv}]): it is "
                     f"{fmt(v)} kW, not a six-figure number. It is {c} at {r['timestamp']} (line {r['line']}) [{tag}]: "
                     f"average power over that 15-minute interval, i.e. {fmt(v)} / 4 = {fmt(v / 4)} kWh of energy.")
            return
    x.R.fact(f"{tok.group()} read with a decimal comma = {fmt(v)} kW (CSV delimiter ';', decimal ',') [{tv}].")


def overview(x):
    df = x.df
    tag = x.col_ev(x.all, f"{len(df)} rows x {len(x.all)} clients")
    x.R.fact(f"File: {len(df)} rows, {df['timestamp'].iloc[0]} to {df['timestamp'].iloc[-1]}, clients "
             f"{', '.join(x.all)} [{tag}].")
    for c in x.all:
        p = D.positive_profile(df, c)
        x.R.fact(f"{c}: total {fmt(D.kwh(df[c]))} kWh; zeros {int((df[c] == 0).sum())}; "
                 + (f"positive {p['first']} to {p['last']}" if p else "never positive") + ".")
    for k in ((r"created after", r"considered zero"), r"March", r"October", r"missing"):
        x.meta_note(k)
