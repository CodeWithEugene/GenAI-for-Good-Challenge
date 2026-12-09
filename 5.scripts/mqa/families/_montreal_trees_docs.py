"""Montréal trees: cross-file and documentation handlers (history join, removal estimate, borough coverage,
dataset scope, DHP meaning). Each handler returns True when it fired."""
from __future__ import annotations

import re

from ._montreal_trees_data import (Ctx, blank, boroughs_in, cat_resource, catalogue, coverage, name_key, pdf_boroughs,
                                   pdf_find, pdf_text)
from ._montreal_trees_records import _height, define, n

COV_GLOSS = {r"^Num": "code", r"^En rue": "street trees georeferenced", r"^Hors rue": "off-street trees georeferenced",
             r"^Provenance": "data source system", r"^Inclusion": "included in the unified (consolidated) file",
             r"^Date du dernier": "date of last data delivery"}


def _hist_cur(c: Ctx):
    h, cur = c.df("history.csv"), c.df("current.csv")
    hk = (h["RAD_TYPE"] + "|" + h["RAD_EMP_NO"]).drop_duplicates()
    ck = cur["INV_TYPE"] + "|" + cur["EMP_NO"]
    return h, cur, hk, ck


def h_join(c: Ctx) -> bool:
    if not (c.has(r"\bjoin") and c.listed("history.csv") and c.listed("current.csv")):
        return False
    c.flags.add("join")
    h, cur, hk, ck = _hist_cur(c)
    both = int(hk.isin(set(ck)).sum())
    t1 = c.ev("history.csv", "header row", "columns " + ", ".join(h.columns))
    t2 = c.ev("current.csv", "columns INV_TYPE and EMP_NO", f"{n(len(cur))} rows, {n(ck.nunique())} distinct INV_TYPE+EMP_NO")
    c.R.fact(f"First join: history.csv RAD_TYPE + RAD_EMP_NO to current.csv INV_TYPE + EMP_NO (both as strings). "
             f"history.csv has only the columns {', '.join(h.columns)} (no borough column) [{t1}]; in current.csv the "
             f"INV_TYPE + EMP_NO pair is unique ({n(ck.nunique())} distinct pairs for {n(len(cur))} rows) [{t2}].")
    c.ev("history.csv", "columns RAD_TYPE, RAD_EMP_NO matched to current.csv INV_TYPE, EMP_NO",
         f"{n(both)} of {n(len(hk))} distinct history pairs match a current row")
    c.R.fact(f"Match check: {n(both)} of {n(len(hk))} distinct history pairs find a current row; {n(len(ck) - both)} "
             f"current rows have no history pair and {n(len(hk) - both)} history pairs have no current row.")
    shared = int((cur.groupby("EMP_NO")["INV_TYPE"].nunique() > 1).sum())
    c.R.fact(f"EMP_NO alone is not enough: {n(shared)} EMP_NO values occur under both INV_TYPE R and H in current.csv, "
             "so the type code must be part of the key.")
    d = define(c, "EMP_NO", "EMP_NO")
    if d:
        c.R.note(d + ".")
    sp = cur["Essence_latin"].value_counts()
    last = h.drop_duplicates(["RAD_TYPE", "RAD_EMP_NO"], keep="last").merge(
        cur, left_on=["RAD_TYPE", "RAD_EMP_NO"], right_on=["INV_TYPE", "EMP_NO"])
    agree = int((last["ESSENCE_LATIN"] == last["Essence_latin"]).sum())
    t3 = c.ev("current.csv", "column Essence_latin, value counts", f"{len(sp)} distinct names; top '{sp.index[0]}' {n(sp.iloc[0])} rows")
    c.R.fact(f"The Latin species name is not a key: current.csv has only {len(sp)} distinct Essence_latin values for "
             f"{n(len(cur))} rows, and the most common ('{sp.index[0]}') covers {n(sp.iloc[0])} rows [{t3}]. Use it only "
             f"as a check after the key join: species agree for {n(agree)} of {n(len(last))} matched pairs (latest history row).")
    if ck.nunique() == len(cur) and sp.iloc[0] > 1:
        c.R.answer(f"Join history.csv to current.csv on RAD_TYPE = INV_TYPE and RAD_EMP_NO = EMP_NO, compared as strings: "
                   f"that pair is unique in current.csv ({n(ck.nunique())} pairs for {n(len(cur))} rows) and {n(both)} of "
                   f"the {n(len(hk))} distinct history pairs find a match.")
        c.R.answer(f"No, the Latin species name is not enough: current.csv has only {len(sp)} distinct Essence_latin "
                   f"values for {n(len(cur))} rows (the most common, '{sp.index[0]}', covers {n(sp.iloc[0])} rows)"
                   + (f", and even EMP_NO alone repeats across R and H ({n(shared)} numbers)" if shared else "")
                   + f", so use the species name only as a check after the key join (it agrees for {n(agree)} of "
                     f"{n(len(last))} matched pairs).")
    return True


