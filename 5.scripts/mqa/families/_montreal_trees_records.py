"""Montréal trees: record-level calculators on the CSV snapshots (DHP values, encoding, INV_TYPE split,
coordinates, key uniqueness, species labels, date fields). Each handler returns True when it fired."""
from __future__ import annotations

import re

import numpy as np

from ..core import fmt
from ._montreal_trees_data import Ctx, blank, cat_field, col, dhp_col, encoding_info, num, path_of, pdf_field, type_col


def n(x) -> str:
    return f"{int(x):,}"


def and_list(items) -> str:
    """['a', 'b', 'c'] -> 'a, b and c'."""
    items = list(items)
    return ", ".join(items[:-1]) + " and " + items[-1] if len(items) > 1 else "".join(items)


def zero_split(zero: int, neg: int) -> str:
    return "all equal to 0" if not neg else "all negative" if not zero else f"{n(zero)} equal to 0, {n(neg)} negative"


def define(c: Ctx, pdf_name: str, cat_name: str | None = None, label: str | None = None) -> str | None:
    """'Dictionary p.N: Field = "..." [tag]' from dictionary.pdf (preferred) or the catalogue field list."""
    label = label or pdf_name
    use_cat = cat_name and c.listed("catalogue.json") and not c.listed("dictionary.pdf")
    if not use_cat and c.sid("dictionary.pdf"):
        d = pdf_field(c.sid("dictionary.pdf"), pdf_name)
        if d:
            t = c.ev("dictionary.pdf", f"page {d[0]}, Dictionnaire des données, field {label}", f"{label}: {d[1][:80]}")
            return f'dictionary.pdf p.{d[0]}: {label} = "{d[1]}" [{t}]'
    if cat_name and c.sid("catalogue.json"):
        d = cat_field(c.sid("catalogue.json"), cat_name)
        if d:
            t = c.ev("catalogue.json", f"result.methodologie, field `{cat_name}`", f"{cat_name}: {d[:80]}")
            return f'catalogue.json methodologie: {cat_name} = "{d}" [{t}]'
    return None


# ---------- DHP values ----------

def dhp_profile(df) -> dict:
    dc = dhp_col(df)
    v, b = num(df[dc]), blank(df[dc])
    return {"col": dc, "rows": len(df), "blank": int(b.sum()), "zero": int((v == 0).sum()), "neg": int((v < 0).sum()),
            "pos": int((v > 0).sum()), "nonnum": int((v.isna() & ~b).sum()), "min": v.min(), "max": v.max()}


def shifted_rows(df) -> int:
    """Rows where a decimal-comma DHP was split by the comma: the next field holds a bare 1-2 digit integer."""
    dc = dhp_col(df)
    nxt = df.columns[list(df.columns).index(dc) + 1]
    return int(df[nxt].str.fullmatch(r"\d{1,2}").sum()) if re.search(r"date", nxt, re.I) else 0


