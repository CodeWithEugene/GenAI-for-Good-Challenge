"""Urban Building Energy Stock v3 (UCD): ~0.8 M EnergyPlus simulation rows + ReadMe data dictionary + SourceNote.

CSV line numbers count the header as line 1, so data row i (0-based) is line i + 2. The ReadMe sheet lists one
row per parameter (A name, B Input/Output, C label, D unit, E description); some names, units and ranges do not
match the CSV, and the SourceNote says to preserve such discrepancies rather than repair them.
"""
import re

import pandas as pd

from ..core import Question, Retrieval, Sources, col_letter, fmt, has, norm, rnd
from . import _ubem_stock_answer as A
from . import _ubem_stock_calc as C
from . import _ubem_stock_data as D


def match(q: Question) -> bool:
    return Sources(q.source_ids).has(D.CSV)


def _note_sentence(X, pat):
    """(sentence, tag) of the SourceNote sentence matching pat."""
    if not X.get("note_text"):
        return None, None
    for s in re.split(r"(?<=\.)\s+(?=[A-Z])", X["note_text"]):
        if re.search(pat, s, flags=re.I):
            return s.strip(), X["R"].ev(X["note"], f"sentence '{s.strip()[:60]}...'", s.strip()[:85])
    return None, None


def provenance(X):
    s, tag = _note_sentence(X, r"simulation")
    if s:
        X["R"].note(f"SourceNote: \"{s}\" [{tag}] Each CSV row is one simulated parameter configuration "
                    "(design inputs plus simulated outputs); the CSV has no building identifier, address, survey or "
                    "metered field.")


def distinct(q, R, X) -> bool:
    df = X["df"]
    cols = [c for c in D.columns_in(q.question, df.columns, loose=False)]
    if not (cols and has(q.question, r"different values|distinct|unique|\bkey\b|identifier|\bid\b")):
        return False
    for c in cols:
        vc = df[c].value_counts()
        tag = R.ev(X["csv"], f"column {c} (column {col_letter(df.columns.get_loc(c))}), lines 2-{len(df) + 1:,}",
                   f"{vc.size} distinct values across {len(df):,} rows")
        dup = int((vc > 1).sum())
        R.fact(f"{c} has {vc.size:,} distinct values across {len(df):,} data rows [{tag}]; {dup:,} of those values repeat."
               + (" Rows per value: " + "; ".join(f"{D.val(k)}: {v:,}" for k, v in vc.items()) + "." if vc.size <= 12 else ""))
        R.fact(f"Verdict: {c} is {'NOT ' if vc.size < len(df) else ''}a unique key "
               f"({'values repeat, so a join on it would match many rows to each value' if vc.size < len(df) else 'every value occurs once'}).")
        for other in ("Building_Type", "Weather_File"):
            if other != c and df.groupby(c)[other].nunique().max() == 1 and vc.size <= 12:
                pairs = df.groupby(c)[other].first()
                R.fact(f"Each {c} value occurs with exactly one {other}: " + "; ".join(f"{D.val(k)} = {v}" for k, v in pairs.items())
                       + f", so it behaves like a {other} attribute, not a building identifier.")
                X.setdefault("pairs", {})[c] = (other, pairs)
        if len(cols) == 1:
            vals = (" (" + ", ".join(D.val(k) for k in sorted(vc.index)) + ")") if vc.size <= 12 else ""
            R.answer(f"{c} has {vc.size:,} different values across the {len(df):,} data rows of the CSV{vals}.")
            if vc.size < len(df):
                po = X.get("pairs", {}).get(c)
                link = (f", and each value occurs with exactly one {po[0]} (" + ", ".join(
                    f"{D.val(k)} = {v}" for k, v in po[1].items()) + ")") if po else ""
                R.answer(f"No, it is not a suitable unique key: every value repeats (between {vc.min():,} and {vc.max():,} "
                         f"rows per value){link}, so a join on it would match each value to many simulation rows.")
                s0, _ = _note_sentence(X, r"simulation")
                R.answer("The CSV has no building identifier at all" + (
                    "; the SourceNote describes physics-based simulations, not a municipal address census." if s0 else "."))
            else:
                R.answer("Every value occurs once, so it is unique in this file.")
        e = D.entry(X["xlsx_path"], c)
        if e:
            R.note(f"ReadMe {c}: {e['type']}, unit '{e['unit']}': {e['desc'].split(': ', 1)[-1]} "
                   f"[{C.ev_dict(R, X, c, e['desc'][:80], cells='A,E')}]")
    provenance(X)
    return True