def h_removal(c: Ctx) -> bool:
    if not (c.has(r"remov|subtract|felled|cut down|lost trees") and c.listed("history.csv") and c.listed("current.csv")):
        return False
    c.flags.add("removal")
    h, cur, hk, ck = _hist_cur(c)
    both = int(hk.isin(set(ck)).sum())
    t1 = c.ev("history.csv", "columns RAD_TYPE and RAD_EMP_NO", f"{n(len(hk))} distinct pairs in {n(len(h))} rows")
    t2 = c.ev("current.csv", "columns INV_TYPE and EMP_NO", f"{n(len(cur))} rows")
    c.R.fact(f"history.csv has {n(len(hk))} distinct RAD_TYPE/RAD_EMP_NO pairs (in {n(len(h))} measurement rows) [{t1}]; "
             f"current.csv has {n(len(cur))} rows [{t2}]; the raw difference is {n(len(hk) - len(cur))}.")
    c.R.fact(f"Pair-level comparison: {n(both)} pairs are in both files; {n(len(hk) - both)} history pairs are absent from "
             f"current.csv and {n(len(ck) - both)} current rows have no history pair, so the difference of counts nets two "
             "different groups and is not a count of removals.")
    m, only_h, only_c = None, [], []
    if c.sid("catalogue.json"):
        cr = cat_resource(c.sid("catalogue.json"), r"Historique")
        m = re.search(r"\(([^()]*,[^()]*)\)", cr[1]["description"]) if cr else None
        if m:
            hist_b = [b.strip() for b in m.group(1).split(",")]
            cur_b = sorted(set(cur["ARROND_NOM"]))
            ck_ = {name_key(x) for x in cur_b}
            only_h = [b for b in hist_b if name_key(b) not in ck_]
            only_c = [b for b in cur_b if name_key(b) not in {name_key(x) for x in hist_b}]
            t3 = c.ev("catalogue.json", f"result.resources[{cr[0]}].description",
                      f"history covers {len(hist_b)} boroughs, incl. {', '.join(only_h)}"[:90])
            if only_c:
                c.ev("current.csv", "column ARROND_NOM, distinct values", f"{len(cur_b)} boroughs, incl. {', '.join(only_c)}"[:90])
            c.R.fact(f"Borough scope differs: the catalogue lists {len(hist_b)} boroughs for the history file [{t3}], "
                     f"while current.csv contains {len(cur_b)} ARROND_NOM values; boroughs listed for history but absent "
                     f"from current.csv: {', '.join(only_h) or 'none'}; boroughs in current.csv not in the history list: "
                     f"{', '.join(only_c) or 'none'}.")
    d = define(c, "EMP_NO", "EMP_NO")
    c.R.note((d + ". " if d else "") + "The identifiers are location numbers and the history file has no status or "
             "removal field, so a pair missing from today's file may reflect scope, renumbering or a replanted site; "
             "subtracting counts is not a valid removal estimate.")
    c.R.answer(f"No. history.csv has {n(len(hk))} distinct RAD_TYPE/RAD_EMP_NO pairs and current.csv has {n(len(cur))} "
               f"rows, a difference of {n(len(hk) - len(cur))}, but that net figure mixes {n(len(hk) - both)} history pairs "
               f"absent from current.csv with {n(len(ck) - both)} current rows that have no history.")
    if m and (only_h or only_c):
        c.R.answer("The files also cover different boroughs: the catalogue lists "
                   + (f"{', '.join(only_h)} for the history file, which current.csv does not contain" if only_h else "")
                   + ("; " if only_h and only_c else "")
                   + (f"current.csv includes {', '.join(only_c)}, which the history list omits" if only_c else "") + ".")
    if d and re.search(r"emplacement", d, re.I) and not any(
            re.search(r"statut|status|etat|état|retir|abatt", x, re.I) for x in list(h.columns) + list(cur.columns)):
        c.R.answer("EMP_NO numbers a tree location (emplacement) and neither file records removals, so a missing pair can "
                   "reflect scope, renumbering or replanting; subtracting the counts is not a valid estimate of trees "
                   "removed.")
    return True


