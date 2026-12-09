"""Urban Building Energy Stock v3: record-level calculators (hypothetical scenarios, formulas, components)."""
import re

from ..core import fmt, has, norm
from . import _ubem_stock_data as D

ALLOWED = re.compile(r"[\d.\seE+\-*/()]+")


def ev_line(R, X, line, cols, claim):
    return R.ev(X["csv"], f"line {line}, " + (f"column {cols[0]}" if len(cols) == 1 else "columns " + ", ".join(cols)),
                claim)


def ev_dict(R, X, col, claim, cells="A,D"):
    e = D.entry(X["xlsx_path"], col)
    if not e:
        return None
    return R.ev(X["xlsx"], f"sheet {D.SHEET}, cells " + " and ".join(f"{c}{e['row']}" for c in cells.split(",")), claim)


def unit(X, col):
    e = D.entry(X["xlsx_path"], col)
    return e["unit"] if e else "unit not given in the ReadMe"


def num(x) -> str:
    """Question parameter as text: 2670 -> '2,670', 160.5 -> '160.5'."""
    return f"{x:,.0f}" if float(x).is_integer() else D.val(float(x))


def rec(q, ln) -> str:
    return "the first data record (CSV line 2)" if ln == 2 and re.search(r"first (data )?(record|row)", norm(q.question)) \
        else f"CSV line {ln}"