def headers(q, R, X) -> bool:
    if not has(q.question, r"header|mismatch|lookup"):
        return False
    df, dic = X["df"], D.dictionary(X["xlsx_path"])
    names, csv_cols = [d["name"] for d in dic], list(df.columns)
    only_wb = [d for d in dic if d["name"] not in csv_cols]
    only_csv = [c for c in csv_cols if c not in names]
    t1 = R.ev(X["csv"], "header line 1", f"{len(csv_cols)} columns; " + ", ".join(only_csv) + " present")
    t2 = R.ev(X["xlsx"], f"sheet {D.SHEET}, column A (A2:A{dic[-1]['row']})",
              f"{len(names)} names; " + ", ".join(f"{d['name']} (A{d['row']})" for d in only_wb))
    R.fact(f"Workbook ReadMe lists {len(names)} names; CSV header has {len(csv_cols)} columns. "
           f"In the workbook but not the CSV: {', '.join(f'{d['name']} (row {d['row']})' for d in only_wb) or 'none'} [{t2}]. "
           f"In the CSV but not the workbook: "
           f"{', '.join(f'{c} (column {col_letter(csv_cols.index(c))})' for c in only_csv) or 'none'} [{t1}].")
    for d in only_wb:
        R.fact(f"Workbook {d['name']} is described as '{d['desc'].split(': ', 1)[-1]}' ({d['unit']}); the CSV column "
               f"in its role is {', '.join(only_csv) or 'absent'}, so a lookup on '{d['name']}' fails.")
    moved = [(i, a, b) for i, (a, b) in enumerate(zip(names, csv_cols)) if a != b]
    if moved:
        R.fact("Order also differs: " + "; ".join(f"position {i + 1}: workbook {a}, CSV {b}" for i, a, b in moved)
               + ". Match columns by name, not by position.")
    labels = pd.Series([d["label"] for d in dic])
    for lab in labels[labels.duplicated()].unique():
        rows = [d for d in dic if d["label"] == lab]
        R.note(f"ReadMe column C repeats the label '{lab}' for " + " and ".join(f"{d['name']} (C{d['row']})" for d in rows)
               + "; preserve as published.")
    s, tag = _note_sentence(X, r"discrepanc")
    if s:
        R.note(f"SourceNote: \"{s}\" [{tag}]")
    if not only_wb and not only_csv:
        R.answer(f"There are no name mismatches: all {len(names)} workbook names appear in the CSV header.")
    elif only_wb and only_csv and len(only_wb) <= 3 and len(only_csv) <= 3:
        R.answer("The mismatching headers are " + ", ".join(f"the workbook's {d['name']} (ReadMe row {d['row']})"
                                                             for d in only_wb)
                 + (", which " + ("does" if len(only_wb) == 1 else "do") + " not exist in the CSV" if only_wb else "")
                 + ("; the CSV instead has " + ", ".join(f"{c} (column {col_letter(csv_cols.index(c))})" for c in only_csv)
                    + (", which has" if len(only_csv) == 1 else ", which have") + " no ReadMe row" if only_csv else "") + ".")
        if moved:
            R.answer("The column order also differs (" + "; ".join(f"position {i + 1} is {a} in the workbook but {b} in the CSV"
                                                                    for i, a, b in moved[:3])
                     + "), so columns should be matched by name, not by position.")
    return True


def rows(q, R, X) -> bool:
    t = norm(q.question)
    if not re.search(r"how many (data |simulation )?(rows|records)|row count|number of (data )?rows", t) or \
            re.search(r"shortlist|weather|historical|2030|disagree|below|above", t):
        return False
    df = X["df"]
    n_lines = D.file_lines(X["csv_path"])
    tag = R.ev(X["csv"], f"header line 1 to last line {n_lines:,}", f"{n_lines:,} lines = header + {n_lines - 1:,} data rows")
    R.fact(f"The supplied v3 CSV has {n_lines:,} lines: line 1 is the header and lines 2-{n_lines:,} are "
           f"{n_lines - 1:,} data rows (pandas reads {len(df):,} records) [{tag}].")
    if "million" in t:
        R.fact(f"{len(df):,} is {'fewer' if len(df) < 1_000_000 else 'more'} than one million; the shortfall from "
               f"1,000,000 is {1_000_000 - len(df):,} rows. A 'more than a million records' description does not fit this file.")
    provenance(X)
    R.note("So the rows should be described as simulation records/configurations, not as real homes surveyed.")
    R.answer(f"The supplied version 3 CSV has {len(df):,} data rows ({n_lines:,} lines including the header on line 1)"
             + (f", which is {'fewer' if len(df) < 1_000_000 else 'more'} than one million" if "million" in t else "") + ".")
    if re.search(r"real|homes?|houses?|survey|buildings", t):
        s0, _ = _note_sentence(X, r"simulation")
        if s0:
            R.answer("No, they should not be described as real homes surveyed: each row is a simulated parameter "
                     f"configuration, and the SourceNote says \"{s0.rstrip('.')}\".")
    return True