def h_dhp_values(c: Ctx) -> bool:
    if not (c.has(r"dhp|diamet") and c.has(r"blank|zero|at or below|negative|positive|missing|<= ?0|null|empty")):
        return False
    for name in c.data_files():
        p = dhp_profile(c.df(name))
        t = c.ev(name, f"column {p['col']}, all {n(p['rows'])} data rows",
                 f"{p['col']}: {n(p['blank'])} blank, {n(p['zero'])} zero, {n(p['neg'])} negative")
        c.R.fact(f"{name}: {n(p['rows'])} data rows. {p['col']} blank (empty after trimming): {n(p['blank'])}; "
                 f"present values equal to zero: {n(p['zero'])}; negative: {n(p['neg'])}; so at or below zero: "
                 f"{n(p['zero'] + p['neg'])}; positive: {n(p['pos'])}; non-numeric: {n(p['nonnum'])} "
                 f"(min {p['min']:g}, max {p['max']:g}) [{t}].")
        if c.has(r"positive|every row") and p["blank"] == 0:
            c.R.fact(f"Verdict for {name}: no blank {p['col']}, but {n(p['zero'])} rows hold 0, so not every row has a "
                     "positive diameter measurement; 'not blank' is not the same as 'positive'." if p["zero"] + p["neg"]
                     else f"Verdict for {name}: every {p['col']} value is present and positive.")
        if c.has(r"bucket|separate|keep them"):
            c.R.fact(f"Kept separate for {name}: blank {n(p['blank'])} versus at-or-below-zero {n(p['zero'] + p['neg'])}"
                     f" (combined bucket would be {n(p['blank'] + p['zero'] + p['neg'])}).")
        s = shifted_rows(c.df(name))
        if s:
            c.R.note(f"{name}: {s} rows look shifted one column to the right (the field after {p['col']} holds a bare "
                     f"integer such as 5 while the next date field holds the measurement date), consistent with an "
                     f"unquoted decimal-comma DHP like '4,5' split in two; their {p['col']} keeps only the integer part.")
    d = None
    if c.has(r"dead|mortal|died"):
        d = define(c, "DHP", "DHP")
        c.R.note("A DHP of 0 is a recorded diameter value, not a status. " + (d + ". " if d else "")
                 + "The dictionary defines no dead/alive status and the listed file has no status column ("
                 + ", ".join(c.df(c.data_files()[0]).columns) + "), so zero-DHP rows do not count dead trees."
                 if c.data_files() else "")
    if len(c.data_files()) == 1:
        _answer_dhp_values(c, c.data_files()[0], d)
    return True


def _height(d: str | None) -> str | None:
    """'1,4 m' in a DHP definition -> '1.4 m'."""
    m = re.search(r"(\d+(?:[.,]\d+)?)\s*m\b", d or "")
    return m.group(1).replace(",", ".") + " m" if m else None


def _answer_dhp_values(c: Ctx, name: str, d: str | None) -> None:
    df = c.df(name)
    p = dhp_profile(df)
    col_, le0 = p["col"], p["zero"] + p["neg"]
    split = zero_split(p["zero"], p["neg"])
    status = [cn for cn in df.columns if re.search(r"etat|état|status|statut|mort|dead", cn, re.I)]
    if c.has(r"dead|mortal|died"):
        h = _height(d)
        if not h or status:
            return
        c.R.answer(f"{n(le0)} of the {n(p['rows'])} measurement rows in {name} have a {col_} value at or below zero "
                   f"({split}).")
        c.R.answer(f"No, that does not tell us how many trees were dead: the dictionary defines DHP only as the trunk "
                   f"diameter measured at breast height ({h} above the ground), and the file has no status or mortality "
                   f"field (its columns are {', '.join(df.columns)}), so a zero is a recorded diameter value, not a "
                   "death record.")
    elif c.has(r"positive|every row") and p["blank"] == 0:
        if le0:
            c.R.answer(f"No. {name} has no blank {col_} values in its {n(p['rows'])} records, but {n(le0)} rows record a "
                       f"{col_} at or below zero ({split}), so only {n(p['pos'])} rows have a positive diameter "
                       "measurement; a non-blank value is not necessarily a positive one.")
        else:
            c.R.answer(f"Yes. All {n(p['rows'])} {col_} values in {name} are present and greater than zero.")
    else:
        c.R.answer(f"{name} has {n(p['blank'])} blank {col_} values out of {n(p['rows'])} records, and {n(le0)} present "
                   f"values are at or below zero ({split}).")
        if c.has(r"bucket|separate|keep them"):
            c.R.answer(f"Kept separate, that is {n(p['blank'])} missing measurements versus {n(le0)} recorded zero or "
                       f"negative diameters, not one bucket of {n(p['blank'] + le0)}.")


# ---------- encoding and decimal comma ----------

