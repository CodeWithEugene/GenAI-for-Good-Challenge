"""Montréal trees: key uniqueness, history measurement counts, species labels and date fields."""
from __future__ import annotations

import re

from ._montreal_trees_data import Ctx, blank, cat_resource, col, type_col
from ._montreal_trees_records import define, n

GLOSS = {"sans remplacement": "'without replacement' (a site with no tree replanted)",
         "vacant": "'vacant' (an empty planting site)", "souche": "'stump'", "a choisir": "'to be chosen' (species not yet selected)", "inconnu": "'unknown'"}
DEFAULT_KEYS = {"history.csv": ["RAD_TYPE", "RAD_EMP_NO"], "north.csv": ["Arrond", "Invent", "No_empl"]}


def key_cols(c: Ctx, df, name: str) -> list[str]:
    """Key columns named in the question (exact column names), else the file's documented identifier pair."""
    named = [cn for cn in df.columns if re.search(rf"(?<![\w]){re.escape(cn.lower())}(?![\w])", c.text)]
    if len(named) >= 2:
        return sorted(named, key=lambda cn: c.text.find(cn.lower()))
    keys = DEFAULT_KEYS.get(name) or [k for k in (type_col(df), col(df, r"EMP_NO")) if k]
    return [k for k in keys if k in df.columns]


def key_stats(df, keys) -> dict:
    g = df.groupby(keys, sort=False).size()
    return {"rows": len(df), "distinct": len(g), "dup_keys": int((g > 1).sum()), "dup_rows": int(g[g > 1].sum()),
            "max": int(g.max()), "exact": int(df.duplicated().sum()), "excess": len(df) - len(g)}


def h_keys(c: Ctx) -> bool:
    if "join" in c.flags or "removal" in c.flags:
        return False
    if not c.has(r"distinct|duplicate|identify one row|combinations|unique|overcount|\bpairs?\b"):
        return False
    for name in c.data_files():
        df = c.df(name)
        keys = key_cols(c, df, name)
        if not keys:
            continue
        k = key_stats(df, keys)
        kj = "/".join(keys)
        t = c.ev(name, f"columns {', '.join(keys)}, all {n(k['rows'])} data rows",
                 f"{n(k['rows'])} rows, {n(k['distinct'])} distinct {kj}")
        what = "measurement rows" if name == "history.csv" else "data rows"
        c.R.fact(f"{name}: {n(k['rows'])} {what} (header excluded); {n(k['distinct'])} distinct {kj} combinations "
                 f"(identifiers compared as strings) [{t}].")
        if k["excess"]:
            c.R.fact(f"{name}: rows exceed distinct {kj} keys by {n(k['excess'])}; {n(k['dup_keys'])} keys occur more than "
                     f"once, covering {n(k['dup_rows'])} rows (most repeated key: {k['max']} rows); {n(k['exact'])} rows are "
                     "exact duplicates of another full row. So a row count overcounts the recorded keys."
                     if name != "history.csv" else
                     f"{name}: on average {k['rows'] / k['distinct']:.2f} measurements per {kj} pair (maximum "
                     f"{k['max']}); {n(k['exact'])} rows are exact duplicates of another full row.")
        else:
            c.R.fact(f"Duplicate check on {name}: every {kj} combination occurs exactly once (0 duplicated keys), so in "
                     f"this snapshot {kj} identifies one row; that is an observed property of this file, not a guarantee "
                     "for future versions.")
        if name == "history.csv":
            history_notes(c)
        if len(c.data_files()) == 1:
            _answer_keys(c, name, kj, k)
    return True