def weather(q, R, X) -> bool:
    t = norm(q.question)
    if not (re.search(r"weather", t) and re.search(r"row counts?|how many|separate|split|counts?", t)) or \
            re.search(r"\bmean\b|averag|shortlist", t):
        return False
    df = X["df"]
    vc = df["Weather_File"].astype(str).value_counts()
    tag = R.ev(X["csv"], "column Weather_File (B), lines 2-" + f"{len(df) + 1:,}",
               "; ".join(f"{k}: {v:,} rows" for k, v in vc.items()))
    R.fact("Rows by Weather_File: " + "; ".join(f"{k} = {v:,}" for k, v in vc.items())
           + f"; together {vc.sum():,} = all data rows [{tag}].")
    e = D.entry(X["xlsx_path"], "Weather_File")
    if e:
        R.note(f"ReadMe Weather_File is an {e['type']} ({e['unit']}): '{e['desc'].split(': ', 1)[-1]}' "
               f"[{C.ev_dict(R, X, 'Weather_File', e['desc'][:80], cells='B,E')}]. '2030' names the weather file a "
               "simulation was run with (a future-climate scenario label), not a year of measurements: no meter "
               "readings exist in these sources, for 2030 or any year.")
    provenance(X)
    R.answer("The CSV has " + " and ".join(f"{v:,} {k} weather rows" for k, v in vc.items())
             + f" ({vc.sum():,} rows in total).")
    if re.search(r"meter|reading|measur|actual|observ", t) and e:
        R.answer(f"No, 2030 does not mean there are meter readings from that year: Weather_File is a simulation "
                 f"{e['type'].lower()} described as '{e['desc'].split(': ', 1)[-1].rstrip('.')}', so 2030 identifies the "
                 "weather file the simulations were run with, and the sources contain no metered data.")
    return True


def units(q, R, X) -> bool:
    t = norm(q.question)
    if not re.search(r"\bunit|label|per square|\bkw\b|headcount|number of people|dictionary|floor[- ]area measure", t):
        return False
    df = X["df"]
    cols = D.columns_in(q.question, df.columns, loose=False) or D.columns_in(q.question, df.columns)
    if not cols:
        return False
    for c in cols:
        e = D.entry(X["xlsx_path"], c)
        s = df[c]
        obs = (", ".join(D.val(v) for v in sorted(s.unique())) if s.nunique() <= 12
               else f"{D.val(s.min())} to {D.val(s.max())}")
        tc = R.ev(X["csv"], f"column {c} ({col_letter(df.columns.get_loc(c))}), all data rows",
                  f"{s.nunique()} distinct values: {obs}"[:85])
        if not e:
            R.fact(f"{c} has no row in the ReadMe workbook, so no unit is documented. CSV values: {obs} [{tc}].")
            continue
        tag = C.ev_dict(R, X, c, f"{c} unit '{e['unit']}', {e['type']}", cells="A,D")
        t2 = C.ev_dict(R, X, c, e["desc"][:85], cells="E")
        R.fact(f"ReadMe row {e['row']}: {c} ({e['type']}, label '{e['label']}') unit = '{e['unit']}' [{tag}]; description: "
               f"'{e['desc'].split(': ', 1)[-1]}' [{t2}]. CSV values: {obs} [{tc}].")
        u = e["unit"].lower()
        if "area" in c.lower() and not re.search(r"m²|m2|ft", u):
            eui = D.entry(X["xlsx_path"], D.EUI)
            R.fact(f"'{e['unit']}' is an energy-per-year unit, not an area unit, so it contradicts the field name and its "
                   f"own description (area used for energy per unit area)"
                   + (f"; Energy_Use_Intensity is documented as '{eui['unit']}', which implies m²" if eui else "")
                   + ". The documented unit cannot be used as a floor-area unit; treating the values as m² is an "
                   "assumption to confirm with the publisher (or state explicitly), not something the dictionary supports.")
        if re.search(r"\bkw\b", t) and "kwh" in u:
            R.fact(f"The dictionary gives {c} in '{e['unit']}', an annual ENERGY quantity ('{e['desc'].split(': ', 1)[-1]}'), "
                   "whereas kW is a unit of POWER (rate). The column name says 'Power' but the dictionary does not "
                   "support a kW label; the correct label is kWh/year.")
        if re.search(r"person|people", u + " " + e["desc"].lower()) and re.search(r"per square|area|m²|m2", t):
            R.fact(f"The dictionary defines {c} as a headcount ('{e['unit']}', number of people), not people per m², so "
                   "multiplying it by floor area would be wrong; divide by area only if a density is needed.")
        if len(cols) == 1:
            A.units_answer(q, R, X, c, e, obs)
    return True