def _cov_row(c: Ctx, row) -> str:
    cov = coverage(c.sid("coverage.csv"))
    code = row[cov.columns[0]].strip()
    parts = []
    for col_ in cov.columns[2:]:
        g = next((v for p, v in COV_GLOSS.items() if re.search(p, col_)), col_)
        parts.append(f"{g} = '{row[col_]}'")
    t = c.ev("coverage.csv", f"row {cov.columns[0].strip()}={code} ({row['Arrondissement']})",
             "; ".join(row[x] for x in cov.columns[2:])[:88])
    return f"coverage.csv: {row['Arrondissement']} (code {code}): " + "; ".join(parts) + f" [{t}]."


def h_coverage(c: Ctx) -> bool:
    if not c.listed("coverage.csv"):
        return False
    cov = coverage(c.sid("coverage.csv"))
    codec, namec, incl = cov.columns[0], "Arrondissement", next(x for x in cov.columns if x.startswith("Inclusion"))
    named = boroughs_in(c.q.question, cov[namec])
    named.sort(key=lambda b: name_key(c.q.question).find(name_key(b)))
    cur =c.df("current.csv") if c.listed("current.csv") else None
    info = {}
    for b in named:
        row = cov[cov[namec] == b].iloc[0]
        code = row[codec].strip()
        info[b] = {"row": row, "code": code, "cur": None, "file": None, "res": None}
        c.R.fact(_cov_row(c, row))
        if cur is not None:
            k = int((cur["ARROND"].str.strip() == code).sum())
            kn = int((cur["ARROND_NOM"].map(name_key) == name_key(b)).sum())
            info[b]["cur"] = (k, kn)
            t = c.ev("current.csv", f"column ARROND = {code} / ARROND_NOM = {b}", f"{k} rows with ARROND {code}")
            c.R.fact(f"current.csv: {n(k)} rows with ARROND = {code} and {n(kn)} rows with ARROND_NOM '{b}' [{t}].")
        for f in ("outremont.csv", "north.csv"):
            if c.listed(f) and set(c.df(f).iloc[:, 2 if f == "outremont.csv" else 1].str.strip()) == {code}:
                df = c.df(f)
                info[b]["file"] = (f, len(df))
                t = c.ev(f, f"all data rows (ARROND = {code})", f"{n(len(df))} data rows for {b}")
                c.R.fact(f"{f} is a separate {b} export in this package: {n(len(df))} data rows, all with borough code "
                         f"{code} [{t}]. So 'non' in coverage.csv means the borough is not in the unified (consolidated) "
                         "file, not that no file for it exists.")
        if c.listed("catalogue.json"):
            cr = cat_resource(c.sid("catalogue.json"), re.escape(b))
            if cr:
                info[b]["res"] = cr[1]
                t = c.ev("catalogue.json", f"result.resources[{cr[0]}]", f"'{cr[1]['name']}', last_modified {cr[1]['last_modified'][:10]}")
                c.R.fact(f"catalogue.json lists resource '{cr[1]['name']}' (created {cr[1]['created'][:10]}, last modified "
                         f"{cr[1]['last_modified'][:10]}) [{t}].")
    cov_res = None
    if c.listed("catalogue.json"):
        cr = cat_resource(c.sid("catalogue.json"), r"etatinventaire|tat de l.inventaire")
        if cr:
            cov_res = cr[1]
            t = c.ev("catalogue.json", f"result.resources[{cr[0]}].last_modified", f"coverage table last modified {cr[1]['last_modified'][:10]}")
            c.R.note(f"The coverage table ('{cr[1]['name']}') was last modified {cr[1]['last_modified'][:10]} [{t}], so "
                     "its availability flags predate newer resources in the same catalogue.")
    codes = {}
    if c.has(r"\bcodes?\b|borough number") and c.listed("dictionary.pdf"):
        codes = _codes(c, cov, codec, namec, named)
    present, extra = None, []
    if cur is not None and c.has(r"includ|unified|present|consolidated|zero|comparison"):
        present = sorted(set(cur["ARROND"].str.strip()), key=int)
        t = c.ev("current.csv", "column ARROND, distinct values", f"{len(present)} codes: {', '.join(present)}")
        yes = set(cov.loc[cov[incl].str.strip().str.lower() == "oui", codec].str.strip())
        miss = [f"{r[namec]} ({r[codec].strip()})" for _, r in cov.iterrows() if r[codec].strip() in yes - set(present)]
        extra = [f"{r[namec]} ({r[codec].strip()})" for _, r in cov.iterrows() if r[codec].strip() in set(present) - yes]
        c.R.fact(f"current.csv ARROND codes present: {', '.join(present)} ({len(present)} boroughs) [{t}]. Marked included "
                 f"('oui') in coverage.csv but absent from current.csv: {', '.join(miss) or 'none'}; present in current.csv "
                 f"but marked not included: {', '.join(extra) or 'none'}.")
    if c.has(r"zero|0 trees|comparison|defensible"):
        c.R.note("A borough missing from the consolidated file is not a borough with zero trees: the coverage table marks "
                 "its data as not included / not available, so its count is unknown (missing), and it should be "
                 "excluded or flagged in a borough comparison rather than entered as 0.")
    _answer_coverage(c, info, incl, codes, present, extra, cov_res)
    return True


