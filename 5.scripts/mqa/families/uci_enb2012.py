"""UCI Energy Efficiency (ENB2012): workbook ENB2012_data.xlsx, UCI data.csv, Metadata.json, SourceGuide.txt.

The workbook table (header row 1, X1..X8, Y1, Y2) is the default source at native precision; row numbers are
physical worksheet rows. Questions are routed by wording; every parameter (feature values, thresholds, rows,
cells, tolerances) is parsed from the question text.
"""
import json
import re
from statistics import mean

from ..core import Question, Retrieval, Sources, fmt, has, norm
from . import _uci_enb2012_calc as C
from ._uci_enb2012_struct import codes, coverage, cross_counts, except_groups, identity, pairs, templates

WB, CSV, META, GUIDE = "ENB2012_data.xlsx", "data.csv", "Metadata.json", "SourceGuide.txt"
NUM = r"-?\d+(?:\.\d+)?"
OPS = {"=": "=", "≤": "<=", "<=": "<=", "≥": ">=", ">=": ">=", "<": "<", ">": ">"}


def match(q: Question) -> bool:
    return Sources(q.source_ids).has(WB)


class Ctx:
    def __init__(self, q, S, R):
        self.q, self.S, self.R, self.t = q, S, R, norm(q.question)
        self.wsid = S.sid(WB)
        self.wb = C.workbook(str(S.path(WB)))
        self.recs, self.sheet = self.wb["recs"], self.wb["sheet"]
        self.meta = json.loads(S.text(META))["data"] if S.has(META) else {}
        self.var = {v["name"]: v for v in self.meta.get("variables", [])}
        self.full = f"{self.wb['first_col']}{{r}}:{self.wb['last_col']}{{r}}"

    def d(self, v):
        return f"{v} ({self.var[v]['description']})" if v in self.var else v

    def rows_ev(self, rows, claim, cols=None):
        rows = sorted(rows)
        cells = cols or f"{self.wb['first_col']}:{self.wb['last_col']}"
        if ":" in cells and cells.split(":")[0][-1].isdigit():
            return self.R.ev(self.wsid, f"sheet {self.sheet}, cells {cells}", claim)
        shown = ", ".join(map(str, rows[:12])) + (f" and {len(rows) - 12} more" if len(rows) > 12 else "")
        return self.R.ev(self.wsid, f"sheet {self.sheet}, row{'s' if len(rows) > 1 else ''} {shown}, columns {cells}",
                         claim)

    def all_ev(self, claim, cols=None):
        cells = cols or f"{self.wb['first_col']}:{self.wb['last_col']}"
        return self.R.ev(self.wsid, f"sheet {self.sheet}, rows 2 to {self.wb['last_row']}, columns {cells}", claim)

    def meta_ev(self, path, claim):
        return self.R.ev(self.S.sid(META), path, claim) if self.S.has(META) else "metadata absent"

    def guide_ev(self, claim):
        return self.R.ev(self.S.sid(GUIDE), "paragraph 2", claim) if self.S.has(GUIDE) else ""

    def line(self, r, show):
        return f"row {r['row']}: " + ", ".join(f"{v}={C.num(r[v])}" for v in show)


def _conds(t):
    out = [(m.group(1).upper(), OPS[m.group(2)], float(m.group(3)))
           for m in re.finditer(rf"\b([xy][1-8])\s*(<=|>=|≤|≥|=|<|>)\s*({NUM})(?![\d.]*\s*[x×*]\s*[xy]\d)", t)]
    m = re.search(rf"\b([xy][1-8]) (?:goes|changes|moves) from ({NUM}) to ({NUM})", t)
    if m:
        out += [(m.group(1).upper(), "=", float(m.group(2))), (m.group(1).upper(), "=", float(m.group(3)))]
    return out


def _ys(t, exclude=()):
    ys = [y for y in ("Y1", "Y2") if re.search(rf"\b{y.lower()}\b", t) and y not in exclude]
    return ys or ["Y1", "Y2"]