def hypothetical(q, R, X) -> bool:
    """Scenario arithmetic on one record's design input: lighting power/energy, hot water volume/heat, glazing."""
    t, df = norm(q.question), X["df"]
    lines = D.lines_in(q.question) or [2]
    area = D.num_after(q.question, r"m²|m2|square met")
    done = False
    if area and re.search(r"lighting", t) and re.search(r"hours?", t):
        ln = lines[0]
        d = float(D.row(df, ln)["Lighting_Density"])
        hours = D.num_after(q.question, r"hours?|h/y")
        tag = ev_line(R, X, ln, ["Lighting_Density"], f"Lighting_Density = {D.val(d)} {unit(X, 'Lighting_Density')}")
        ut = ev_dict(R, X, "Lighting_Density", f"Lighting_Density unit {unit(X, 'Lighting_Density')}")
        w = d * area
        R.fact(f"CSV line {ln} Lighting_Density = {D.val(d)} W/m² [{tag}; unit {ut}]. Installed lighting power = "
               f"{D.val(d)} W/m² × {D.val(area)} m² = {fmt(w)} W = {fmt(w / 1000)} kW.")
        if hours:
            R.fact(f"Annual lighting energy at full power = {fmt(w)} W × {D.val(hours)} h = {fmt(w * hours)} Wh = "
                   f"{fmt(w * hours / 1000)} kWh/year (unrounded {w * hours / 1000!r} kWh).")
            R.answer(f"Using the Lighting_Density of {D.val(d)} W/m² from {rec(q, ln)}, a hypothetical {num(area)} m² space "
                     f"has an installed lighting power of {fmt(w)} W ({fmt(w / 1000)} kW). Operated for {num(hours)} hours "
                     f"per year at full lighting power, that gives {fmt(w * hours)} Wh, or {fmt(w * hours / 1000)} kWh per year.")
        done = True
    if area and re.search(r"hot[- ]water|domestic_hot_water", t):
        ln = lines[0]
        rate = float(D.row(df, ln)["Domestic_Hot_Water_Usage"])
        days = D.num_after(q.question, r"days?")
        tag = ev_line(R, X, ln, ["Domestic_Hot_Water_Usage"], f"Domestic_Hot_Water_Usage = {D.val(rate)}")
        ut = ev_dict(R, X, "Domestic_Hot_Water_Usage", f"unit {unit(X, 'Domestic_Hot_Water_Usage')}")
        lpd = rate * area
        R.fact(f"CSV line {ln} Domestic_Hot_Water_Usage = {D.val(rate)} {unit(X, 'Domestic_Hot_Water_Usage')} [{tag}; "
               f"unit {ut}]. Daily volume = {D.val(rate)} × {D.val(area)} m² = {fmt(lpd)} litres/day.")
        ans = [f"Applying the Domestic_Hot_Water_Usage of {D.val(rate)} {unit(X, 'Domestic_Hot_Water_Usage')} from "
               f"{rec(q, ln)} to a hypothetical {num(area)} m² building gives {fmt(lpd)} litres per day"]
        if days:
            R.fact(f"Annual volume = {fmt(lpd)} L/day × {D.val(days)} days = {fmt(lpd * days)} litres/year.")
            ans[0] += f" and, over {num(days)} days, {fmt(lpd * days)} litres per year"
            cp = D.num_before(q.question, r"heat capacity|specific heat")
            dt = D.num_after(q.question, r"k (?:temperature )?(?:rise|increase|difference)|k\b")
            if cp and dt:
                rho = D.num_before(q.question, r"density") or 1.0
                eff = D.num_before(q.question, r"efficiency")
                kj = lpd * days * rho * cp * dt
                R.fact(f"Annual useful water-heating energy = {fmt(lpd * days)} L × {D.val(rho)} kg/L × {D.val(cp)} kJ/(kg·K)"
                       f" × {D.val(dt)} K = {fmt(kj)} kJ; ÷ 3,600 kJ/kWh = {fmt(kj / 3600)} kWh/year "
                       f"(unrounded {kj / 3600!r}).")
                ans.append(f"With a water density of {D.val(rho)} kg/L, a heat capacity of {D.val(cp)} kJ/(kg·K) and a "
                           f"{num(dt)} K temperature rise, the annual useful water-heating energy is {fmt(kj / 3600)} kWh")
                if eff:
                    R.fact(f"Annual input (delivered) energy = {fmt(kj / 3600)} kWh ÷ efficiency {D.val(eff)} = "
                           f"{fmt(kj / 3600 / eff)} kWh/year (computed from unrounded useful energy).")
                    ans.append(f"Dividing by the constant boiler efficiency of {D.val(eff)}, the annual input energy is "
                               f"{fmt(kj / 3600 / eff)} kWh")
            elif re.search(r"kwh|energy", t):
                ans = []  # energy asked but constants not parsed: leave the answer to the model
        if not days and re.search(r"kwh|energy|per year|annual", t):
            ans = []  # annual figure asked but no day count parsed
        for a in ans:
            R.answer(a + ".")
        done = True
    if area and re.search(r"window[_ -]to[_ -]wall", t):
        out = []
        for ln in lines:
            w = float(D.row(df, ln)["Window_to_Wall_Ratio"])
            tag = ev_line(R, X, ln, ["Window_to_Wall_Ratio"], f"Window_to_Wall_Ratio = {D.val(w)} (%)")
            out.append((ln, w, area * w / 100))
            R.fact(f"CSV line {ln}: Window_to_Wall_Ratio = {D.val(w)} % [{tag}] → glazed area = {D.val(area)} m² × "
                   f"{D.val(w)}/100 = {fmt(area * w / 100)} m².")
        R.answer(f"For a hypothetical {num(area)} m² wall, " + ", and ".join(
            f"the Window_to_Wall_Ratio of {D.val(w)}% on CSV line {ln} gives a glazed area of {fmt(g)} m²"
            for ln, w, g in out) + ".")
        for (l1, _, g1), (l2, _, g2) in zip(out, out[1:]):
            R.answer(f"The increase from line {l1} to line {l2} is {fmt(g2 - g1)} m².")
            R.fact(f"Increase from line {l1} to line {l2} = {fmt(g2)} − {fmt(g1)} = {fmt(g2 - g1)} m² "
                   f"({fmt((g2 - g1) / g1 * 100) if g1 else 'n/a'}% relative).")
        ut = ev_dict(R, X, "Window_to_Wall_Ratio", f"Window_to_Wall_Ratio unit {unit(X, 'Window_to_Wall_Ratio')}")
        R.note(f"ReadMe gives Window_to_Wall_Ratio in {unit(X, 'Window_to_Wall_Ratio')} (percentage of wall area made "
               f"up of windows) [{ut}], so the CSV value is divided by 100.")
        done = True
    if done:
        R.note("The area, hours, days and physical constants are the question's hypothetical planning inputs; only the "
               "per-area design rate comes from the CSV record. The simulated building's own area is not used.")
    return done