def _is(v: str, word: str) -> bool:
    return v.strip().lower() == word


def _answer_coverage(c: Ctx, info: dict, incl: str, codes: dict, present, extra, cov_res) -> None:
    if not info:
        return
    if codes:
        if len(codes) != 1:
            return
        b, (pdf_name, pdf_code, page, cc, others) = next(iter(codes.items()))
        if pdf_code == cc:
            c.R.answer(f"Yes. coverage.csv and the dictionary PDF (p.{page}) both give {b} the code {cc}.")
        else:
            c.R.answer(f"No. coverage.csv gives {b} the code {cc}, while the dictionary PDF lists '{pdf_name}' as "
                       f"{pdf_code} (p.{page})" + (f", the same code the PDF also gives {', '.join(others)}" if others
                                                   else "") + ".")
            c.R.answer("Check the code against the data files (ARROND together with ARROND_NOM) before joining by "
                       "borough number rather than trusting either document.")
        return
    if c.has(r"zero|defensible|0 trees"):
        if len(info) != 1:
            return
        b, i = next(iter(info.items()))
        r = i["row"]
        if not i["cur"] or any(i["cur"]) or not _is(r[incl], "non"):
            return
        last = r.iloc[-1].strip()
        c.R.answer(f"No. current.csv has 0 rows for {b} (ARROND {i['code']}) because coverage.csv marks {b} as not "
                   f"included in the unified file (data source {r.iloc[4].strip()}, last delivery '{last}'), not because "
                   "the borough has no trees.")
        c.R.answer(f"Its tree count is unknown, so {b} should be excluded or flagged as missing in a borough comparison "
                   "rather than entered as zero.")
        return
    if present is not None and c.has(r"includ|present"):
        if any(i["cur"] is None for i in info.values()):
            return
        absent = [b for b, i in info.items() if i["cur"][0] == 0]
        marked = [f"{b} ({i['code']})" for b, i in info.items() if _is(i["row"][incl], "oui")]
        if absent and len(absent) == len(info):
            lead = f"No. Although coverage.csv marks {' and '.join(marked)} as included in the unified file, " if marked \
                else "No. "
            c.R.answer(lead + "current.csv has 0 rows with ARROND " + " or ".join(info[b]["code"] for b in absent) + ".")
        elif not absent:
            c.R.answer("Yes. current.csv contains " + " and ".join(f"{n(i['cur'][0])} rows for {b} (ARROND {i['code']})"
                                                             for b, i in info.items()) + ".")
        else:
            return
        c.R.answer(f"The consolidated file holds {len(present)} borough codes ({', '.join(present)})"
                   + (f" and includes {', '.join(extra)} even though coverage.csv marks it as not included" if extra else "")
                   + ", so the old coverage table does not match this snapshot.")
        return
    if len(info) == 1:
        b, i = next(iter(info.items()))
        if i["file"] and _is(i["row"][incl], "non") and c.has(r"file|package"):
            f, rows = i["file"]
            c.R.answer(f"No. coverage.csv marks {b} (code {i['code']}) as not included in the unified file, with "
                       f"'{i['row'].iloc[-1].strip()}' as its last delivery, but this package does contain {f}, a separate "
                       f"{b} export with {n(rows)} records.")
            res = i["res"]
            if res and cov_res and res["last_modified"][:10] > cov_res["last_modified"][:10]:
                c.R.answer(f"The catalogue also lists the resource '{res['name']}' (created {res['created'][:10]}, last "
                           f"modified {res['last_modified'][:10]}), while the coverage table was last modified "
                           f"{cov_res['last_modified'][:10]}, so its flag means {b} is not in the consolidated file, not "
                           f"that no {b} file exists.")