def doc_range(q, R, X) -> bool:
    t = norm(q.question)
    if not re.search(r"range|documented", t) or not re.search(r"min|max|below|above|outside", t):
        return False
    df = X["df"]
    for c in D.columns_in(q.question, df.columns):
        e = D.entry(X["xlsx_path"], c)
        m = re.search(r"(-?\d+(?:\.\d+)?)\s*(?:to|-|–)\s*(-?\d+(?:\.\d+)?)", e["unit"] if e else "") or \
            re.search(r"(-?\d+(?:\.\d+)?)\s*to\s*(-?\d+(?:\.\d+)?)", t)
        if not m or not pd.api.types.is_numeric_dtype(df[c]):
            continue
        lo, hi = float(m.group(1)), float(m.group(2))
        s = df[c]
        below, above = s[s < lo], s[s > hi]
        tag = C.ev_dict(R, X, c, f"{c} range given as '{e['unit']}' in the Unit column") if e else None
        tc = R.ev(X["csv"], f"column {c} ({col_letter(df.columns.get_loc(c))}), lines 2-{len(df) + 1:,}",
                  f"min {D.val(s.min())}, max {D.val(s.max())}; {len(below):,} < {D.val(lo)}, {len(above):,} > {D.val(hi)}")
        R.fact(f"Documented {c} range: {D.val(lo)} to {D.val(hi)}" + (f" [{tag}]" if tag else "") +
               f". Actual CSV minimum = {D.val(s.min())}, maximum = {D.val(s.max())} [{tc}].")
        R.fact(f"Rows below {D.val(lo)}: {len(below):,}; rows above {D.val(hi)}: {len(above):,}; outside in total: "
               f"{len(below) + len(above):,} of {len(s):,} rows; inside (inclusive bounds): {len(s) - len(below) - len(above):,}.")
        for name, part in (("below", below), ("above", above)):
            if 0 < part.nunique() <= 12:
                R.fact(f"Values {name} the range: " + "; ".join(f"{D.val(k)}: {v:,} rows"
                                                                for k, v in part.value_counts().sort_index().items()) + ".")
        if e:
            R.note(f"The ReadMe puts '{e['unit']}' in the Unit column (D{e['row']}) for {c} ('{e['label']}'), so no "
                   "physical unit is stated; the CSV values are kept as published (not clipped).")
        if not R.answers:
            def vals(part):
                v = sorted(part.unique())
                return "" if not v else f" (values {D.val(v[0])}" + (f" to {D.val(v[-1])})" if len(v) > 1 else ")")
            R.answer(f"The CSV's actual {c} minimum is {D.val(s.min())} and maximum is {D.val(s.max())}, against the "
                     f"documented range of {D.val(lo)} to {D.val(hi)}.")
            R.answer(f"{len(below):,} rows fall below {D.val(lo)}{vals(below)} and {len(above):,} rows fall above "
                     f"{D.val(hi)}{vals(above)}, so {len(below) + len(above):,} of the {len(s):,} rows lie outside the "
                     "documented range.")
    return bool(R.facts)