def _score(t):
    """Weights of a question-defined score S = (a*Y1 + b*Y2)/k, or None."""
    m = re.search(rf"\(?\s*({NUM})?\s*\*?\s*y1\s*\+\s*({NUM})?\s*\*?\s*y2\s*\)?\s*/\s*({NUM})", t)
    if m and "α" not in t:
        k = float(m.group(3))
        return float(m.group(1) or 1) / k, float(m.group(2) or 1) / k
    return None


def filtered(c):
    conds = _conds(c.t)
    if not conds:
        return False
    eq_vals = {}
    for v, op, val in conds:
        if op == "=":
            if val not in eq_vals.setdefault(v, []):
                eq_vals[v].append(val)
    cmp_var = next((v for v, vals in eq_vals.items() if len(vals) > 1), None)
    filters = [(v, op, val) for v, op, val in conds if v != cmp_var]
    fdesc = ", ".join(f"{v} {op} {C.num(val)}" for v, op, val in filters) or "all rows"
    ys = _ys(c.t, exclude={v for v, _, _ in filters})
    R = c.R
    if cmp_var:
        grp = {}
        for val in eq_vals[cmp_var]:
            sub = C.select(c.recs, filters + [(cmp_var, "=", val)])
            grp[val] = sub
            if not sub:
                R.fact(f"No worksheet row has {fdesc} and {cmp_var} = {C.num(val)}.")
                continue
            vary = C.varying(sub, exclude={cmp_var})
            parts = [f"mean {y} = {fmt(mean(float(r[y]) for r in sub))} (unrounded {mean(float(r[y]) for r in sub):.6g})"
                     for y in ys]
            tag = c.rows_ev([r["row"] for r in sub], f"{fdesc}, {cmp_var}={C.num(val)}: {len(sub)} rows")
            listing = ". Rows: " + "; ".join(c.line(r, vary + ys) for r in sub) if len(sub) <= 8 else ""
            R.fact(f"{fdesc}, {cmp_var} = {C.num(val)}: n = {len(sub)} configurations; " + "; ".join(parts)
                   + f" [{tag}]{listing}")
        v1, v2 = eq_vals[cmp_var][:2]
        if grp.get(v1) and grp.get(v2):
            for y in ys:
                a, b = (mean(float(r[y]) for r in grp[x]) for x in (v1, v2))
                lab = f"mean {y}" if max(len(grp[v1]), len(grp[v2])) > 1 else y
                R.fact(f"Change in {lab} from {cmp_var} = {C.num(v1)} to {cmp_var} = {C.num(v2)}: "
                       f"{fmt(a)} -> {fmt(b)}, difference {fmt(b - a)}, percentage change relative to {cmp_var} = "
                       f"{C.num(v1)}: {fmt((b - a) / a * 100)}% (unrounded {(b - a) / a * 100:.6g}%).")
            others = [f for f in C.FEATS if f != cmp_var and f not in {v for v, _, _ in filters}]
            sets = {x: {tuple(C.num(r[f]) for f in others) for r in grp[x]} for x in (v1, v2)}
            if sets[v1] == sets[v2]:
                R.fact(f"Matched comparison: both groups contain the same settings of the other features ({', '.join(others)}).")
            else:
                diff = [f for f in others if {C.num(r[f]) for r in grp[v1]} != {C.num(r[f]) for r in grp[v2]}]
                R.fact("Not a matched comparison: " + "; ".join(
                    f"{c.d(f)} takes {sorted({C.num(r[f]) for r in grp[v1]}, key=float)} in the {cmp_var} = {C.num(v1)} "
                    f"group but {sorted({C.num(r[f]) for r in grp[v2]}, key=float)} in the {cmp_var} = {C.num(v2)} group"
                    for f in diff) + ", so the difference in means mixes the change in " + cmp_var
                       + " with a change in " + ", ".join(diff) + ".")
                for f, (x, y) in ((f, xy) for f in diff for xy in ((v1, v2), (v2, v1))):
                        vals = {C.num(r[f]) for r in grp[x]}
                        other = {C.num(r[f]) for r in C.select(c.recs, [(cmp_var, "=", y)])}
                        if not vals & other:
                            c.R.fact(f"In the whole table, {f} = {', '.join(sorted(vals, key=float))} never occurs with "
                                     f"{cmp_var} = {C.num(y)} (that level only has {f} = {', '.join(sorted(other, key=float))}), "
                                     f"so no {cmp_var} = {C.num(x)} row has a partner with the same {f} setting.")
                            break
            _answer_compare(c, filters, cmp_var, v1, v2, grp, ys, others)
        return True
    sub = C.select(c.recs, filters)
    if not sub:
        R.fact(f"No worksheet row satisfies {fdesc}.")
        return True
    vary = C.varying(sub)
    tag = c.rows_ev([r["row"] for r in sub], f"{fdesc}: {len(sub)} rows")
    head = f"Rows with {fdesc}: n = {len(sub)} [{tag}]"
    if len(sub) <= 12:
        head += ". " + "; ".join(c.line(r, vary + ["Y1", "Y2"]) for r in sub)
    R.fact(head)
    w = _score(c.t)
    if w:
        sub = [dict(r) for r in sub]  # copies: never mutate the cached records
        for r in sub:
            r["S"] = w[0] * float(r["Y1"]) + w[1] * float(r["Y2"])
        ys = ["S"]
        if len(sub) <= 12:
            R.fact("Hypothetical score S = " + f"{C.num(w[0])}*Y1 + {C.num(w[1])}*Y2 per row: "
                   + "; ".join(f"row {r['row']} ({', '.join(f'{v}={C.num(r[v])}' for v in vary)}): S = {fmt(r['S'])}"
                               f" (unrounded {r['S']:.6g})" for r in sub))
    for y in ys:
        lo, lrows = C.argext(sub, y, min)
        hi, hrows = C.argext(sub, y, max)
        desc = lambda rs: "; ".join(f"row {r['row']} ({', '.join(f'{v}={C.num(r[v])}' for v in vary)}, "
                                    f"Y1={C.num(r['Y1'])}, Y2={C.num(r['Y2'])})" for r in rs[:10]) \
            + (f" and {len(rs) - 10} more" if len(rs) > 10 else "")
        tie = lambda rs: f"tie between {len(rs)} rows" if len(rs) > 1 else "no tie"
        etag = c.rows_ev([r["row"] for r in lrows + hrows], f"{y} min {C.num(lo)}, max {C.num(hi)} in subset")
        R.fact(f"Smallest {y} = {fmt(lo)} (native {C.num(lo)}), {tie(lrows)}: {desc(lrows)} [{etag}]. "
               f"Largest {y} = {fmt(hi)} (native {C.num(hi)}), {tie(hrows)}: {desc(hrows)}. "
               f"Spread (largest minus smallest) = {fmt(hi - lo)}.")
    _answer_subset(c, filters, sub, vary, ys, w)
    return True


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
    if not has(c.t, r"matched|same .*setting|held constant|like-for-like|confound|fair comparison"):
        return
    yn = C.yesno(c.t)
    s1 = lambda f, g: sorted({C.num(r[f]) for r in g}, key=float)
    diff = [f for f in others if s1(f, g1) != s1(f, g2)]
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
            return "; ".join(f"row {r['row']}{resp(r)}" for r in rs)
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


