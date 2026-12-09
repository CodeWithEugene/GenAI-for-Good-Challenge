"""UCI ElectricityLoadDiagrams20112014, eight-client projection: EightClients_CompletePeriod.csv + PublisherMetadata.json.

Routing is by question wording; clients, dates, labels, prices, caps, savings and budgets are parsed from the text.
Every value is computed from the CSV at run time; definitions and caveats are quoted from the publisher metadata.
"""
import re

from ..core import Question, Retrieval, Sources, fmt, has
from . import _uci_load_data as D
from ._uci_load_answer import compose
from ._uci_load_topics import topics

CSV, META = "EightClients_CompletePeriod.csv", "PublisherMetadata.json"


def match(q: Question) -> bool:
    return Sources(q.source_ids).has(CSV)


class Ctx:
    def __init__(self, q, S, R):
        self.q, self.S, self.R, self.t = q, S, R, q.question
        self.sid = S.sid(CSV)
        self.df = D.load(str(S.path(CSV)))
        self.meta = D.meta(str(S.path(META))) if S.has(META) else {}
        self.all = D.clients(self.df)
        asked = D.parse_clients(q.question)
        self.missing = [c for c in asked if c not in self.all]
        self.cs = [c for c in asked if c in self.all]
        self.dates = [d for d in D.parse_dates(q.question) if (self.df["date"] == d).any()]
        self.labels = D.parse_labels(q.question)

    def day_ev(self, cs, d, claim):
        dd = D.day(self.df, d)
        loc = (f"column{'s' if len(cs) > 1 else ''} {', '.join(cs)}, rows timestamp {dd['timestamp'].iloc[0]} to "
               f"{dd['timestamp'].iloc[-1]} (lines {dd['line'].iloc[0]}-{dd['line'].iloc[-1]})")
        return self.R.ev(self.sid, loc, claim)

    def row_ev(self, cs, label, line, claim):
        return self.R.ev(self.sid, f"column{'s' if len(cs) > 1 else ''} {', '.join(cs)}, timestamp {label} "
                                   f"(line {line})", claim)

    def col_ev(self, cs, claim, loc=None):
        n = len(self.df)
        return self.R.ev(self.sid, loc or f"column{'s' if len(cs) > 1 else ''} {', '.join(cs)}, all rows "
                                          f"(lines 2-{n + 1})", claim)

    def summary(self, key):
        """(sentence, locator) of the metadata summary sentence containing regex key."""
        lines = re.split(r"\r?\n", self.meta.get("additional_info", {}).get("summary", ""))
        for i, ln in enumerate(lines, 1):
            for j, s in enumerate(re.split(r"(?<=\.)\s+", ln.strip()), 1):
                if re.search(key, s, re.I):
                    return s.strip(), f"data.additional_info.summary, line {i}, sentence {j}"
        return None, None

    def meta_note(self, key, lead=""):
        """Quote the summary sentence(s) matching key (a regex or a tuple of regexes, joined in order)."""
        hits = [self.summary(k) for k in ((key,) if isinstance(key, str) else key)]
        if not all(h[0] for h in hits):
            return False
        txt = " ".join(h[0] for h in hits)
        locs = [h[1] for h in hits]
        loc = locs[0] if len(set(locs)) == 1 else locs[0] + " to " + locs[-1].rsplit(", ", 1)[-1]
        if txt and not any(txt in n for n in self.R.notes):
            tag = self.R.ev(self.S.sid(META), loc, txt[:88])
            self.R.note(f"{lead}Publisher metadata: \"{txt}\" [{tag}]")
        return bool(txt)


def _day_line(x, c, d):
    dd = D.day(x.df, d)
    v = dd[c]
    e = D.kwh(v)
    i = v.idxmax()
    z = dd.loc[v == 0, "hm"].tolist()
    nzm = f", mean excl. zeros {fmt(v[v > 0].mean())} kW" if z and (v > 0).any() else ""
    if has(x.t, r"highest|peak|maximum"):
        claim = f"{c} {d}: highest {fmt(v.max())} kW at {dd.at[i, 'hm']}, {len(dd)} rows"
    elif has(x.t, r"\bzeros?\b"):
        claim = f"{c} {d}: {len(z)} zero rows of {len(dd)}, mean {fmt(v.mean())} kW{nzm}"
    elif has(x.t, r"\bmean\b|average"):
        claim = f"{c} {d}: mean {fmt(v.mean())} kW over {len(dd)} rows; energy {fmt(e)} kWh"
    else:
        claim = f"{c} {d}: {len(dd)} rows, sum {fmt(v.sum())} kW-values, energy {fmt(e)} kWh"
    tag = x.day_ev([c], d, claim)
    zs = "none" if not z else f"{len(z)} ({', '.join(z) if len(z) <= 12 else ', '.join(z[:12]) + ' ...'})"
    nz = f"; mean of the {int((v > 0).sum())} non-zero values = {fmt(v[v > 0].mean())} kW" if z and (v > 0).any() else ""
    x.R.fact(f"{c}, rows labelled {d} ({D.weekday(d)}; {len(dd)} rows, {dd['hm'].iloc[0]} to {dd['hm'].iloc[-1]}): "
             f"energy = sum of kW values / 4 = {fmt(v.sum())} / 4 = {fmt(e)} kWh; mean reported power over all "
             f"{len(dd)} values = {fmt(v.mean())} kW{nz}; highest reported power {fmt(v.max())} kW at label "
             f"{dd.at[i, 'timestamp']}; zero values: {zs} [{tag}]")
    return e