def _expr(q):
    m = re.search(r"(?:calculate|compute|evaluate)\s*:?\s*(.+?)(?:\.\s|\?|\.$|$)", q.question, flags=re.I | re.S)
    return m.group(1).strip() if m else None


def formula(q, R, X) -> bool:
    """Evaluate a formula written in the question with one CSV line's values; compare with the reported column."""
    expr = _expr(q)
    cols = sorted(X["df"].columns, key=len, reverse=True)
    if not expr or not any(c in expr for c in cols):
        return False
    ln = (D.lines_in(q.question) or [2])[0]
    r = D.row(X["df"], ln)
    used = [c for c in X["df"].columns if re.search(r"(?<![\w-])" + re.escape(c) + r"(?![\w-])", expr)]
    py = expr.replace("×", "*").replace("·", "*").replace("÷", "/").replace("−", "-")
    for c in sorted(used, key=len, reverse=True):
        py = re.sub(r"(?<![\w-])" + re.escape(c) + r"(?![\w-])", repr(float(r[c])), py)
    if not ALLOWED.fullmatch(py):
        return False
    value = eval(py, {"__builtins__": {}}, {})  # noqa: S307 - characters validated to digits/operators above
    tag = ev_line(R, X, ln, used, "values " + ", ".join(f"{c}={D.val(r[c])}" for c in used))
    R.fact(f"CSV line {ln} inputs [{tag}]: " + "; ".join(f"{c} = {D.val(r[c])}" for c in used) + ".")
    R.fact(f"{expr} = {value!r} → {fmt(value)} (HALF_UP, 2 decimals).")
    tgt = next((c for c in D.columns_in(q.question.split("reported", 1)[-1], X["df"].columns) if c not in used), D.EUI)
    rep = float(r[tgt])
    t2 = ev_line(R, X, ln, [tgt], f"{tgt} = {D.val(rep)}")
    same = fmt(value) == fmt(rep)
    R.fact(f"Reported {tgt} on line {ln} = {D.val(rep)} → {fmt(rep)} [{t2}]. "
           f"{'Match' if same else 'No match'} to two decimals ({fmt(value)} vs {fmt(rep)}; "
           f"full-precision difference {value - rep:.3g}).")
    shown = expr
    for c in sorted(used, key=len, reverse=True):
        shown = re.sub(r"(?<![\w-])" + re.escape(c) + r"(?![\w-])", D.val(r[c]), shown)
    assume = (f"Assuming the Total_Building_Area value {D.val(r['Total_Building_Area'])} is in square metres, "
              if "Total_Building_Area" in used and re.search(r"square met|m²|m2", norm(q.question)) else "")
    yn = ("Yes. " if same else "No. ") if re.search(r"\b(does|do|is) (it|this|that|the)\b", norm(q.question)) else ""
    body = (f"{assume}the formula on {rec(q, ln)} gives {shown} = {fmt(value)} {unit(X, tgt)}, "
            f"{'which matches' if same else 'which does not match'} the reported {tgt} of {fmt(rep)} "
            f"({D.val(rep)}) to two decimals.")
    R.answer(yn + body[0].upper() + body[1:])
    R.note("The formula and the reading of the area value as m² are the question's explicit scenario assumptions; "
           f"the ReadMe itself labels Total_Building_Area with unit '{unit(X, 'Total_Building_Area')}'.")
    return True