def row_questions(c):
    m = re.search(r"\brows? (\d+(?:\s*(?:,|and|&)\s*\d+)*)", c.t)
    if not m or not has(c.t, r"worksheet|workbook|sheet|row \d"):
        return False
    nums = [int(x) for x in re.findall(r"\d+", m.group(1))]
    byrow = {r["row"]: r for r in c.recs}
    rows = [byrow[n] for n in nums if n in byrow]
    if not rows:
        return False
    for r in rows:
        tag = c.rows_ev([r["row"]], f"row {r['row']} values", cols=c.full.format(r=r["row"]))
        c.R.fact(f"Worksheet {c.sheet} {c.line(r, C.FEATS + ['Y1', 'Y2'])} [{tag}]")
    r = rows[0]
    m = re.search(r"([xy][1-8]) as a (?:percentage|percent|share) of ([xy][1-8])", c.t)
    if m:
        a, b = m.group(1).upper(), m.group(2).upper()
        p = float(r[a]) / float(r[b]) * 100
        c.R.fact(f"Row {r['row']}: {a} / {b} = {C.num(r[a])} / {C.num(r[b])} = {fmt(p)}% (unrounded {p:.6g}%).")
        c.R.answer(f"In worksheet row {r['row']}, {a} is {fmt(p)}% of {b} ({C.num(r[a])} / {C.num(r[b])}).")
    m = re.search(r"([xy][1-8](?:\s*\+\s*[xy][1-8])+)\s*(?:is\s*)?below\s*([xy][1-8])", c.t)
    if m:
        parts = [p.upper() for p in re.findall(r"[xy][1-8]", m.group(1))]
        tot = sum(float(r[p]) for p in parts)
        gap = float(r[m.group(2).upper()]) - tot
        c.R.fact(f"Row {r['row']}: {' + '.join(parts)} = {' + '.join(C.num(r[p]) for p in parts)} = {C.num(tot)}; "
                 f"{m.group(2).upper()} - ({' + '.join(parts)}) = {C.num(r[m.group(2).upper()])} - {C.num(tot)} = "
                 f"{fmt(gap)} (native {C.num(gap)}), i.e. {'below' if gap > 0 else 'not below'} by that amount.")
        L = m.group(2).upper()
        expr = f"{' + '.join(parts)} = {' + '.join(C.num(r[p]) for p in parts)} = {C.num(tot)}"
        c.R.answer(f"{expr}, which is {fmt(gap)} below {L} = {C.num(r[L])} in the native values." if gap > 0 else
                   f"{expr}, which is not below {L} = {C.num(r[L])}: it exceeds it by {fmt(-gap)}.")
    if len(rows) == 2 and has(c.t, r"α|alpha|tie|weight"):
        a, b = rows
        al = C.tie_alpha(a, b)
        s = lambda r_, x: x * float(r_["Y1"]) + (1 - x) * float(r_["Y2"])
        if al is None:
            c.R.fact("The two score lines are parallel: no tie at any alpha.")
        else:
            c.R.fact(f"Score alpha*Y1 + (1-alpha)*Y2: row {a['row']} = {C.num(a['Y2'])} + alpha*({C.num(a['Y1'])} - "
                     f"{C.num(a['Y2'])}); row {b['row']} = {C.num(b['Y2'])} + alpha*({C.num(b['Y1'])} - {C.num(b['Y2'])}). "
                     f"Tie at alpha = {fmt(al)} (unrounded {al:.6g}), common score {fmt(s(a, al))}"
                     + ("" if 0 <= al <= 1 else " — outside 0..1, so no tie in the allowed range") + ".")
            lo_, hi_ = (0.0, max(0.0, min(1.0, al))), (max(0.0, min(1.0, al)), 1.0)
            for name, (x0, x1) in (("below", lo_), ("above", hi_)):
                if x1 > x0:
                    xm = (x0 + x1) / 2
                    best = min((a, b), key=lambda r_: s(r_, xm))
                    c.R.fact(f"For alpha {name} the tie ({x0:g} {'<=' if name == 'below' else '<'} alpha "
                             f"{'<' if name == 'below' else '<='} {x1:g}; both scores equal at the tie itself): row {best['row']} has the lower score (at alpha=0: row {a['row']} "
                             f"{fmt(s(a, 0))} vs row {b['row']} {fmt(s(b, 0))}; at alpha=1: {fmt(s(a, 1))} vs {fmt(s(b, 1))}).")
            pair = lambda r_: f"row {r_['row']} (Y1 = {C.num(r_['Y1'])}, Y2 = {C.num(r_['Y2'])})"
            if 0 < al < 1:
                lo_best = min((a, b), key=lambda r_: s(r_, al / 2))
                hi_best = min((a, b), key=lambda r_: s(r_, (al + 1) / 2))
                c.R.answer(f"Under the hypothetical score αY1 + (1 − α)Y2, {pair(a)} and {pair(b)} tie at α = {fmt(al)}, "
                           f"where both scores equal {fmt(s(a, al))}.")
                c.R.answer(f"For α below {fmt(al)}, row {lo_best['row']} is preferred (it has the lower Y2), and for α "
                           f"above {fmt(al)}, row {hi_best['row']} is preferred (it has the lower Y1).")
            elif not 0 <= al <= 1:
                best = min((a, b), key=lambda r_: s(r_, 0.5))
                c.R.answer(f"{pair(a)[:1].upper() + pair(a)[1:]} and {pair(b)} do not tie for any α between 0 and 1 (their "
                           f"score lines would cross at α = {fmt(al)}), so row {best['row']} has the lower score throughout.")
    return True