def h_encoding(c: Ctx) -> bool:
    if not c.has(r"utf-?8|decod|encoding|accent|\d+,\d\d"):
        return False
    for name in c.data_files():
        sid, df = c.sid(name), c.df(name)
        enc, off = encoding_info(sid)
        if off is None:
            c.R.fact(f"{name} decodes cleanly as UTF-8.")
        else:
            raw = path_of(sid).read_bytes()
            line = raw[:off].count(b"\n") + 1
            ctx_bytes = raw[max(0, off - 15):off + 10]
            t = c.ev(name, f"byte offset {off} (file line {line})", f"byte 0x{raw[off]:02X} invalid in UTF-8; cp1252 '{bytes([raw[off]]).decode('cp1252')}'")
            accents = sorted({v for cn in df.columns for v in df[cn].head(300) if re.search(r"[^\x00-\x7f]", v)})[:4]
            c.R.fact(f"{name} is not valid UTF-8: first bad byte 0x{raw[off]:02X} at byte {off} (line {line}, "
                     f"text '{ctx_bytes.decode('cp1252', 'replace')}'). Decoded as Windows-1252 (cp1252) it reads "
                     f"'{bytes([raw[off]]).decode('cp1252')}' and every row parses; accented values then read correctly, "
                     f"e.g. {', '.join(repr(a) for a in accents)} [{t}].")
        comma_cols = [cn for cn in df.columns if df[cn].str.fullmatch(r"-?\d+,\d+").mean() > 0.5]
        if comma_cols:
            dc = dhp_col(df)
            first = df[dc].iloc[0] if dc else None
            p = dhp_profile(df) if dc else None
            t = c.ev(name, f"column {dc}, first data row (row 2 of the file)", f"{dc} = '{first}'") if dc else None
            c.R.fact(f"{name} writes decimals with a comma (French format) in columns {', '.join(comma_cols)}. "
                     + (f"The first {dc} value '{first}' means {fmt(float(first.replace(',', '.')), 2)} "
                        f"(comma = decimal separator), not {float(first.replace(',', '')):,.0f}: read the field as text and replace the comma with a "
                        f"dot (or pandas decimal=','). Parsed this way, {dc} ranges from {p['min']:g} to {p['max']:g} "
                        f"across {n(p['rows'])} rows, so the thousands reading would be far outside the data [{t}]."
                        if dc else ""))
            c.R.note(f"Read {name} with encoding='cp1252' (not UTF-8, which loses accents to replacement characters) "
                     "and decimal=',' or a comma-to-dot replacement on numeric text; keep identifiers such as "
                     f"{df.columns[1]} ('{df.iloc[0, 1]}') as strings so leading zeros survive."
                     if off is not None else f"Parse comma decimals in {name} by replacing ',' with '.'.")
            if off is not None and dc and re.fullmatch(r"-?\d+,\d+", first.strip()) and len(c.data_files()) == 1:
                ch = bytes([raw[off]]).decode("cp1252")
                val = float(first.strip().replace(",", "."))
                acc = next((a for a in accents if ch in a), accents[0] if accents else None)
                c.R.answer(f"Decode {name} as Windows-1252 (cp1252) instead of UTF-8: its first invalid UTF-8 byte is "
                           f"0x{raw[off]:02X} at byte {off} (line {line}), which cp1252 reads as '{ch}', so accented text"
                           + (f" such as '{acc}'" if acc else "") + " is kept intact.")
                c.R.answer(f"The comma is a decimal separator, so the first {dc} value '{first.strip()}' is "
                           f"{fmt(val, 2)}, not {float(first.strip().replace(',', '')):,.0f}; read the field as text and "
                           f"replace the comma with a dot (or use decimal=','), which gives {dc} values from "
                           f"{p['min']:g} to {p['max']:g}.")
                c.R.answer(f"Keep identifiers such as {df.columns[1]} ('{df.iloc[0, 1]}') as strings so leading zeros "
                           "are not lost.")
    d = define(c, "DHP", "DHP")
    if d and c.has(r"dhp|\d+,\d\d"):
        c.R.note(d + " The dictionary gives the measurement height but not the unit or a decimal format.")
    return True


# ---------- INV_TYPE / Invent split ----------