def _knapsack(x, sav, budget):
    d = x.dates[0]
    items = []
    for c, pct, cost in sav:
        e = D.kwh(D.day(x.df, d)[c])
        items.append((c, e * pct / 100, cost))
        tag = x.day_ev([c], d, f"{c} {d}: energy {fmt(e)} kWh (sum of kW values / 4)")
        x.R.fact(f"{c}: baseline {fmt(e)} kWh on rows labelled {d} x {pct:g}% = saving {fmt(e * pct / 100)} kWh, "
                 f"cost €{cost:,.0f} [{tag}]")
    rows = D.knapsack(items, budget)
    feas = [r for r in rows if r[3] and r[0]]
    lines = [f"{' + '.join(n)}: cost €{c:,.0f}, saving {fmt(s)} kWh" + ("" if ok else " (over budget)")
             for n, s, c, ok in rows if n]
    best = feas[0] if feas else None
    ties = [r for r in feas if abs(r[1] - best[1]) < 1e-9] if best else []
    x.R.fact(f"All subsets against the €{budget:,.0f} budget: " + "; ".join(lines) + ".")
    if best:
        x.R.fact(f"Best feasible subset: {' + '.join(best[0])} only, saving {fmt(best[1])} kWh for €{best[2]:,.0f}"
                 + (" (tie with another subset)" if len(ties) > 1 else "")
                 + "; the best other feasible subset saves "
                 + (f"{fmt(feas[1][1])} kWh ({' + '.join(feas[1][0])})" if len(feas) > 1 else "nothing") + ".")
    x.R.note("Savings and costs are hypothetical values from the question; savings are applied to the literal "
             "date-label energy (sum of kW values / 4) of the baseline date.")


def _tariff(x, bands, c, d):
    dd = D.day(x.df, d)
    out, left = D.tariff_cost(dd, c, bands)
    parts = [f"{n} labels {a}-{b} at €{p:g}/kWh: {fmt(e)} kWh x {p:g} = €{fmt(cost)}" for p, a, b, n, e, cost in out]
    tag = x.day_ev([c], d, f"{c} {d}: " + ", ".join(f"{n} labels {fmt(e)} kWh at €{p:g}" for p, a, b, n, e, cost in out))
    total = sum(o[5] for o in out)
    x.R.fact(f"Tariff cost for {c} on rows labelled {d} (literal labels, no shifting): " + "; ".join(parts)
             + f"; total = €{fmt(total)} (unrounded {total:.4f}) [{tag}]" + (f"; {left} rows unpriced" if left else ""))


def _combined(x, d, cap):
    dd = D.day(x.df, d)
    cs = x.cs
    tot = D.combined(dd, cs)
    i = tot.idxmax()
    maxes = [(c, dd[c].max(), dd.at[dd[c].idxmax(), "hm"]) for c in cs]
    smax = sum(m for _, m, _ in maxes)
    tag = x.day_ev(cs, d, f"combined {'+'.join(cs)} on {d}: peak {fmt(tot.max())} kW at {dd.at[i, 'hm']}")
    x.R.fact(f"Combined reported power of {', '.join(cs)} on rows labelled {d}: highest simultaneous total "
             f"{fmt(tot.max())} kW at label {dd.at[i, 'timestamp']} ("
             + ", ".join(f"{c} {fmt(dd.at[i, c])}" for c in cs) + f" kW) [{tag}]")
    x.R.fact("Separate maxima: " + "; ".join(f"{c} {fmt(m)} kW at {h}" for c, m, h in maxes)
             + f"; sum of separate maxima = {fmt(smax)} kW, which is {fmt(smax - tot.max())} kW "
             f"({fmt((smax - tot.max()) / tot.max() * 100)}%) above the simultaneous peak, because the clients "
             "peak at different labels.")
    if cap is not None:
        s = D.cap_stats(dd, cs, cap)
        if s["n_over"] == 0:
            x.R.fact(f"{fmt(cap)} kW cap: covers every label on {d} (combined peak {fmt(s['max_total'])} kW).")
        else:
            x.R.fact(f"{fmt(cap)} kW cap: NOT covered at {s['n_over']} of {len(dd)} labels on {d} "
                     f"(first {s['first_over'][11:16]}, last {s['last_over'][11:16]}); largest excess "
                     f"{fmt(s['max_excess'])} kW at label {s['max_label']} (combined {fmt(s['max_total'])} kW).")
            x.R.fact(f"Energy removed by capping at {fmt(cap)} kW = sum over labels of max(0, combined - cap) / 4 "
                     f"= {fmt(s['removed_kwh'] * 4)} / 4 = {fmt(s['removed_kwh'])} kWh (no rebound).")