def cell_question(c):
    m = re.search(r"\bcell ([A-Z]{1,2})(\d+)\b", c.q.question)
    if not m:
        return False
    col, rn = m.group(1), int(m.group(2))
    name = next((n for n, L in c.wb["letters"].items() if L == col), None)
    rec = next((r for r in c.recs if r["row"] == rn), None)
    if not name or not rec:
        c.R.fact(f"Cell {col}{rn} is outside the workbook data table.")
        return True
    tag = c.R.ev(c.wsid, f"sheet {c.sheet}, cell {col}{rn}", f"{name} stored value {C.num(rec[name])}", tag=f"{col}{rn}")
    c.R.fact(f"Workbook sheet {c.sheet} cell {col}{rn} is {name} for worksheet row {rn} (features "
             + ", ".join(f"{f}={C.num(rec[f])}" for f in C.FEATS) + f"); stored value {C.num(rec[name])} [{tag}].")
    if c.S.has(CSV):
        cr = next((r for r in C.csv_rows(str(c.S.path(CSV))) if C.key(r) == C.key(rec)), None)
        if cr:
            ctag = c.R.ev(c.S.sid(CSV), f"line {cr['line']} (record matched on X1..X8), column {name}",
                          f"{name} = {C.num(cr[name])}")
            d = float(rec[name]) - cr[name]
            c.R.fact(f"data.csv record with the same eight feature values (file line {cr['line']}, data record "
                     f"{cr['line'] - 1}) has {name} = {fmt(cr[name], 3)} [{ctag}]. Difference workbook minus CSV = "
                     f"{fmt(float(rec[name]), 3)} - {fmt(cr[name], 3)} = {fmt(d, 3)} (absolute {fmt(abs(d), 3)}). "
                     + ("The CSV value equals the workbook value rounded to two decimals." if
                        abs(round(float(rec[name]), 2) - cr[name]) < 1e-9 and abs(d) > 1e-12 else ""))
            rounded = abs(round(float(rec[name]), 2) - cr[name]) < 1e-9 and abs(d) > 1e-12
            c.R.answer(f"Workbook cell {col}{rn} ({name} for worksheet row {rn}) contains {fmt(float(rec[name]), 3)}, while the "
                       f"data.csv record with the same eight feature values contains {name} = {fmt(cr[name], 3)}.")
            if abs(d) > 1e-12:
                c.R.answer(f"They are {fmt(abs(d), 3)} apart (the workbook value is {'lower' if d < 0 else 'higher'})"
                           + (", the CSV value being the workbook value rounded to two decimals" if rounded else "")
                           + "; both should be kept as reported by their own files rather than one silently replacing the other.")
            else:
                c.R.answer("The two values are identical (difference 0.000).")
    c.R.note("SourceGuide: the workbook and CSV are separate native publisher files; match them on the eight-feature "
             f"tuple and do not silently overwrite one file with values from the other [{c.R.ev(c.S.sid(GUIDE), 'paragraph 1', 'match on eight-feature tuple; do not overwrite')}].")
    return True


