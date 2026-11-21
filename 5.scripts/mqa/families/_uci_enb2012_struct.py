"""Structural checks on the ENB2012 workbook table: codes, groups, pairs, identities, coverage, templates.

Route functions take the Ctx of uci_enb2012 and return True when the question wording triggers them.
"""
import re

from ..core import has
from . import _uci_enb2012_calc as C

NUM = r"-?\d+(?:\.\d+)?"


def codes(c):
    m = re.search(r"\b(x[1-8])\b", c.t)
    if not (m and has(c.t, r"\bcodes?\b") and has(c.t, r"\boccur|\bappear|\bpresent\b|\bdistinct\b")) or \
            has(c.t, r"pairs?|except|=\s*\d"):
        return False
    v = m.group(1).upper()
    d = C.distinct(c.recs, v)
    tag = c.all_ev(f"{v} codes {', '.join(d)}", cols=c.wb["letters"][v])
    c.R.fact(f"{c.d(v)} codes occurring in the {len(c.recs)} workbook rows: " + ", ".join(f"{k} ({n} rows)" for k, n in d.items())
             + f" [{tag}].")
    meta = c.var.get(v, {})
    mt = c.meta_ev(f"data.variables[name={v}]", f"{v}: {meta.get('description')}, {meta.get('type')}, units null")
    c.R.fact(f"Metadata.json defines {v} only as '{meta.get('description')}', type {meta.get('type')}, units null [{mt}]; "
             "it gives no legend mapping the codes to compass directions, so the catalogue does not say which code means north.")
    c.R.note(f"SourceGuide: use supplied codes without adding an unprovided compass legend [{c.guide_ev('no compass legend to be added')}].")
    return True


def except_groups(c):
    m = re.search(r"except (x[1-8])", c.t)
    if not m:
        return False
    v = m.group(1).upper()
    by = [f for f in C.FEATS if f != v]
    g = C.groups(c.recs, by)
    allv = set(C.distinct(c.recs, v))
    sizes = {}
    for rs in g.values():
        sizes[len(rs)] = sizes.get(len(rs), 0) + 1
    full = sum(1 for rs in g.values() if {C.num(r[v]) for r in rs} == allv)
    tag = c.all_ev(f"{len(g)} groups over {', '.join(by)}")
    c.R.fact(f"Holding {', '.join(by)} fixed gives {len(g)} matched groups [{tag}]; group sizes: "
             + ", ".join(f"{n} groups of {s} rows" for s, n in sorted(sizes.items()))
             + f". {full} of {len(g)} groups contain all {len(allv)} recorded {v} codes ({', '.join(sorted(allv, key=float))})"
             + (", so every group includes every orientation code." if full == len(g) else "."))
    return True


def pairs(c):
    vs = list(dict.fromkeys(x.upper() for x in re.findall(r"\b(x[1-8])\b", c.t)))
    if not (has(c.t, r"pairs?|combinations?") and len(vs) >= 2):
        return False
    a, b = vs[:2]
    p = C.pairs_present(c.recs, a, b)
    na, nb = len(C.distinct(c.recs, a)), len(C.distinct(c.recs, b))
    co = C.cooccur(c.recs, a, b)
    tag = c.all_ev(f"{len(p)} distinct ({a},{b}) pairs",
                    cols=f"{c.wb['letters'][a]}:{c.wb['letters'][b]}")
    c.R.fact(f"{na} distinct {a} values x {nb} distinct {b} values = {na * nb} possible pairs, but only {len(p)} distinct "
             f"({a}, {b}) pairs occur [{tag}]. Not all pairs are present.")
    c.R.fact("Co-occurrence: " + "; ".join(f"{a}={k}: {b} in {{{', '.join(f'{x} ({n} rows)' for x, n in sorted(d.items(), key=lambda kv: float(kv[0])))}}}"
                                            for k, d in sorted(co.items(), key=lambda kv: float(kv[0]))))
    for code in re.findall(r"code (\d+)", c.t):
        for var, other in ((b, a), (a, b)):
            rows = [r for r in c.recs if C.num(r[var]) == code]
            if rows:
                ov = sorted({C.num(r[other]) for r in rows}, key=float)
                c.R.fact(f"{c.d(var)} code {code} occurs in {len(rows)} rows, always with {other} = {', '.join(ov)}; "
                         f"conversely {other} = {ov[0]} occurs only with {var} = "
                         f"{', '.join(sorted({C.num(r[var]) for r in c.recs if C.num(r[other]) == ov[0]}, key=float))}.")
                break
    return True


def identity(c):
    m = re.search(r"\b(x[1-8])\s*=\s*(x[1-8])\s*\+\s*(" + NUM + r")\s*[x×*·]\s*(x[1-8])", c.t)
    if not m:
        return False
    L, A, k, B = m.group(1).upper(), m.group(2).upper(), float(m.group(3)), m.group(4).upper()
    dev = [(r, float(r[L]) - (float(r[A]) + k * float(r[B]))) for r in c.recs]
    bad = [(r, d) for r, d in dev if abs(d) > 1e-9]
    tag = c.all_ev(f"{L} vs {A} + {C.num(k)}*{B} for all rows",
                    cols=f"{c.wb['letters'][L]}:{c.wb['letters'][B]}")
    c.R.fact(f"Identity {L} = {A} + {C.num(k)} x {B} checked on all {len(c.recs)} rows: {len(bad)} violations "
             f"(largest absolute deviation {max(abs(d) for _, d in dev):.3g}) [{tag}]"
             + ("; " + "; ".join(f"row {r['row']} deviation {C.num(d)}" for r, d in bad[:10]) if bad else
                "; the identity holds exactly in every configuration.")
             + f" Example row {c.recs[0]['row']}: {C.num(c.recs[0][A])} + {C.num(k)} x {C.num(c.recs[0][B])} = "
               f"{C.num(float(c.recs[0][A]) + k * float(c.recs[0][B]))} = {L} {C.num(c.recs[0][L])}.")
    c.R.note("A numerical identity in the table is not a documented definition: the metadata gives no formula linking the "
             "area fields and no units.")
    return True