def h_inv_split(c: Ctx) -> bool:
    hr = c.has(r"\bh\b") and c.has(r"\br\b")
    if not (hr or c.has(r"street.{0,25}off.?street|street trees|off-street")
            or c.has(r"inv_type|\binvent\b") and c.has(r"split|breakdown")):
        return False
    d = define(c, "Invent", "INV_TYPE", "Invent / INV_TYPE")
    if d:
        c.R.fact(d + " (H = hors rue, off-street trees in parks and public places; R = arbre de rue, street tree). "
                 "It is an inventory-type code, not a height class." if hr or c.has(r"height") else d + ".")
    hr_ok = bool(d and re.search(r"H pour Hors rue", d, re.I) and re.search(r"R pour arbre de Rue", d, re.I))
    if hr and hr_ok:
        c.R.answer("H and R are the inventory-type code, not a height category: in the dictionary, H means hors rue "
                   "(an off-street tree, in parks and public places) and R means arbre de rue (a street tree).")
    for name in c.data_files():
        df = c.df(name)
        tc = type_col(df)
        if not tc:
            continue
        vc = df[tc].str.strip().value_counts()
        b = int(vc.get("", 0))
        if b == len(df) and len(c.data_files()) == 1 and not hr:
            rue = col(df, r"Rue")
            parc = int(df[rue].str.strip().str.upper().str.startswith("PARC").sum()) if rue else 0
            c.R.answer(f"No. {tc} is blank in all {n(len(df))} {name} records, so counting it gives no street (R) versus "
                       f"off-street (H) split for this file" + (", even though the dictionary defines it as the "
                                                               "inventory type (H = hors rue, R = arbre de rue)."
                                                               if hr_ok else "."))
            if rue and parc:
                c.ev(name, f"column {rue}, values starting with PARC",
                     f"{n(parc)} of {n((~blank(df[rue])).sum())} filled {rue} values name a park")
                c.R.answer(f"The street addresses are not a substitute: {n(parc)} of the {n((~blank(df[rue])).sum())} "
                           f"filled {rue} values name a park ('PARC ...'), so a street name does not prove a street tree.")
        if b == len(df):
            t = c.ev(name, f"column {tc}, all {n(len(df))} data rows", f"{tc} blank in every row")
            c.R.fact(f"{name}: {tc} is blank in all {n(len(df))} data rows, so a street versus off-street split by "
                     f"{tc} is not possible from this file (0 R, 0 H) [{t}].")
            rue = col(df, r"Rue")
            if rue:
                parc = int(df[rue].str.strip().str.upper().str.startswith("PARC").sum())
                c.R.note(f"{name}: the {rue} column is filled in {n((~blank(df[rue])).sum())} rows, but {n(parc)} of those "
                         f"name a park (value starts with 'PARC'), so a street name is not proof of a street tree; any "
                         f"split from {rue} would be an unofficial proxy, not the {tc} classification.")
            continue
        r_, h_ = int(vc.get("R", 0)), int(vc.get("H", 0))
        t = c.ev(name, f"column {tc}, value counts over {n(len(df))} data rows", f"R {n(r_)}, H {n(h_)}")
        c.R.fact(f"{name}: {tc} = R (street trees) {n(r_)} records; {tc} = H (off-street) {n(h_)} records"
                 + (f"; blank {n(b)}" if b else "") + f"; total {n(len(df))} records in this snapshot [{t}].")
        other = len(df) - r_ - h_ - b
        if hr and hr_ok:
            c.R.answer(f"{name} has {n(r_)} R (street) and {n(h_)} H (off-street) records"
                       + (f", plus {n(b)} with no type" if b else "") + ".")
        elif not hr and len(c.data_files()) == 1 and not other:
            c.R.answer(f"In this {name} snapshot, {n(r_)} records are street trees ({tc} R) and {n(h_)} are off-street "
                       f"trees ({tc} H)" + (f", with {n(b)} records of blank type" if b else "")
                       + f", for a total of {n(len(df))} records; these are counts of records in the supplied file, not a "
                       "census of trees on the ground.")
        park, rue = col(df, r"NOM_PARC", r"Nom_parc"), col(df, r"Rue")
        if hr and park and rue:
            h, r = df[tc] == "H", df[tc] == "R"
            if hr_ok and (r & ~blank(df[rue])).sum() == r.sum() and (h & ~blank(df[park])).sum() == h.sum() \
                    and not (h & ~blank(df[rue])).any() and not (r & ~blank(df[park])).any():
                c.ev(name, f"columns {tc}, {rue}, {park}", f"all {n(r.sum())} R rows have {rue}; all {n(h.sum())} H rows have {park}")
                c.R.answer(f"In {name}, every R row has a street name and every H row a park name, which confirms the "
                           "street versus off-street meaning.")
            c.R.fact(f"{name} cross-check: {rue} is filled for {n((r & ~blank(df[rue])).sum())} of {n(r.sum())} R rows and "
                     f"{n((h & ~blank(df[rue])).sum())} H rows; {park} is filled for {n((h & ~blank(df[park])).sum())} H rows "
                     f"and {n((r & ~blank(df[park])).sum())} R rows, consistent with R = street, H = parks/off-street.")
    if c.has(r"snapshot|claim"):
        c.R.note("These are counts of records in the supplied snapshot, not a census of trees on the ground.")
    return True


