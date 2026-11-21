"""Urban Building Energy Stock v3: composed final answers for the unit and group-mean branches."""
import re

from ..core import fmt, norm
from . import _ubem_stock_calc as C
from . import _ubem_stock_data as D


def units_answer(q, R, X, c, e, obs):
    t, u = norm(q.question), e["unit"].lower()
    desc = e["desc"].split(": ", 1)[-1].rstrip(". ")
    where = f"ReadMe row {e['row']}"
    if "area" in c.lower() and not re.search(r"m²|m2|ft", u):
        eui = D.entry(X["xlsx_path"], D.EUI)
        R.answer(f"The workbook gives {c} the unit '{e['unit']}' ({where}).")
        R.answer(f"No, that unit cannot be used as a floor-area measure without further questions: '{e['unit']}' is an "
                 f"energy-per-year unit, which contradicts the field's own description ('{desc}')"
                 + (f" and the '{eui['unit']}' unit of {D.EUI}" if eui else "")
                 + f", so treating the values ({obs}) as m² is an assumption that must be confirmed or stated explicitly.")
    elif re.search(r"\bkw\b", t) and "kwh" in u:
        R.answer(f"No. The supplied dictionary gives {c} the unit '{e['unit']}' and describes it as '{desc}' ({where}), "
                 "which is an annual energy quantity, whereas kW is a unit of power, so the column name alone does not "
                 f"justify a kW label; the dictionary supports {e['unit']}.")
    elif re.search(r"person|people", u + " " + desc.lower()) and re.search(r"per square|area|m²|m2", t):
        R.answer(f"According to the workbook, {c} is a number of people, not people per square metre: its unit is "
                 f"'{e['unit']}' and it is described as '{desc}' ({where}).")
        R.answer(f"It is a headcount (CSV values {obs}), so it should not be multiplied by floor area.")
    elif re.search(r"what unit|which unit", t) and not re.search(r"\?.*\?", q.question):
        R.answer(f"The workbook gives {c} the unit '{e['unit']}' and describes it as '{desc}' ({where}).")


def means_answer(q, R, X, k):
    t, col, sub, g, gcol = k["t"], k["col"], k["sub"], k["g"], k["gcol"]
    u = C.unit(X, col)
    where = f"Within {k['scope'].split(' = ')[1]} weather" if k["w"] else "Across all rows"
    groups = ", and ".join(f"{fmt(r['mean'])} {u} for {gcol}={i} ({int(r['count']):,} rows)" for i, r in g.iterrows())
    if re.search(r"all[- ]row|whole|equal|weight|overall", t):
        allm, eq = sub[col].mean(), g["mean"].mean()
        d = allm - eq
        cmp = ("the same to two decimals" if fmt(d) == "0.00" else
               f"{fmt(abs(d))} {'lower' if d > 0 else 'higher'} than the all-row mean")
        R.answer(f"The actual all-row mean {col} over all {len(sub):,} simulation rows is {fmt(allm)} {u}.")
        R.answer(f"Equal weighting of the {len(g)} {gcol} group means (" + "; ".join(
            f"{i}: {fmt(r['mean'])} over {int(r['count']):,} rows" for i, r in g.iterrows())
                 + f") gives {fmt(eq)}, which is {cmp}, because the groups have unequal row counts.")
        if re.search(r"simulation", t):
            R.answer("Both figures are averages over simulation rows (parameter configurations), not over real buildings.")
        return
    R.answer(f"{where} ({len(sub):,} rows), the mean {col} is {groups}.")
    m = k["m"]
    if m and m.group(1) in g.index and m.group(2) in g.index:
        a, b = m.group(1), m.group(2)
        dv = g.loc[a, "mean"] - g.loc[b, "mean"]
        R.answer(f"{a} minus {b} is {fmt(dv)} {u}, an absolute difference of {fmt(abs(dv))} with {a} "
                 f"{'lower' if dv < 0 else 'higher'}.")
    elif m:
        R.answers.clear()  # a difference was asked but its groups were not parsed
        return
    if k["diffs"]:
        R.answer(f"No, this comparison does not isolate a causal effect: the {gcol} groups are unmatched simulation rows "
                 f"that also differ in other inputs ({k['diffs']}), so the gap mixes the {gcol} flag with those "
                 "differences; isolating it would need otherwise-identical configurations.")


def ordinal(k: int) -> str:
    return f"{k}{'th' if 10 <= k % 100 <= 20 else {1: 'st', 2: 'nd', 3: 'rd'}.get(k % 10, 'th')}"