def means(q, R, X) -> bool:
    t = norm(q.question)
    if not re.search(r"\bmean\b|group means|averag", t) or re.search(r"shortlist", t):
        return False
    df, col = X["df"], D.EUI
    sub, scope = df, "all rows"
    w = re.search(r"(historical|2030) weather only|within (historical|2030)|(historical|2030) only", t)
    if w:
        v = next(g for g in w.groups() if g)
        v = "Historical" if v == "historical" else v
        sub, scope = df[df["Weather_File"].astype(str) == v], f"Weather_File = {v}"
    gcol = "Renewable_Energy_Usage" if "renewable" in t else "Building_Type" if re.search(r"building.type", t) \
        else "Weather_File"
    g = sub.groupby(sub[gcol].astype(str))[col].agg(["mean", "count"])
    tag = R.ev(X["csv"], f"columns {gcol}, {col}" + (f", filter {scope}" if w else "") + f", lines 2-{len(df) + 1:,}",
               "; ".join(f"{k}: n={int(r['count']):,}, mean {fmt(r['mean'])}" for k, r in g.iterrows()))
    R.fact(f"Mean {col} by {gcol} ({scope}, {len(sub):,} rows, {C.unit(X, col)}): "
           + "; ".join(f"{k} = {fmt(r['mean'])} (n = {int(r['count']):,}, unrounded {float(r['mean'])!r})" for k, r in g.iterrows())
           + f" [{tag}].")
    m = re.search(r"\b(\w+) minus (\w+)", q.question)
    if m and m.group(1) in g.index and m.group(2) in g.index:
        a, b = m.group(1), m.group(2)
        R.fact(f"{a} minus {b} = {fmt(g.loc[a, 'mean'])} − {fmt(g.loc[b, 'mean'])} = "
               f"{fmt(g.loc[a, 'mean'] - g.loc[b, 'mean'])} {C.unit(X, col)} (from unrounded means); absolute "
               f"difference {fmt(abs(g.loc[a, 'mean'] - g.loc[b, 'mean']))}, {a} "
               f"{'lower' if g.loc[a, 'mean'] < g.loc[b, 'mean'] else 'higher'}.")
    if re.search(r"all[- ]row|whole|equal|weight|overall", t):
        allm, eq = sub[col].mean(), g["mean"].mean()
        R.ev(X["csv"], f"column {col}, all data rows, lines 2-{len(df) + 1:,}",
             f"all-row mean {fmt(allm)} over {len(sub):,} rows; equal-weight of group means {fmt(eq)}")
        R.fact(f"All-row mean {col} ({len(sub):,} rows, each row weighted equally) = {fmt(allm)} (unrounded {float(allm)!r}). "
               f"Equal weighting of the {len(g)} group means = ({' + '.join(fmt(x) for x in g['mean'])}) / {len(g)} = "
               f"{fmt(eq)}. Difference all-row minus equal-weight = {fmt(allm - eq)}; they differ because the groups have "
               f"different row counts ({', '.join(f'{k}: {int(r['count']):,}' for k, r in g.iterrows())}).")
    diffs = None
    if has(q.question, r"caus|isolate|effect|attribut"):
        num = [d["name"] for d in D.dictionary(X["xlsx_path"]) if d["type"] == "Input" and d["name"] in df.columns
               and d["name"] != gcol and pd.api.types.is_numeric_dtype(df[d["name"]])]
        gm = sub.groupby(sub[gcol].astype(str))[num].mean()
        rel = ((gm.max() - gm.min()) / gm.abs().mean()).sort_values(ascending=False).head(5)
        diffs = "; ".join(f"{c} averages " + " versus ".join(f"{fmt(gm.loc[k, c])} for {k}" for k in gm.index)
                          for c in rel.index[:3])
        R.ev(X["csv"], f"columns {', '.join(rel.index[:3])}, grouped by {gcol}" + (f", filter {scope}" if w else ""),
             "group means " + "; ".join(f"{c.split('_')[0]} " + "/".join(fmt(gm.loc[k, c]) for k in gm.index)
                                        for c in rel.index[:3]))
        R.fact(f"Other inputs differ between the {gcol} groups: " + "; ".join(
            f"mean {c} " + " vs ".join(f"{k} {fmt(gm.loc[k, c])}" for k in gm.index) for c in rel.index) + ".")
        if gcol == "Renewable_Energy_Usage":
            pv = sub.groupby(sub[gcol].astype(str))["Photovoltaic_Power"].agg(lambda s: (s > 0).mean() * 100)
            R.fact("Share of rows with Photovoltaic_Power > 0: " + "; ".join(f"{k} {fmt(v)}%" for k, v in pv.items())
                   + " (renewable usage here means simulated PV generation).")
        R.note(f"The {gcol} groups are not matched on the other simulation inputs, so the difference in group means mixes "
               "the effect of the grouping with differences in those inputs; it is a descriptive comparison of simulation "
               f"rows, not an isolated causal effect of {gcol}. A causal estimate needs otherwise-identical "
               "configurations (paired rows differing only in that input).")
    provenance(X)
    A.means_answer(q, R, X, dict(t=t, col=col, sub=sub, w=w, scope=scope, gcol=gcol, g=g, m=m, diffs=diffs))
    return True