def _codes(c: Ctx, cov, codec, namec, named) -> dict:
    """Facts comparing PDF and coverage codes; returns {borough: (pdf name, pdf code, page, coverage code, others)}."""
    out = {}
    pb = pdf_boroughs(c.sid("dictionary.pdf"))
    pmap = {name_key(nm): (nm, code, pg) for nm, code, pg in pb}
    diffs = []
    for _, r in cov.iterrows():
        hit = pmap.get(name_key(r[namec]))
        if hit and hit[1] != r[codec].strip():
            diffs.append((r[namec], r[codec].strip(), hit))
    dup = {}
    for nm, code, _ in pb:
        dup.setdefault(code, []).append(nm)
    for b in named:
        hit = pmap.get(name_key(b))
        cc = cov.loc[cov[namec] == b, codec].iloc[0].strip()
        if hit:
            t = c.ev("dictionary.pdf", f"page {hit[2]}, Unité géographique list", f"{hit[0]} ({hit[1]})")
            same = dup.get(hit[1], [])
            out[b] = (hit[0], hit[1], hit[2], cc, [x for x in same if x != hit[0]])
            c.R.fact(f"dictionary.pdf p.{hit[2]} lists '{hit[0]} ({hit[1]})' [{t}]; coverage.csv gives {b} code {cc}. "
                     + ("They agree." if hit[1] == cc else "They disagree.")
                     + (f" In the PDF, code {hit[1]} is also given to {', '.join(x for x in same if x != hit[0])}."
                        if len(same) > 1 else ""))
    if diffs:
        c.R.fact("All PDF-versus-coverage code disagreements: " + "; ".join(
            f"{a}: coverage {cc}, PDF {h[1]}" for a, cc, h in diffs) + ".")
    c.R.note("With conflicting documents, verify the code against the data files (ARROND values with ARROND_NOM) before "
             "joining by borough number, rather than trusting either document alone.")
    return out


