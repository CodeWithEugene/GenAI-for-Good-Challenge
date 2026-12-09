"""Composed final answers for the ENB2012 filter questions (compare two levels, or pick extremes in a subset).

Called from uci_enb2012.filtered with values it has already computed; every figure is formatted here.
"""
from statistics import mean

from ..core import fmt, has
from . import _uci_enb2012_calc as C


DISP = {"<=": "≤", ">=": "≥"}


def _cond_text(filters):
    return C.listing([f"{v} {DISP.get(op, op)} {C.num(val)}" for v, op, val in filters])


def _answer_compare(c, filters, cmp_var, v1, v2, grp, ys, others):
    pre = f"With {_cond_text(filters)}, " if filters else ""
    g1, g2 = grp[v1], grp[v2]
    single = len(g1) == 1 and len(g2) == 1
    rows = lambda g: f"row {g[0]['row']}" if len(g) == 1 else (
        f"n = {len(g)}, rows {C.listing([r['row'] for r in g])}" if len(g) <= 5 else f"n = {len(g)} configurations")
    first = True
    for y in ys:
        a, b = (mean(float(r[y]) for r in g) for g in (g1, g2))
        if single:
            txt = (f"{y} is {C.num(a)} at {cmp_var} = {C.num(v1)} ({rows(g1)}) and {C.num(b)} at {cmp_var} = "
                   f"{C.num(v2)} ({rows(g2)})")
        else:
            txt = (f"mean {y} is {fmt(a)} for {cmp_var} = {C.num(v1)} ({rows(g1)}) and {fmt(b)} for {cmp_var} = "
                   f"{C.num(v2)} ({rows(g2)})")
        pct = (b - a) / a * 100
        c.R.answer((pre if first else "") + (txt if pre and first else txt[:1].upper() + txt[1:]) + ".")
        c.R.answer(f"That is {'an increase' if b > a else 'a decrease'} of {fmt(abs(b - a))}, or {fmt(abs(pct))}% "
                   f"relative to the {cmp_var} = {C.num(v1)} value.")
        first = False
    asked = has(c.t, r"matched|same .*setting|held constant|like-for-like|confound|fair comparison")
    yn = C.yesno(c.t)
    s1 = lambda f, g: sorted({C.num(r[f]) for r in g}, key=float)
    diff = [f for f in others if s1(f, g1) != s1(f, g2)]
    if not asked and not diff:  # unasked: caveat only when the groups really differ in other features
        return
    if not diff:
        c.R.answer(f"{'Yes, i' if yn else 'I'}t is a matched comparison: both groups contain the same settings of "
                   f"{C.listing(others)}.")
        return
    f = diff[0]
    excl = not set(s1(f, g1)) & {C.num(r[f]) for r in C.select(c.recs, [(cmp_var, "=", v2)])}
    c.R.answer(f"{'No, i' if yn else 'I'}t is not a matched comparison: {c.d(f)} is {C.listing(s1(f, g1))} in the "
               f"{cmp_var} = {C.num(v1)} group but {C.listing(s1(f, g2))} in the {cmp_var} = {C.num(v2)} group"
               + (f" ({f} = {C.listing(s1(f, g1))} never occurs with {cmp_var} = {C.num(v2)} in the table)" if excl else "")
               + (f", and {C.listing(diff[1:])} also differ" if len(diff) > 1 else "")
               + f", so the difference mixes the {cmp_var} change with a change in {C.listing(diff)}.")


def _answer_subset(c, filters, sub, vary, ys, w):
    asks_spread = has(c.t, r"spread|\brange\b|difference between the (largest|highest)")
    asks_min = has(c.t, r"smallest|lowest|minimi[sz]|minimum|\bleast\b")
    asks_max = has(c.t, r"largest|highest|maximi[sz]|maximum")
    if not (asks_spread or asks_min or asks_max):
        return
    by_row = any(op != "=" for _, op, _ in filters) or len(vary) != 1
    full = by_row or ys == ["S"] or has(c.t, r"both responses")

    def who(rs):
        resp = lambda r: f": Y1 = {C.num(r['Y1'])}, Y2 = {C.num(r['Y2'])}" if full else ""
        if by_row:
            return C.listing([f"worksheet row {r['row']} (Y1 = {C.num(r['Y1'])}, Y2 = {C.num(r['Y2'])})" for r in rs])
        v = vary[0]
        return (f"{v} = {C.listing([C.num(r[v]) for r in rs])} (row{'s' if len(rs) > 1 else ''} "
                + ("; " if full else ", ").join(f"{r['row']}{resp(r)}" for r in rs) + ")")
    tie = lambda rs: f", a tie between {len(rs)} rows" if len(rs) > 1 else (", with no tie" if has(c.t, r"\bties?\b") else "")
    val = lambda y, x: fmt(x) if y == "S" else C.num(x)
    if all(op == "=" for _, op, _ in filters):
        pre = f"For {_cond_text(filters)}, " if filters else ""
    else:
        pre = f"Among the {len(sub)} rows with {_cond_text(filters)}, "
    name = lambda y: "hypothetical score S" if y == "S" else y
    first = True
    for y in ys:
        lo, lrows = C.argext(sub, y, min)
        hi, hrows = C.argext(sub, y, max)
        p = pre if first else ""
        if asks_spread:
            txt = (f"{name(y)} ranges from {val(y, lo)} at {who(lrows)} to {val(y, hi)} at {who(hrows)}, a spread of "
                   f"{fmt(hi - lo)}.")
        elif asks_min:
            txt = f"the smallest {name(y)} is {val(y, lo)}, at {who(lrows)}{tie(lrows)}."
        else:
            txt = f"the largest {name(y)} is {val(y, hi)}, at {who(hrows)}{tie(hrows)}."
        c.R.answer(p + (txt if p else txt[:1].upper() + txt[1:]))
        first = False
    if ys == ["S"] and not by_row and 2 <= len(sub) <= 6:
        best = C.argext(sub, "S", min)[1] if asks_min else C.argext(sub, "S", max)[1]
        rest = [r for r in sub if r not in best]
        if rest:
            c.R.answer(f"The other settings score " + ", ".join(f"{vary[0]} = {C.num(r[vary[0]])}: {fmt(r['S'])}" for r in rest)
                       + f" (S = {C.num(w[0])} x Y1 + {C.num(w[1])} x Y2, a question-defined hypothetical score).")