def components(q, R, X) -> bool:
    """Sum named energy components on one CSV line (minus PV when the question says minus); gap to a total."""
    t, df = norm(q.question), X["df"]
    tgt = next((c for c in D.columns_in(q.question, df.columns, loose=False) if c.startswith("Total_")
                and c != "Total_Building_Area"), None)
    if not tgt or not re.search(r"\badd\b|\bplus\b|\bsum\b|reproduce", t):
        return False
    terms = []
    for c in D.columns_in(q.question, df.columns, loose=False):
        if c != tgt and c.endswith(("_Energy", "_Power")):
            terms.append(c)
    for pat, c in D.COMPONENTS:
        m = re.search(pat, t)
        if m and c not in terms and not re.search(re.escape(c.lower()), t):
            terms.append(c)
    if not terms:
        return False
    sign = {c: -1 if re.search(r"(minus|less|subtract\w*)\s+(the\s+)?" + ("photovoltaic|pv" if c == "Photovoltaic_Power"
                                                                      else re.escape(c.lower())), t) else 1
            for c in terms}
    ln = (D.lines_in(q.question) or [2])[0]
    r = D.row(df, ln)
    calc = sum(sign[c] * float(r[c]) for c in terms)
    rep = float(r[tgt])
    tag = ev_line(R, X, ln, terms + [tgt], ", ".join(f"{c}={D.val(r[c])}" for c in terms + [tgt]))
    expr = " ".join(("+ " if sign[c] > 0 else "− ") + f"{c} {D.val(r[c])}" for c in terms).lstrip("+ ")
    R.fact(f"CSV line {ln}: {expr} = {fmt(calc)} (unrounded {calc!r}) [{tag}].")
    R.fact(f"Reported {tgt} = {D.val(rep)}. Calculated minus reported = {fmt(calc - rep)}; reported minus calculated = "
           f"{fmt(rep - calc)} ({'reproduces the total within 0.01' if abs(calc - rep) <= 0.0100001 else 'does not reproduce the total'}).")
    allc = sum(sign[c] * df[c] for c in terms) - df[tgt]
    close = int((allc.abs() <= 0.0100001).sum())
    R.fact(f"Same check on all {len(df):,} data rows: |calculated − reported| ≤ 0.01 in {close:,} rows; "
           f"largest absolute gap {fmt(allc.abs().max())}.")
    off = allc[allc.abs() > 0.0100001]
    for c in terms:
        ratio = off / df.loc[off.index, c].where(df.loc[off.index, c] != 0)
        if len(off) and ratio.notna().all() and ratio.std() < 1e-3:
            R.fact(f"In all {len(off):,} rows where the check fails, the gap equals {fmt(abs(ratio.mean()) * 100)}% of {c} "
                   f"(ratio {ratio.min():.4f} to {ratio.max():.4f})"
                   + (f"; all rows with {c} = 0 match" if (allc[df[c] == 0].abs() <= 0.0100001).all() else "")
                   + f". This is an observed proportional "
                   f"pattern only: neither the ReadMe nor the SourceNote documents such a factor.")
    for c in terms + [tgt]:
        e = D.entry(X["xlsx_path"], c)
        if e:
            R.note(f"ReadMe {c} ({e['unit']}): {e['desc'].split(': ', 1)[-1]} "
                   f"[{ev_dict(R, X, c, e['desc'][:80], cells='A,E')}]")
    if re.search(r"(add|sum)\W+(?:\w+\W+){0,2}" + re.escape(tgt.lower()), t):  # the total itself is in the sum
        tot = rep + calc
        R.fact(f"Adding {tgt} as well on line {ln}: {D.val(rep)} + {fmt(calc)} = {fmt(tot)}, about {fmt(tot / rep)} × the "
               f"reported {tgt}; the components would be counted twice.")
        desc = (D.entry(X["xlsx_path"], tgt) or {}).get("desc", "").split(": ", 1)[-1]
        R.note(f"Do not add them: {tgt} already includes the components (ReadMe: '{desc}'), "
               f"and the data confirm it ({close:,} of {len(df):,} rows match within 0.01). Use {tgt} alone "
               f"({unit(X, tgt)}) or the components alone, never both.")
    if tgt == "Total_Electricity_Energy":
        R.note("The ReadMe lists only lighting, equipment and photovoltaic generation as electricity-related outputs; it "
               "defines no further electrical end use (fans, pumps, heat-pump or auxiliary electricity), so the gap cannot "
               "be assigned to a specific missing component from the supplied sources.")
    if "Heating_Energy" in terms and not D.entry(X["xlsx_path"], "Heating_Energy"):
        R.note("Heating_Energy has no ReadMe row; the workbook row with the matching role is named Heating_Usage "
               f"('{(D.entry(X['xlsx_path'], 'Heating_Usage') or {}).get('desc', '')}').")
    _components_answer(q, R, X, dict(terms=terms, sign=sign, ln=ln, r=r, calc=calc, rep=rep, tgt=tgt, close=close,
                                     double=bool(re.search(r"(add|sum)\W+(?:\w+\W+){0,2}" + re.escape(tgt.lower()), t))))
    return True