def rating(q, R, X) -> bool:
    if not has(q.question, r"rating"):
        return False
    df = X["df"]
    first = df["Building_Energy_Rating"].astype(str).str[0]
    bad = int((df["Simple_Building_Energy_Rating"].astype(str) != first).sum())
    tag = R.ev(X["csv"], "columns Simple_Building_Energy_Rating (A) and Building_Energy_Rating (J), all data rows",
               f"{bad:,} rows where the simple rating differs from the first letter")
    R.fact(f"Rows where Simple_Building_Energy_Rating differs from the first letter of Building_Energy_Rating: {bad:,} of "
           f"{len(df):,} [{tag}]; agreeing rows: {len(df) - bad:,}.")
    pairs = df.groupby("Building_Energy_Rating")["Simple_Building_Energy_Rating"].agg(lambda s: "/".join(sorted(set(s))))
    R.fact("Mapping observed: " + ", ".join(f"{k}→{v}" for k, v in pairs.items()) + ".")
    for c in ("Simple_Building_Energy_Rating", "Building_Energy_Rating"):
        e = D.entry(X["xlsx_path"], c)
        if e:
            R.note(f"ReadMe {c}: {e['type']}, '{e['desc'].split(': ', 1)[-1]}' "
                   f"[{C.ev_dict(R, X, c, f'{c}: {e['type']}; ' + e['desc'][len(c) + 2:70], cells='B,E')}]")
    R.note("Agreement only shows the two rating fields are internally consistent within the simulation table; the CSV "
           "has no address, certificate number or assessor field, so it cannot prove these are official certificates "
           "for real addresses.")
    provenance(X)
    if re.search(r"first letter", norm(q.question)):
        R.answer(f"{bad:,} of the {len(df):,} rows have a Simple_Building_Energy_Rating that disagrees with the first letter "
                 f"of Building_Energy_Rating" + (", so all rows agree." if bad == 0 else f" ({len(df) - bad:,} agree)."))
        if has(q.question, r"prove|official|certificate|real address"):
            e = D.entry(X["xlsx_path"], "Building_Energy_Rating")
            s0, _ = _note_sentence(X, r"simulation")
            R.answer("No, agreement does not prove these are official certificates for real addresses: it only shows that "
                     "two fields of the simulation table are internally consistent"
                     + (f" (the ReadMe lists Building_Energy_Rating as an {e['type']})" if e else "")
                     + ", the CSV has no address or certificate field"
                     + (", and the SourceNote describes physics-based simulations, not a municipal address census." if s0
                        else "."))
    return True