def _compare(x, c, ds):
    a, b = sorted(ds[:2])
    ea, eb = (D.kwh(D.day(x.df, d)[c]) for d in (a, b))
    x.R.fact(f"{c} change from {a} to {b}: {fmt(eb)} - {fmt(ea)} = {fmt(eb - ea)} kWh = "
             f"{fmt((eb - ea) / ea * 100)}% relative to the {a} value.")
    if has(x.t, r"retrofit|proof|prove|caus|efficien|worked|evidence|attribut"):
        mon = x.df[x.df["date"].str[:7].isin({a[:7], b[:7]})]
        g = mon.groupby("date")[c].sum() / 4
        for m in sorted({a[:7], b[:7]}):
            gm = g[g.index.str[:7] == m]
            x.R.fact(f"Context, {c} daily energy across {m} ({len(gm)} date labels): min {fmt(gm.min())}, "
                      f"mean {fmt(gm.mean())}, max {fmt(gm.max())} kWh; single days vary widely.")
        x.R.note(f"Two single date labels ({D.weekday(a)} {a} vs {D.weekday(b)} {b}) cannot prove a retrofit "
                 "effect: the file has no intervention, occupancy, weather or tariff fields, the weekdays differ, "
                 "and day-to-day variation is large; a causal claim needs longer, comparable periods and a record "
                 "of the intervention.")


def retrieve(q: Question, S: Sources, R: Retrieval) -> None:
    x = Ctx(q, S, R)
    t = q.question
    if x.missing:
        R.fact(f"Not in this file: {', '.join(x.missing)}. The CSV has only these client columns: {', '.join(x.all)}.")
    sav, budget = D.parse_savings(t), D.parse_budget(t)
    bands, cap = D.parse_tariff(t), D.parse_cap(t)
    done = False
    if sav and budget is not None and x.dates:
        _knapsack(x, sav, budget)
        done = True
    elif bands and x.cs and x.dates:
        for c in x.cs:
            for d in x.dates:
                _tariff(x, bands, c, d)
        done = True
    if x.dates and len(x.cs) > 1 and not sav and (cap is not None or has(t, r"combined|simultaneous|together|aggregate|"
                                                                           r"total|maxima|sum of")):
        for d in x.dates:
            _combined(x, d, cap)
        done = True
    if x.cs and x.dates and len(x.cs) * len(x.dates) <= 8 and not sav:
        for c in x.cs:
            for d in x.dates:
                e = _day_line(x, c, d)
                if has(t, r"divid|/ ?96|colleague") and len(x.dates) == 1:
                    R.fact(f"Daily kWh / 96 = {fmt(e)} / 96 = {fmt(e / 96)} kWh: that is the average ENERGY per "
                           f"quarter-hour row, not power. Mean power = daily kWh / 24 h = {fmt(e / 24)} kW, equal to "
                           "the mean of the reported kW values.")
        if len(x.cs) == 1 and len(x.dates) >= 2:
            _compare(x, x.cs[0], x.dates)
        done = True
    done = topics(x) or done
    x.meta_note((r"kW of each", r"kWh"))
    R.note("Each value is the client's average power in kW over a 15-minute interval, so energy in kWh = value / 4. "
           "Timestamps are used as literal labels (rows labelled D = D 00:00:00 to D 23:45:00), without shifting.")
    if not done:
        from ._uci_load_topics import overview
        overview(x)
    try:
        compose(x)
    except Exception:  # noqa: BLE001 - a failed composition must not lose the facts; the model fallback answers
        R.answers.clear()