def _two(x) -> str:
    """Raw value in brackets when it carries more than two decimals."""
    v = D.val(float(x))
    return f" ({v})" if "." in v and len(v.split(".")[1]) > 2 else ""


def _components_answer(q, R, X, k):
    t, df, tgt, u = norm(q.question), X["df"], k["tgt"], unit(X, k["tgt"])
    calc, rep, r = k["calc"], k["rep"], k["r"]
    parts = " ".join(("+ " if k["sign"][c] > 0 else "− ") + f"{c} {fmt(r[c])}" for c in k["terms"])
    parts = parts[2:] if parts.startswith("+ ") else parts
    if k["double"]:
        if k["close"] < 0.99 * len(df):
            return
        desc = (D.entry(X["xlsx_path"], tgt) or {}).get("desc", "").split(": ", 1)[-1].rstrip(". ")
        tot = rep + calc
        rows = f"all {len(df):,}" if k["close"] == len(df) else f"{k['close']:,} of {len(df):,}"
        R.answer(f"No. {tgt} already includes {' and '.join(k['terms'])}: the ReadMe defines it as '{desc}', and "
                 f"{' plus '.join(k['terms'])} reproduces it within 0.01 in {rows} data rows.")
        R.answer(f"Adding {tgt} to them as well would count those components twice (on {rec(q, k['ln'])}, {fmt(rep)} + {fmt(calc)} = "
                 f"{fmt(tot)} {u}, about {fmt(tot / rep)} times the reported total), so use {tgt} alone ({u}) or the "
                 "components alone, never both.")
        return
    asks_assign = re.search(r"assign|attribut|missing component|explain the gap", t)
    if asks_assign and tgt != "Total_Electricity_Energy":
        return  # no documented basis to compose the attribution part
    within = abs(calc - rep) <= 0.0100001
    yn = ("Yes. " if within else "No. ") if re.search(r"\b(does|do|is)\b", t) and re.search(r"reproduce|match|equal", t) else ""
    gap = rep - calc
    rel = "equal to" if fmt(gap) == "0.00" else f"{fmt(abs(gap))} {u} {'below' if gap > 0 else 'above'}"
    R.answer(f"{yn}For {rec(q, k['ln'])}, {parts} = {fmt(calc)} {u}, which is {rel} the reported {tgt} of "
             f"{fmt(rep)}{_two(rep)}.")
    if asks_assign and not within:
        R.answer("The gap cannot be assigned to a particular missing component: the ReadMe documents only lighting, "
                 "equipment and photovoltaic generation as electricity-related outputs and defines no other electrical "
                 "end use, so the supplied sources do not say what the difference is.")