def shortlist(q, R, X) -> bool:
    spec = D.shortlist_spec(q)
    if not spec:
        return False
    df, t = X["df"], norm(q.question)
    conds = D.filters(spec, df)
    s = D.apply(df, conds)
    s = s.assign(line=s.index + 2)
    full = s.sort_values([D.EUI, "line"], kind="mergesort")
    if not conds:
        return False
    tag = R.ev(X["csv"], "filter " + D.cond_text(conds), f"{len(s):,} rows meet the shortlist")
    R.fact(f"Shortlist ({D.cond_text(conds)}): {len(s):,} simulation rows (parameter configurations, not unique real "
           f"buildings) [{tag}].")
    if re.search(r"lowest|first|inspect|top|best", t) and len(full):
        top = full.iloc[0]
        t2 = C.ev_line(R, X, int(top["line"]), [D.EUI], f"{D.EUI} = {D.val(top[D.EUI])}")
        R.fact(f"Lowest full-precision {D.EUI}: CSV line {int(top['line'])}, reported {D.EUI} = {D.val(top[D.EUI])} "
               f"({fmt(top[D.EUI])} {C.unit(X, D.EUI)}) [{t2}]. Next: " + "; ".join(
                   f"line {int(r['line'])} = {D.val(r[D.EUI])}" for _, r in full.iloc[1:3].iterrows()) + ".")
        if not re.search(r"bound|round|review", t):
            R.answer(f"Inspect CSV line {int(top['line'])} first: it has the lowest full-precision {D.EUI} of the "
                     f"{len(s):,} shortlisted simulation rows, with a reported {D.EUI} of {D.val(top[D.EUI])} "
                     f"({fmt(top[D.EUI])} {C.unit(X, D.EUI)} rounded to two decimals).")
    m = re.search(r"(upper|lower)[\w ]{0,20}?bound of (\d+(?:\.\d+)?)", t)
    if m:
        c = (D.columns_in(q.question, df.columns) or ["HVAC_Efficiency"])[0]
        b = float(m.group(2))
        out = s[s[c] > b] if m.group(1) == "upper" else s[s[c] < b]
        t3 = R.ev(X["csv"], f"shortlist rows, column {c}", f"{len(out):,} shortlisted rows {'>' if m.group(1) == 'upper' else '<'} {D.val(b)}")
        R.fact(f"An {m.group(1)} {c} bound of {D.val(b)} would exclude {len(out):,} shortlisted rows "
               f"({c} values " + ", ".join(f"{D.val(k)}: {v:,}" for k, v in out[c].value_counts().sort_index().items())
               + f") and leave {len(s) - len(out):,} [{t3}].")
        R.note("That is a substantive data filter, not a formatting change: it removes rows and changes counts and "
               "rankings (the ReadMe range is a documented range the CSV already exceeds; the SourceNote says not to "
               "silently repair source values).")
        hit = out.sort_values([D.EUI, "line"], kind="mergesort")
        lost_top = len(hit) and len(full) and int(full.iloc[0]["line"]) == int(hit.iloc[0]["line"])
        if lost_top:
            R.fact(f"It would also remove the current lowest-EUI row (line {int(full.iloc[0]['line'])}).")
        vv = sorted(out[c].unique())
        R.answer(f"An {m.group(1)} {c} bound of {D.val(b)} would exclude {len(out):,} of the {len(s):,} currently "
                 f"shortlisted rows" + (f" (those with {c} {D.val(vv[0])} to {D.val(vv[-1])})" if len(vv) > 1 else "")
                 + f" and leave {len(s) - len(out):,}.")
        if len(out) and re.search(r"harmless|formatting|cosmetic", t):
            R.answer("No, it is not a harmless formatting change: it is a substantive filter that removes source rows and "
                     "changes counts and rankings"
                     + (f", including the current lowest-EUI row on CSV line {int(full.iloc[0]['line'])}" if lost_top else "")
                     + ", and the SourceNote says not to silently repair source values.")
    n = re.search(r"review (\d+)|(\d+)(?:st|nd|rd|th) record", t)
    if n and re.search(r"round", t):
        k = int(n.group(1) or n.group(2))
        s2 = s.assign(r2=[rnd(v, 2) for v in s[D.EUI]])
        rnd_sorted = s2.sort_values(["r2", "line"], kind="mergesort")
        if len(s) >= k:
            a, b = full.iloc[k - 1], rnd_sorted.iloc[k - 1]
            same = int(a["line"]) == int(b["line"])
            R.fact(f"Position {k}: full-precision sort selects CSV line {int(a['line'])} ({D.EUI} {D.val(a[D.EUI])}); "
                   f"rounded-then-line sort selects CSV line {int(b['line'])} ({D.val(b[D.EUI])}, rounded "
                   f"{fmt(b[D.EUI])}). {'Same record.' if same else 'Different records.'}")
            if not same:
                for ln in sorted({int(a["line"]), int(b["line"])}):
                    v = float(s.loc[ln - 2, D.EUI])
                    C.ev_line(R, X, ln, [D.EUI], f"{D.EUI} = {D.val(v)} (rounds to {fmt(v)})")
                R.fact(f"Both round to {fmt(a[D.EUI])}, so rounding creates a tie; the line-number tie-break then picks "
                       f"the lower line {min(int(a['line']), int(b['line']))}, while full precision ranks line "
                       f"{int(a['line'])} first because {D.val(a[D.EUI])} < {D.val(b[D.EUI])}.")
            if same:
                R.answer(f"Yes, rounding {D.EUI} to two decimals before sorting selects the same {A.ordinal(k)} record, CSV line "
                         f"{int(a['line'])} ({D.val(a[D.EUI])}).")
            elif fmt(a[D.EUI]) == fmt(b[D.EUI]):
                lo_l = min(int(a["line"]), int(b["line"]))
                R.answer(f"No, the rounded sort does not select the same {A.ordinal(k)} record: full-precision sorting puts CSV "
                         f"line {int(a['line'])} ({D.EUI} {D.val(a[D.EUI])}) at position {k}, while the rounded sort picks "
                         f"CSV line {int(b['line'])} ({D.val(b[D.EUI])}).")
                R.answer(f"Both values round to {fmt(a[D.EUI])}, so rounding creates a tie and the line-number tie-break "
                         f"picks the lower line {lo_l}, whereas full precision ranks line {int(a['line'])} first because "
                         f"{D.val(a[D.EUI])} is smaller than {D.val(b[D.EUI])}.")
            win = full.iloc[max(0, k - 3):k + 2]
            R.fact(f"Full-precision ranks {max(1, k - 2)}-{k + 2}: " + "; ".join(
                f"#{i} line {int(r['line'])} {D.val(r[D.EUI])}" for i, (_, r) in enumerate(win.iterrows(), max(1, k - 2))) + ".")
    if re.search(r"how many", t) and not (m or n or R.answers):
        nice = D.cond_text(conds).replace(" == ", " = ").replace("<=", "≤").replace(">=", "≥")
        R.answer(f"{len(s):,} simulation rows meet the shortlist ({nice}); these are parameter "
                 "configurations, not unique real buildings.")
    return True