def _answer_keys(c: Ctx, name: str, kj: str, k: dict) -> None:
    if name == "history.csv":
        c.R.answer(f"{name} has {n(k['rows'])} measurement rows and {n(k['distinct'])} distinct {kj} pairs.")
        d = define(c, "EMP_NO", "EMP_NO") or ""
        if c.has(r"tree count|count of trees|number of trees|call .* trees?") and re.search(r"emplacement", d, re.I):
            c.R.answer(f"No, the first number is not a tree count: the file is a history of DHP measurements, with about "
                       f"{k['rows'] / k['distinct']:.2f} measurements per pair (up to {k['max']}) and {n(k['exact'])} rows "
                       "that exactly duplicate another row, and the dictionary describes EMP_NO as the number of the "
                       "tree's location (emplacement), so even the pair count is a count of recorded locations rather "
                       "than individual trees.")
        return
    if not k["excess"]:
        c.R.answer(f"{'Yes. ' if c.has(r'identify|unique') else ''}In this {name} snapshot every {kj} combination occurs "
                   f"exactly once: {n(k['rows'])} records give {n(k['distinct'])} distinct {kj} values, with 0 duplicated "
                   "keys.")
        c.R.answer("That is an observed property of this file, not a guarantee for future versions.")
        return
    lead = "No. " if c.has(r"identify|unique") else ""
    c.R.answer(f"{lead}{name} has {n(k['rows'])} rows but only {n(k['distinct'])} distinct {kj} combinations.")
    c.R.answer(f"{'Yes, a' if c.has(r'overcount') else 'A'} row count would overcount the recorded keys by "
               f"{n(k['excess'])}: {n(k['dup_keys'])} keys appear more than once, across {n(k['dup_rows'])} rows (one key "
               f"appears {k['max']} times), and {n(k['exact'])} rows are exact duplicates of another full row.")


def history_notes(c: Ctx) -> None:
    cr = cat_resource(c.sid("catalogue.json"), r"Historique") if c.sid("catalogue.json") else None
    if cr:
        d = re.sub(r"\s+", " ", cr[1]["description"]).strip()
        t = c.ev("catalogue.json", f"result.resources[{cr[0]}].description", d[:85])
        c.R.note(f"catalogue.json resource '{cr[1]['name']}': \"{d[:160]}...\" i.e. a file of DHP growth "
                 f"measurements, one row per measurement [{t}].")
    d = define(c, "EMP_NO", "EMP_NO")
    if d:
        c.R.note(d + ". RAD_EMP_NO therefore numbers a tree location (emplacement), repeated in each measurement row, so "
                 "the row count is a number of measurements, not of trees; even distinct pairs are recorded locations, "
                 "not a verified count of individual trees.")


# ---------- species labels ----------

def h_species(c: Ctx) -> bool:
    if not c.has(r"species|essence"):
        return False
    for name in c.data_files():
        df = c.df(name)
        lc = col(df, r"Essence_latin", r"ESSENCE_LATIN")
        if not lc:
            continue
        sig = col(df, r"Sigle")
        vc = df[lc].str.strip().value_counts()
        vc = vc[vc.index != ""]
        quoted = re.findall(r"\b([A-Z][A-Z]+(?: [A-Z]+)+)\b", c.q.question)
        no_code = set(df.loc[blank(df[sig]), lc].str.strip()) if sig else set()
        placeholders = [lab for lab in vc.index if lab in no_code and len(lab.split()) <= 2
                        and lab.split()[0] not in {v.split()[0] for v in vc.index if v not in no_code}] + \
            [lab for lab in quoted if lab in vc.index]
        placeholders = list(dict.fromkeys(placeholders))
        rest = [lab for lab in vc.index if lab not in placeholders]
        genus = [lab for lab in rest if len(lab.split()) == 1]
        sp = [lab for lab in rest if re.search(r"\bSPP?\.?$|\bSP\.", lab)]
        cult = [lab for lab in rest if re.search(r"'|\bCV\b|\bX\b|[A-Z]\. ", lab)]
        binom = {" ".join(lab.split()[:2]) for lab in rest if lab not in genus + sp and len(lab.split()) >= 2
                 and "'" not in " ".join(lab.split()[:2]) and not re.search(r"\.", lab.split()[1])}
        t = c.ev(name, f"column {lc}, distinct values", f"{len(vc)} distinct {lc} labels")
        c.R.fact(f"{name}: {len(vc)} distinct non-blank {lc} labels over {n(len(df))} rows [{t}].")
        if placeholders:
            t2 = c.ev(name, f"column {lc} = " + " / ".join(placeholders[:3]),
                      "; ".join(f"{p} {n(vc[p])} rows" for p in placeholders[:3]))
            c.R.fact(f"{name}: non-taxon placeholder labels counted as distinct labels: "
                     + "; ".join(f"'{p}' {n(vc[p])} rows" + (f" (blank {sig})" if p in no_code else "") for p in placeholders)
                     + f" [{t2}]." + "".join(f" '{p}' means {GLOSS[p.lower()]}, not a species." for p in placeholders
                                             if p.lower() in GLOSS))
        c.R.fact(f"{name}: other labels mix taxonomic levels: {len(genus)} genus-only labels (e.g. "
                 f"{', '.join(genus[:4])}); {len(sp)} 'SP.' (unidentified species) labels; {len(cult)} cultivar, "
                 f"variety or hybrid labels (e.g. {', '.join(cult[:2])}); the labels reduce to about {len(binom)} distinct "
                 "genus + species epithets. So the distinct-label count is not a count of biological species.")
        if placeholders and len(c.data_files()) == 1 and c.has(r"distinct|count"):
            ph = ", ".join(f"'{p}' ({n(vc[p])} rows)" for p in placeholders)
            gl = "; ".join(f"'{p}' means {GLOSS[p.lower()]}" for p in placeholders if p.lower() in GLOSS)
            c.R.answer(f"No. {name} has {len(vc)} distinct {lc} labels, but they are not all biological species: {ph} "
                       f"are placeholders" + (f" with a blank {sig} (no species code)" if all(p in no_code for p in
                                                                                             placeholders) else "")
                       + ", not taxa" + (f" ({gl})." if gl else "."))
            c.R.answer(f"The remaining labels also mix taxonomic levels, with {len(genus)} genus-only labels, {len(sp)} "
                       f"unidentified 'SP.' labels and {len(cult)} cultivar, variety or hybrid labels, so the labels must "
                       f"be cleaned and collapsed to genus + species (roughly {len(binom)} names) before counting species.")
    return True