def concordance(c):
    if not (c.S.has(CSV) and has(c.t, r"csv") and has(c.t, r"join|match|replacement|concord|differ|identical")):
        return False
    m = re.search(r"1e-?(\d+)", c.t.replace(" ", ""))
    tol = 10 ** -int(m.group(1)) if m else 1e-10
    crecs = C.csv_rows(str(c.S.path(CSV)))
    k = C.concordance(c.recs, crecs, tol)
    wt = c.all_ev(f"{len(c.recs)} workbook data rows")
    ct = c.R.ev(c.S.sid(CSV), f"{len(crecs)} records, columns X1..X8, Y1, Y2", f"{len(crecs)} CSV records")
    c.R.fact(f"Join on all eight features X1..X8: workbook has {len(c.recs)} data rows [{wt}], CSV has {len(crecs)} "
             f"records [{ct}]; {k['matched']} feature tuples match one-to-one ({k['w_only']} workbook-only, "
             f"{k['c_only']} CSV-only, duplicate tuples: workbook {k['w_dups']}, CSV {k['c_dups']}).")
    for y in ("Y1", "Y2"):
        dd = k["diffs"][y]
        detail = "; ".join(f"worksheet row {w['row']} (cell {c.wb['letters'][y]}{w['row']}) = {C.num(w[y])} vs CSV line "
                           f"{cr['line']} = {C.num(cr[y])}, difference {abs(float(w[y]) - cr[y]):.3f}" for w, cr in dd[:10])
        if dd:
            c.R.ev(c.wsid, f"sheet {c.sheet}, cell {c.wb['letters'][y]}{dd[0][0]['row']}", f"{y} = {C.num(dd[0][0][y])}")
        c.R.fact(f"{y} cells differing by more than {tol:g}: {len(dd)}" + (f" ({detail})" if dd else "") + ".")
    c.R.fact(f"Total differing response cells: {sum(len(v) for v in k['diffs'].values())}. So the CSV is not an exact "
             "replacement for the workbook." if any(k["diffs"].values()) else "No response cell differs.")
    clean = not (k["w_only"] or k["c_only"] or k["w_dups"] or k["c_dups"])
    c.R.answer(f"Joining the workbook and data.csv on all eight features, {k['matched']} feature tuples match"
               + (" one-to-one, with no unmatched or duplicate tuples." if clean else
                  f" ({k['w_only']} workbook-only, {k['c_only']} CSV-only tuples)."))
    parts = []
    for y in ("Y1", "Y2"):
        dd = k["diffs"][y]
        det = "; ".join(f"worksheet row {w['row']}: {C.num(w[y])} in the workbook vs {C.num(cr[y])} in the CSV" for w, cr in dd[:3])
        parts.append(f"{len(dd)} {y} cell{' differs' if len(dd) == 1 else 's differ'}" + (f" ({det})" if dd and len(dd) <= 3 else ""))
    bad = any(k["diffs"].values())
    c.R.answer(f"{parts[0]} and {parts[1]} by more than {tol:g}, so "
               + ("the CSV is not an exact replacement for the workbook." if bad or not clean else
                  "the response values agree within that tolerance."))
    return True