def overview(q, R, X):
    df = X["df"]
    vc = df["Weather_File"].astype(str).value_counts()
    tag = R.ev(X["csv"], "header line 1 and all data rows", f"{len(df):,} data rows, {df.shape[1]} columns")
    R.fact(f"CSV: {len(df):,} data rows (lines 2-{len(df) + 1:,}), {df.shape[1]} columns [{tag}]; Weather_File "
           + ", ".join(f"{k}: {v:,}" for k, v in vc.items()) + f"; mean {D.EUI} {fmt(df[D.EUI].mean())}.")
    for c in D.columns_in(q.question, df.columns):
        e = D.entry(X["xlsx_path"], c)
        s = df[c]
        R.fact(f"{c}: " + (f"ReadMe unit '{e['unit']}', {e['type']}; " if e else "no ReadMe row; ")
               + (f"values {', '.join(D.val(v) for v in sorted(s.unique()))}" if s.nunique() <= 12
                  else f"min {D.val(s.min())}, max {D.val(s.max())}, mean {fmt(s.mean()) if pd.api.types.is_numeric_dtype(s) else ''}"))
    for ln in D.lines_in(q.question)[:3]:
        r = D.row(df, ln)
        tg = R.ev(X["csv"], f"line {ln}, all {df.shape[1]} columns", "full simulation record")
        R.fact(f"CSV line {ln} [{tg}]: " + ", ".join(f"{c}={D.val(r[c])}" for c in df.columns))
    provenance(X)


HANDLERS = [C.formula, C.components, C.line_change, C.hypothetical, headers, distinct, rows, weather, units,
            doc_range, means, rating]


def retrieve(q: Question, S: Sources, R: Retrieval) -> None:
    X = dict(R=R, csv=S.sid(D.CSV), csv_path=str(S.path(D.CSV)))
    X["df"] = D.frame(X["csv_path"])
    X["xlsx"] = S.sid(D.XLSX) if S.has(D.XLSX) else None
    X["xlsx_path"] = str(S.path(D.XLSX)) if S.has(D.XLSX) else None
    X["note"] = S.sid(D.NOTE) if S.has(D.NOTE) else None
    X["note_text"] = S.text(D.NOTE) if S.has(D.NOTE) else ""
    fired = shortlist(q, R, X)
    authors = 1 if R.answers else 0
    for h in HANDLERS:
        if fired and h in (rows, means, doc_range):
            continue
        n0 = len(R.answers)
        if h(q, R, X):
            fired = True
            authors += len(R.answers) > n0
            if h in (C.formula, C.components):
                break
    if authors > 1:
        R.answers.clear()  # two branches answered one question: let the model reconcile from the facts
    if not fired:
        overview(q, R, X)
    if has(q.question, r"half[_ ]up|round") or has(q.context, r"half[_ ]up"):
        R.note("Rounding: two decimals, HALF_UP, applied only to final results (counts exact).")