# ---------- coordinates ----------

PAIRS = (("Latitude", "Longitude"), ("Coord_X", "Coord_Y"), ("Coord X", "Coord Y"), ("X", "Y"))


def h_coords(c: Ctx) -> bool:
    if not c.has(r"latitude|longitude|coord_?x|coord_?y|projected|coordinat|\bmap\b|nearest|bus stop"):
        return False
    for f in ("Coord_X", "Longitude", "Latitude"):
        d = define(c, f, f)
        if d:
            c.R.fact(d + ".")
    p = pdf_field(c.sid("dictionary.pdf"), "Coord_X") if c.sid("dictionary.pdf") else None
    from ._montreal_trees_data import pdf_find
    proj = pdf_find(c.sid("dictionary.pdf"), r"Projection\s*:[^\n]*") if p else None
    if proj:
        t = c.ev("dictionary.pdf", f"page {proj[0]}, fields Coord_X and Coord_Y, Projection", proj[1][:85])
        c.R.fact(f"dictionary.pdf p.{proj[0]}: Coord_X and Coord_Y each carry '{proj[1]}', i.e. projected x/y "
                 f"(easting/northing in metres) in NAD83 MTM zone 8, not longitude/latitude; longitude and latitude are "
                 f"separate WGS 84 fields [{t}].")
    counts = {}
    for name in c.data_files():
        df = c.df(name)
        parts = []
        for a, b in PAIRS:
            if a in df.columns and b in df.columns:
                k = int((~blank(df[a]) & ~blank(df[b])).sum())
                counts.setdefault(name, {})[a] = k
                parts.append(f"complete {a}/{b} pairs {n(k)}")
        if not parts:
            continue
        t = c.ev(name, "columns " + ", ".join(f"{a}/{b}" for a, b in PAIRS if a in df.columns),
                 "; ".join(parts)[:88])
        c.R.fact(f"{name}: {n(len(df))} data rows; " + "; ".join(parts) + f" [{t}].")
        if "Coord X" in df.columns and "Coord_X" in df.columns and (df["Coord X"] == df["Coord_X"]).all():
            c.R.note(f"{name} carries the projected pair twice ('Coord X'/'Coord Y' and 'Coord_X'/'Coord_Y'); the two "
                     "copies are identical, written with a decimal comma.")
        xc = "Coord_X" if "Coord_X" in df.columns else None
        if xc and (~blank(df[xc])).any():
            x, y = num(df["Coord_X"]).dropna(), num(df["Coord_Y"]).dropna()
            import pyproj
            lon, lat = pyproj.Transformer.from_crs(32188, 4326, always_xy=True).transform(np.median(x), np.median(y))
            c.R.fact(f"{name}: Coord_X {x.min():,.2f} to {x.max():,.2f}, Coord_Y {y.min():,.2f} to {y.max():,.2f} "
                     f"(metre-scale MTM values, not degrees). Reprojected from NAD83 / MTM zone 8 (EPSG:32188) to WGS 84,"
                     f" the median point is latitude {lat:.5f}, longitude {lon:.5f}, so the projected pairs can be "
                     "mapped after reprojection.")
    if c.has(r"nearest|bus stop"):
        from ._montreal_trees_data import cat_resource
        cr = cat_resource(c.sid("catalogue.json"), r"Montr[ée]al-Nord") if c.sid("catalogue.json") else None
        if cr and c.listed("north.csv"):
            desc = re.sub(r"\s+", " ", cr[1].get("description", "")).strip()
            t = c.ev("catalogue.json", f"result.resources[{cr[0]}].description", desc[-85:])
            c.R.fact(f"catalogue.json, resource '{cr[1]['name']}': \"{desc}\" (geographic positioning, XY or lat/long, "
                     f"is not available) [{t}].")
        c.R.note("No bus-stop locations are among the listed sources, and without tree coordinates a nearest-stop "
                 "assignment cannot be computed from these files; street names and civic numbers would need an "
                 "external geocoder, which is outside the supplied package.")
    _answer_coords(c, proj, counts)
    return True