def units(c):
    if not has(c.t, r"\bunits?\b|kwh|\bkw\b|square met|m2|m²"):
        return False
    vs = c.var
    nulls = [n for n, v in vs.items() if v.get("units") is None]
    tag = c.meta_ev("data.variables[*].units", f"units null for {', '.join(nulls)}")
    c.R.fact(f"Metadata.json variable definitions give units = null for {', '.join(nulls)} [{tag}]; Y1 is described only as "
             f"'{vs.get('Y1', {}).get('description')}' and Y2 as '{vs.get('Y2', {}).get('description')}'. The catalogue "
             "therefore does not establish kWh per square metre per year (or any other unit).")
    c.R.note(f"SourceGuide: use supplied codes and descriptions without adding an unprovided compass legend or physical "
             f"energy/area unit [{c.guide_ev('no compass legend or physical energy/area unit to be added')}].")
    asked = [v for v in vs if re.search(rf"\b{v.lower()}\b", c.t)] or ["Y1", "Y2"]
    if vs and all(v in vs and vs[v].get("units") is None for v in asked):
        every = " and for every other variable" if len(nulls) == len(vs) else ""
        c.R.answer(f"{'No, t' if C.yesno(c.t) else 'T'}he supplied catalogue does not establish that unit: Metadata.json gives "
                   f"units = null for {C.listing([c.d(v) for v in asked])}{every}, and the SourceGuide says not to add an "
                   "unprovided physical energy or area unit, so labels such as annual kWh per square metre are not supported.")
    return True