def line_change(q, R, X) -> bool:
    """Percentage change of a column between two CSV lines, with every other input that differs."""
    t, df = norm(q.question), X["df"]
    m = re.search(r"from (?:csv )?line (\d+) to (?:csv )?line (\d+)", t)
    if not (m and re.search(r"percent|%|change", t)):
        return False
    a, b = int(m.group(1)), int(m.group(2))
    col = next((c for c in D.columns_in(q.question, df.columns) if c == D.EUI), D.EUI)
    ra, rb = D.row(df, a), D.row(df, b)
    va, vb = float(ra[col]), float(rb[col])
    tag = R.ev(X["csv"], f"lines {a} and {b}, column {col}", f"{col}: line {a} = {D.val(va)}, line {b} = {D.val(vb)}")
    pct = (vb - va) / va * 100
    R.fact(f"{col}: line {a} = {D.val(va)} ({fmt(va)}), line {b} = {D.val(vb)} ({fmt(vb)}) [{tag}]. Change from line {a} "
           f"to line {b} = ({fmt(vb)} − {fmt(va)}) / {fmt(va)}: {fmt(pct)}% (from full precision; absolute change "
           f"{fmt(vb - va)} {unit(X, col)}).")
    inputs = [d["name"] for d in D.dictionary(X["xlsx_path"]) if d["type"] == "Input" and d["name"] in df.columns]
    diff = [c for c in inputs if ra[c] != rb[c]]
    same = [c for c in inputs if ra[c] == rb[c]]
    t2 = R.ev(X["csv"], f"lines {a} and {b}, input columns", f"{len(diff)} of {len(inputs)} ReadMe inputs differ")
    R.fact(f"Inputs that differ between line {a} and line {b} ({len(diff)} of {len(inputs)} ReadMe 'Input' columns) [{t2}]: "
           + "; ".join(f"{c} {D.val(ra[c])} vs {D.val(rb[c])}" for c in diff) + ".")
    R.fact("Inputs that are the same: " + ", ".join(f"{c}={D.val(ra[c])}" for c in same) + ".")
    if has(q.question, r"attribut|caus|because|due to|just|entire"):
        R.note(f"Because {len(diff)} inputs change at once between the two simulation rows, the difference cannot be "
               "attributed to any single parameter (such as HVAC_Efficiency); isolating one parameter needs rows that "
               "differ only in that parameter.")
    attrib = has(q.question, r"attribut|caus|because|due to|just|entire")
    if attrib and len(diff) <= 1:
        return True  # a single differing input would need a different verdict: leave it to the model
    R.answer(f"{col} is {fmt(va)} {unit(X, col)} on CSV line {a} and {fmt(vb)} on CSV line {b}, so the change from line {a} "
             f"to line {b} is {fmt(pct)}% (a {fmt(abs(pct))}% {'decrease' if pct < 0 else 'increase'}).")
    if attrib:
        named = [c for c in D.columns_in(q.question, df.columns) if c in diff]
        focus = named[0] if named else None
        others = [c for c in diff if c != focus][:5]
        for c in ([focus] if focus else []) + others:
            R.ev(X["csv"], f"lines {a} and {b}, column {c}", f"{c}: line {a} = {D.val(ra[c])}, line {b} = {D.val(rb[c])}")
        lead = (f"No, the entire change cannot be attributed to the different {focus} ({D.val(ra[focus])} on line {a} "
                f"vs {D.val(rb[focus])} on line {b})" if focus else "No, the change cannot be attributed to one parameter")
        R.answer(f"{lead}: {len(diff)} of the {len(inputs)} ReadMe input parameters differ between the two simulation rows, "
                 "including " + ", ".join(f"{c} ({D.val(ra[c])} vs {D.val(rb[c])})" for c in others)
                 + ", so the effect of any single parameter is not isolated.")
    return True