def _answer_coords(c: Ctx, proj, counts: dict) -> None:
    zone = re.search(r"Zone\s*(\d+)", proj[1], re.I) if proj else None
    datum = re.search(r"NAD\s?83", proj[1]) if proj else None
    lon = define(c, "Longitude", "Longitude") or ""
    wgs = "WGS 84" if re.search(r"WGS\s?84", lon) else None
    files = c.data_files()
    if not files:
        if zone and datum and wgs and c.has(r"longitude|latitude"):
            c.R.answer(f"No. The dictionary defines Coord_X and Coord_Y as the x and y of the location's centre point in "
                       f"the Québec MTM zone {zone.group(1)} projection (NAD83), which are projected coordinates in "
                       f"metres, while longitude and latitude are separate fields in {wgs}.")
            c.R.answer("Treat Coord_X/Coord_Y as MTM eastings and northings and reproject them, or use the Longitude and "
                       "Latitude fields, before mapping.")
        return
    if len(files) != 1 or files[0] not in counts:
        return
    name, k = files[0], counts[files[0]]
    rows = len(c.df(name))
    if c.has(r"nearest|bus stop"):
        if any(k.values()):
            return
        cols = " and ".join(f"{a}/{b}" for a, b in PAIRS if a in k)
        cr = None
        if c.sid("catalogue.json"):
            from ._montreal_trees_data import cat_resource
            cr = cat_resource(c.sid("catalogue.json"), r"Montr[ée]al-Nord") if name == "north.csv" else None
        ok = cr and re.search(r"n'est pas disponible|not available", cr[1].get("description", ""), re.I)
        c.R.answer(f"No. {name} supplies no usable coordinates: its {cols} fields are blank in all {n(rows)} records"
                   + (" and it has no latitude/longitude fields" if "Latitude" not in k else "")
                   + (", and the catalogue states that geographic positioning (XY or lat/long) is not available for "
                      "this borough file." if ok else "."))
        c.R.answer("None of the listed sources contains bus-stop locations either, so a nearest-stop assignment cannot be "
                   "computed from these files.")
        return
    if "Latitude" in k and "Coord_X" in k:
        xy, ll = k["Coord_X"], k["Latitude"]
        c.R.answer(f"{'Yes' if xy else 'No'}, projected coordinates are {'still' if xy else 'not'} available: {name} has "
                   f"{n(ll)} rows with complete Latitude/Longitude pairs and {n(xy)} of {n(rows)} rows with complete "
                   "Coord_X/Coord_Y pairs.")
        if xy and zone and datum:
            comma = c.df(name)["Coord_X"].str.fullmatch(r"-?\d+,\d+").any()
            c.R.answer(f"The Coord_X/Coord_Y values are NAD83 MTM zone {zone.group(1)} projected coordinates"
                       + (" written with a decimal comma" if comma else "")
                       + ", so " + ("parse the comma and " if comma else "")
                       + f"reproject them (NAD83 / MTM zone {zone.group(1)} = EPSG:{32180 + int(zone.group(1))}) "
                       "to WGS 84 before mapping.")