def aggregate(c):
    if not has(c.t, r"\bsum\b|\btotal\b|add up") or not has(c.t, r"city|annual|consumption|municipal|inventory"):
        return False
    y = _ys(c.t)[0]
    tot = sum(float(r[y]) for r in c.recs)
    n1, n6 = (len(C.distinct(c.recs, v)) for v in ("X1", "X6"))
    n78 = len(C.pairs_present(c.recs, "X7", "X8"))
    tag = c.all_ev(f"{len(c.recs)} {y} values")
    c.R.fact(f"Arithmetic sum of all {len(c.recs)} {y} values = {fmt(tot)} (mean {fmt(tot / len(c.recs))}) [{tag}], but it is "
             f"not a city consumption figure: the {len(c.recs)} rows are {n1} building shapes (X1 values) x {n6} orientations "
             f"x {n78} glazing area/distribution combinations, i.e. alternative simulated variants of the same shapes, "
             "not distinct real buildings; and no unit or annual period is defined, so the sum has no physical meaning.")
    c.R.note(f"Metadata summary: 'We perform energy analysis using 12 different building shapes simulated in Ecotect ... to "
             f"obtain 768 building shapes' [{c.meta_ev('data.additional_info.summary', 'Ecotect simulations of 12 shapes, 768 samples')}]; "
             f"Y1 units = null [{c.meta_ev('data.variables[name=Y1].units', 'Y1 units null')}].")
    c.R.note(f"SourceGuide: 'The data are simulation alternatives, not bills or an addressed municipal inventory' and no "
             f"physical energy/area unit may be added [{c.guide_ev('simulation alternatives, not bills or municipal inventory')}].")
    summ = (c.meta.get("additional_info") or {}).get("summary") or ""
    sim = "Ecotect simulation alternatives" if "ecotect" in summ.lower() else "simulation alternatives"
    c.R.answer(f"{'No. ' if C.yesno(c.t) else ''}The arithmetic sum of all {len(c.recs)} {y} values is {fmt(tot)}, but it "
               f"cannot be labelled as a city's annual consumption: the rows are {sim} of {n1} building shapes (each repeated "
               f"across {n6} orientations and {n78} glazing area/distribution settings), not bills or an addressed municipal "
               "inventory of real buildings.")
    if c.var.get(y, {}).get("units", "x") is None:
        c.R.answer(f"The metadata also gives no unit for {y} and no time period, so the total has no physical meaning as "
                   "annual energy.")
    return True


def y_compare(c):
    m = re.search(r"\b(y[12]) (?:is )?(?:larger|greater|higher|bigger|exceeds?|above)(?: than)? (y[12])", c.t)
    if not m:
        return False
    a, b = m.group(1).upper(), m.group(2).upper()
    gt = [r for r in c.recs if float(r[a]) > float(r[b])]
    eq = [r for r in c.recs if float(r[a]) == float(r[b])]
    n = len(c.recs)
    tag = c.rows_ev([r["row"] for r in gt], f"{a} > {b} in {len(gt)} of {n} rows", cols=f"{c.wb['letters']['Y1']}:{c.wb['letters']['Y2']}")
    c.R.fact(f"{a} > {b} (strictly) in {len(gt)} of the {n} configurations = {fmt(len(gt) / n * 100)}% "
             f"(unrounded {len(gt) / n * 100:.6g}%) [{tag}]; equal in {len(eq)}; {a} < {b} in {n - len(gt) - len(eq)}.")
    c.R.answer(f"The tabulated {a} is larger than {b} in {len(gt)} of the {n} supplied configurations, which is "
               f"{fmt(len(gt) / n * 100)}% of the sample table (in {len(eq)} the two are equal and in "
               f"{n - len(gt) - len(eq)} {a} is smaller).")
    c.R.note("Y1 and Y2 are separate simulated responses (heating load and cooling load) whose units the metadata does not define; "
             "the count compares tabulated numbers only.")
    return True
