def h_scope(c: Ctx) -> bool:
    if not c.has(r"every tree|garden|private|all (the )?trees|entire|whole city|complete inventory|backyard"):
        return False
    found = {}
    if c.sid("catalogue.json") and (c.listed("catalogue.json") or not c.listed("dictionary.pdf")):
        notes = catalogue(c.sid("catalogue.json")).get("notes", "")
        found["muni"] = bool(re.search(r"appartenant à la municipalit", notes, re.I))
        found["parks"] = bool(re.search(r"arbres de parcs ne sont pas indiqu", notes, re.I))
        found["terr"] = len(catalogue(c.sid("catalogue.json")).get("territoire") or [])
        cat = catalogue(c.sid("catalogue.json"))
        t = c.ev("catalogue.json", "result.notes", cat["notes"][:85])
        c.R.fact(f"catalogue.json notes: \"{cat['notes']}\" (trees owned by the municipality, the public domain: street and "
                 f"off-street trees in parks and public places; locations may be imprecise; in some boroughs park trees "
                 f"are not shown) [{t}].")
        if found["parks"]:
            c.ev("catalogue.json", "result.notes, last sentence",
                 "dans certains arrondissements, les arbres de parcs ne sont pas indiqués")
        terr = cat.get("territoire") or []
        if terr:
            t = c.ev("catalogue.json", "result.territoire", f"{len(terr)} borough codes")
            c.R.fact(f"catalogue.json territoire lists {len(terr)} borough codes ({', '.join(terr)}), not every borough [{t}].")
    if c.sid("dictionary.pdf"):
        p = c.sid("dictionary.pdf")
        for pat, gloss in ((r"Description \*?.*?publiques\)\.", "municipally owned trees, street and off-street (parks, public squares)"),
                           (r"Territoire concern[ée][^\n]*", "Montréal boroughs managed in the GDV system"),
                           (r"Pour certains arrondissements[^.]*\.", "for some boroughs, street trees are not present")):
            f = pdf_find(p, pat)
            if f:
                found[pat[:5]] = True
                t = c.ev("dictionary.pdf", f"page {f[0]}, Métadonnées", f[1][:85])
                c.R.fact(f"dictionary.pdf p.{f[0]}: \"{f[1]}\" ({gloss}) [{t}].")
        f = pdf_find(p, r"Propri[ée]t[ée]\s*:.*?Priv[ée]")
        if f:
            t = c.ev("dictionary.pdf", f"page {f[0]}, field Propriété", f[1][:85])
            c.R.note(f'dictionary.pdf p.{f[0]}: "{f[1]}" [{t}] (an owner field with Ville / Copropriété / Privé values '
                     "exists, but the dataset description limits the collection to municipal public-domain trees).")
    c.R.note("So it is not an inventory of every tree in Montréal: private gardens and other non-municipal trees are outside "
             "its scope, and some boroughs or tree types are missing.")
    desc_pdf, street_pdf = found.get("Descr"), found.get("Pour ")
    if found.get("muni") or desc_pdf:
        src = " and ".join(x for x, ok in (("the catalogue", found.get("muni")), ("the data dictionary", desc_pdf)) if ok)
        c.R.answer(f"No. {src[0].upper() + src[1:]} describe{'s' if ' and ' not in src else ''} the data as trees owned by "
                   "the municipality (the public domain): street trees and off-street trees in parks and public places, "
                   "so trees in people's private gardens are outside its scope.")
        gaps = []
        if found.get("terr"):
            gaps.append(f"the catalogue's territory lists only {found['terr']} borough codes")
        if found.get("parks"):
            gaps.append("the catalogue notes that park trees are not shown in some boroughs")
        if street_pdf:
            gaps.append("the dictionary notes that street trees are absent for some boroughs")
        if gaps:
            c.R.answer("It is not complete even for public trees: " + ", ".join(gaps[:-1])
                       + (" and " if len(gaps) > 1 else "") + gaps[-1] + ".")
    return True


def h_dhp_meaning(c: Ctx) -> bool:
    if not (c.has(r"\bdhp\b") and c.has(r"height|1[.,]4|mean|stand for|definition|what is")):
        return False
    d = define(c, "DHP", "DHP")
    if d:
        c.R.fact(d + ". In English: diameter of the trunk at breast height (Diamètre à Hauteur de Poitrine), measured "
                 "1.4 m above the highest ground level.")
    if c.sid("dictionary.pdf"):
        text, _ = pdf_text(c.sid("dictionary.pdf"))
        fields = re.findall(r"(?m)^\s*([A-Z][\w’é]{1,20})\s*:\s", text)
        hgt = [f for f in fields if re.search(r"haut|height", f, re.I)]
        c.R.fact("So DHP is a trunk diameter, not the tree's height; 1.4 m is only the height on the trunk where the "
                 f"diameter is taken. " + ("No field in the dictionary records tree height." if not hgt
                                           else f"Height-like fields: {', '.join(hgt)}."))
        h = _height(d)
        if d and h and re.search(r"Diam", d) and c.has(r"height"):
            c.R.answer(f"No. DHP is the diameter of the trunk at breast height (Diamètre à Hauteur de Poitrine), not the "
                       f"tree's height: the dictionary defines it as the trunk diameter measured {h} above the highest "
                       f"ground level, so {h} is only the point on the trunk where the diameter is taken.")
            if not hgt:
                c.R.answer("No field in the dictionary records the height of the tree.")
    return True