def cross_counts(c):
    m = re.search(r"for each .*?\b(x[1-8])\b.*?how many (?:different|distinct) (x[1-8])", c.t)
    if not m:
        return False
    a, b = m.group(1).upper(), m.group(2).upper()
    ab, ba = C.cooccur(c.recs, a, b), C.cooccur(c.recs, b, a)
    tag = c.all_ev(f"{a} and {b} for all rows",
                    cols=f"{c.wb['letters'][a]}:{c.wb['letters'][b]}")
    c.R.fact(f"Distinct {b} values per {a} value [{tag}]: " + "; ".join(
        f"{a}={k}: {len(d)} ({b}={', '.join(d)}; {sum(d.values())} rows)" for k, d in sorted(ab.items(), key=lambda kv: float(kv[0]))))
    one = all(len(d) == 1 for d in ab.values()) and all(len(d) == 1 for d in ba.values())
    c.R.fact(f"Each {b} value occurs with {max(len(d) for d in ba.values())} {a} value(s) at most. "
             + (f"{a} and {b} are in one-to-one correspondence, so the table never varies {a} while holding {b} fixed: "
                f"a {a}-only effect cannot be isolated from {b} (they are perfectly confounded)." if one else
                f"Some {b} values occur with several {a} values."))
    return True


def coverage(c):
    if not has(c.t, r"missing|which (work)?sheet|worksheet actually|sheet extent|nonempty|non-empty|blank rows"):
        return False
    wb = c.wb
    lr = wb["last_row"]
    rng = f"{wb['first_col']}2:{wb['last_col']}{lr}"
    sv = "; ".join(f"{s['name']}: used range {s['dims']}, {s['nonempty']} nonempty cells" for s in wb["sheets"])
    t1 = c.R.ev(c.wsid, f"sheet {c.sheet}, header {wb['first_col']}1:{wb['last_col']}1 and data {rng}",
                f"{len(c.recs)} samples x {len(wb['names'])} columns")
    c.R.fact(f"Workbook sheets: {sv}. The data are on sheet {c.sheet}: header row 1 ({', '.join(wb['names'])}) and "
             f"{len(c.recs)} nonempty sample rows (rows 2 to {lr}) x {len(wb['names'])} data columns "
             f"({len(wb['names']) - 2} features + 2 responses), range {rng} [{t1}].")
    c.R.fact(f"The formatted/used sheet extent is {wb['dims']} ({wb['max_row']} rows, through column "
             f"{wb['extra_cols'][-1] if wb['extra_cols'] else wb['last_col']}), but rows {lr + 1} to {wb['max_row']} "
             f"({wb['blank_below']} rows) are entirely blank and columns {', '.join(wb['extra_cols']) or 'none'} hold "
             f"{wb['extra_nonempty']} values: formatting extent, not observations, so the sample count is {len(c.recs)}, "
             f"not {wb['max_row'] - 1}.")
    c.R.fact(f"Missing cells inside {rng}: {len(wb['missing'])}" + (f" ({', '.join(wb['missing'][:10])})" if wb["missing"] else
             f" (all {len(c.recs) * len(wb['names'])} cells hold numbers)") + ". The blank rows below and the empty extra "
             "columns are outside the table and should not be counted as missing observations.")
    if c.meta:
        mt = c.meta_ev("data.has_missing_values; data.num_instances", f"has_missing_values = {c.meta.get('has_missing_values')}, "
                       f"num_instances = {c.meta.get('num_instances')}")
        c.R.fact(f"Metadata.json: has_missing_values = '{c.meta.get('has_missing_values')}', num_instances = "
                 f"{c.meta.get('num_instances')}, num_features = {c.meta.get('num_features')} [{mt}], consistent with the table.")
    return True


def templates(c):
    m = re.search(r"\b(x[1-8]) (?:to|through|-|\.\.) ?(x[1-8])\b", c.t)
    if not (m and has(c.t, r"group|template|distinct")):
        return False
    i, j = int(m.group(1)[1]), int(m.group(2)[1])
    by = [f"X{k}" for k in range(i, j + 1)]
    g = C.groups(c.recs, by)
    sizes = {}
    for rs in g.values():
        sizes[len(rs)] = sizes.get(len(rs), 0) + 1
    tag = c.all_ev(f"{len(g)} distinct {by[0]}..{by[-1]} templates",
                    cols=f"{c.wb['letters'][by[0]]}:{c.wb['letters'][by[-1]]}")
    c.R.fact(f"Grouping by {', '.join(by)} gives {len(g)} distinct templates [{tag}]; "
             + ", ".join(f"{n} templates with {s} configurations each" for s, n in sorted(sizes.items())) + ".")
    c.R.fact("Templates: " + "; ".join(f"({', '.join(k)}): {len(rs)} rows" for k, rs in sorted(g.items(), key=lambda kv: [float(x) for x in kv[0]])))
    rest = [f for f in C.FEATS if f not in by]
    c.R.fact(f"Within each template the configurations differ only by {', '.join(rest)} ("
             + ", ".join(f"{v}: {len(C.distinct(c.recs, v))} values" for v in rest)
             + f"; {len(C.pairs_present(c.recs, 'X7', 'X8'))} (X7, X8) pairs).")
    return True