def pareto(c):
    if not has(c.t, r"pareto|non-?dominated|dominat"):
        return False
    p = C.pareto(c.recs)
    tag = c.rows_ev([r["row"] for r in p], f"{len(p)} Pareto-optimal rows (Y1, Y2)", cols=f"{c.wb['letters']['Y1']}:{c.wb['letters']['Y2']}")
    c.R.fact(f"Pareto-optimal rows (minimising Y1 and Y2, over all {len(c.recs)} workbook rows): {len(p)} rows [{tag}]: "
             + "; ".join(f"row {r['row']} (Y1={C.num(r['Y1'])}, Y2={C.num(r['Y2'])}; "
                         + ", ".join(f"{f}={C.num(r[f])}" for f in C.FEATS) + ")" for r in p) + ".")
    same = {}
    for r in p:
        same.setdefault((C.num(r["Y1"]), C.num(r["Y2"])), []).append(r["row"])
    dup = [f"rows {', '.join(map(str, v))} share ({k[0]}, {k[1]})" for k, v in same.items() if len(v) > 1]
    if dup:
        c.R.fact("Identical response pairs (neither dominates the other, all kept): " + "; ".join(dup) + ".")
    if len(p) <= 12:
        c.R.answer(f"{C.pl(len(p), 'workbook row')} {'is' if len(p) == 1 else 'are'} Pareto-optimal when minimising both "
                   "Y1 and Y2: " + "; ".join(f"worksheet row {r['row']} (Y1 = {C.num(r['Y1'])}, Y2 = {C.num(r['Y2'])})"
                                            for r in p) + "; every other configuration is dominated.")
    return True


def overview(c):
    tag = c.all_ev(f"{len(c.recs)} data rows")
    c.R.fact(f"Workbook sheet {c.sheet}: {len(c.recs)} configurations in rows 2 to {c.wb['last_row']} [{tag}]. "
             + "; ".join(f"{c.d(v)}: {len(C.distinct(c.recs, v))} values, {C.num(min(float(r[v]) for r in c.recs))} to "
                         f"{C.num(max(float(r[v]) for r in c.recs))}" for v in C.FEATS + ["Y1", "Y2"]))
    for y in ("Y1", "Y2"):
        c.R.fact(f"Mean {y} over all rows = {fmt(mean(float(r[y]) for r in c.recs))}.")


ROUTES = [cell_question, concordance, coverage, units, aggregate, y_compare, except_groups, pairs, identity,
          cross_counts, templates, pareto, row_questions, codes]


def retrieve(q: Question, S: Sources, R: Retrieval) -> None:
    c = Ctx(q, S, R)
    hit, answered = False, 0
    routes = list(ROUTES)
    for fn in routes:
        n0 = len(R.answers)
        hit = fn(c) or hit
        answered += len(R.answers) > n0
    if not hit or (has(c.t, r"[xy][1-8]\s*(=|≤|<=|≥|>=)\s*\d") and not has(c.t, r"\bx[1-8]\s*=\s*x[1-8]")):
        n0 = len(R.answers)
        hit = filtered(c) or hit
        answered += len(R.answers) > n0
    if answered > 1:  # two question types fired: a stitched draft is unsafe, let the model answer
        R.answers.clear()
    if not hit:
        overview(c)
    if S.has(GUIDE):
        R.note(f"SourceGuide: Ecotect simulations of residential forms; X1..X8 and Y1 (Heating Load), Y2 (Cooling Load) are "
               f"used with the supplied codes, no compass legend or physical unit is provided; the data are simulation "
               f"alternatives, not bills or a municipal inventory; scores in questions are hypothetical "
               f"[{c.guide_ev('variable definitions; no compass legend or unit; simulation alternatives')}].")
