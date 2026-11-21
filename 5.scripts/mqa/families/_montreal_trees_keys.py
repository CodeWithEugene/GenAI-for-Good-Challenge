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
        return named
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
    return True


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
    return True


# ---------- date fields ----------

def h_dates(c: Ctx) -> bool:
    if not c.has(r"date_?rel|date_?plant|planting date|plantation|\bage\b|date_prise"):
        return False
    for f in ("Date_relevé", "Date_plantation"):
        d = define(c, f, f.replace("é", "e"))
        if d:
            c.R.fact(d + ".")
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
    c.R.note("Date_Releve is the date of the latest DHP measurement, so using it as a planting date would date the "
             "measurement, not the planting, and would make trees look younger than they are; rows without "
             "Date_Plantation should stay unknown for age (or use a separately justified method), not be filled with "
             "Date_Releve.")
    return True