# ---------- date fields ----------

def h_dates(c: Ctx) -> bool:
    if not c.has(r"date_?rel|date_?plant|planting date|plantation|\bage\b|date_prise"):
        return False
    defs = {}
    for f in ("Date_relevé", "Date_plantation"):
        d = defs[f] = define(c, f, f.replace("é", "e"))
        if d:
            c.R.fact(d + ".")
    defs_ok = bool(re.search(r"derni\w+ prise du DHP", defs["Date_relevé"] or "", re.I)
                   and re.search(r"plantation", defs["Date_plantation"] or "", re.I))
    for name in c.data_files():
        df = c.df(name)
        rc, pc = col(df, r"Date_Rel\w*", r"Date_prise"), col(df, r"Date_Plant\w*")
        if not (rc and pc):
            continue
        pb, rb = blank(df[pc]), blank(df[rc])
        both = ~pb & ~rb
        r10, p10 = df[rc].str[:10], df[pc].str[:10]
        same, before = int((both & (r10 == p10)).sum()), int((both & (r10 < p10)).sum())
        yr = df[rc].str[:4].where(~rb)
        odd = int(((yr < "1900") | (yr > "2100")).sum())
        t = c.ev(name, f"columns {rc} and {pc}", f"{pc} blank {n(pb.sum())}; {rc} blank {n(rb.sum())}")
        c.R.fact(f"{name}: {pc} is blank in {n(pb.sum())} of {n(len(df))} rows; {n((pb & ~rb).sum())} of those have a "
                 f"{rc}. Where both are present ({n(both.sum())} rows), {rc} equals {pc} on the same day in {n(same)} rows "
                 f"and is earlier than the planting date in {n(before)} rows; {n(odd)} {rc} values have years before 1900 "
                 f"or after 2100 [{t}].")
        if defs_ok and len(c.data_files()) == 1 and c.has(r"planting date|as the plant"):
            avail = " 'when available'" if re.search(r"lorsque disponible", defs["Date_plantation"], re.I) else ""
            c.R.answer(f"No. The dictionary defines {rc} as the date of the latest DHP (diameter) measurement and {pc} as "
                       f"the planting date{avail}, so {rc} records when the tree was last measured, not when it was "
                       "planted.")
            c.R.answer(f"In {name}, {pc} is blank in {n(pb.sum())} of {n(len(df))} records ({n((pb & ~rb).sum())} of them "
                       f"have a {rc}), and where both dates exist {rc} falls on the planting day in only {n(same)} of "
                       f"{n(both.sum())} records (and before planting in {n(before)}), so filling the blanks with {rc} "
                       "would make trees look younger than they are; leave those ages unknown instead.")
    c.R.note("Date_Releve is the date of the latest DHP measurement, so using it as a planting date would date the "
             "measurement, not the planting, and would make trees look younger than they are; rows without "
             "Date_Plantation should stay unknown for age (or use a separately justified method), not be filled with "
             "Date_Releve.")
    return True
