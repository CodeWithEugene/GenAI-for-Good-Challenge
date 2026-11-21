"""Liverpool tree preservation orders (Train family): zones, groups, trees, order register, GeoPackage.

Routes by question wording: geometry area / length / distance / trees within a zone (EPSG:27700),
reference-set comparison and duplicate checks between any two files, order dates and day intervals,
attribute lookups for any reference, counts by field, and an overview fallback.
"""
import itertools
import re

from ..core import Question, Retrieval, Sources, fmt, has, norm
from . import _liverpool_tpo_data as D

WORDNUM = {"zero": 0, "one": 1, "two": 2, "three": 3, "four": 4, "five": 5, "six": 6}
DATE_WORDS = {"made": r"\bmade\b", "confirmed": r"confirm", "entry": r"\bentry|entered", "start": r"\bstart(?!ing day)",
              "end": r"\bend[- _]?date|\bended|\bexpir", "felled": r"fell"}
SKIP_COLS = {"wkt", "wkt_geom", "geometry", "document-url", "documentation-url", "document_url", "documentation_url"}


def match(q: Question) -> bool:
    S = Sources(q.source_ids)
    return any(S.has(f) for f in D.FILES)


def _decimals(text: str, default: int = 2) -> int:
    m = re.search(r"(\d+|\w+) decimal places?", text)
    if not m:
        return 0 if re.search(r"nearest (whole )?(hectare|square met|metre|m²|m2)", text) else default
    v = m.group(1)
    return int(v) if v.isdigit() else WORDNUM.get(v, default)


def _files_named(q: Question) -> list[str]:
    """Family files named in the question, in order of first mention."""
    t = norm(q.question)
    hits = []
    for f in D.FILES:
        m = re.search(re.escape(f.lower()) + "|" + D.ALIASES[f], t)
        if m:
            hits.append((m.start(), f))
    return [f for _, f in sorted(hits)]


def _row_loc(name: str, layer, ref: str, what: str = "") -> str:
    base = (f"properties.reference={ref}" if name.endswith(".geojson")
            else f"{layer}.reference={ref}" if layer else f"reference={ref}")
    return base + (f", {what}" if what else "")


class Ctx:
    def __init__(self, q, S, R):
        self.q, self.S, self.R, self.t = q, S, R, norm(q.question)
        self.sids = {f: D.family_sid(f, S) for f in D.FILES}
        self.sids = {f: s for f, s in self.sids.items() if s}
        self.refs = list(dict.fromkeys(re.findall(D.REF_RE, q.question)))
        self.named = [f for f in _files_named(q) if f in self.sids]

    def name(self, sid):
        return self.S.name(sid) if sid in self.S.ids else D.manifest()[sid]["Original_File"]

    def holders(self, ref, prefer=()):
        """(file, sid, rows) for files containing ref, preferred files first."""
        order = list(prefer) + [f for f in self.named if f not in prefer] + [f for f in D.FILES]
        out = []
        for f in dict.fromkeys(order):
            if f in self.sids:
                rows = D.find_rows(self.sids[f], ref)
                if len(rows):
                    out.append((f, self.sids[f], rows))
        return out


# ---------- geometry ----------

def do_geometry(c: Ctx) -> bool:
    nd = _decimals(c.t)
    want_len = has(c.q.question, r"perimeter|length|boundary length")
    want_area = has(c.q.question, r"\barea\b|hectare|\bha\b|square|m²|m2|acre|size") or not want_len
    done = False
    for ref in c.refs:
        prefer = c.named or ([D.ZONES_GJ, D.GROUPS_CSV] if "/" in ref or "." in ref else [D.ZONES_GJ])
        hs = [h for h in c.holders(ref, prefer) if D.geoms_bng(h[1])[0] is not None]
        if not hs:
            continue
        f, sid, rows = hs[0]
        layer = D.load(sid).attrs.get("layer")
        if len(rows) > 1:  # order number: every feature of the order
            gs, _ = D.geoms_bng(sid)
            sub = gs.loc[rows.index]
            ok = sub.dropna()
            tag = c.R.ev(sid, "properties.tree-preservation-order=" + ref if f.endswith(".geojson") else f"tree-preservation-order={ref}" if "tree-preservation-order" in rows
                         else _row_loc(f, layer, ref + ".*"), f"{len(rows)} features of {ref}")
            union = ok.union_all() if len(ok) else None
            c.R.fact(f"{ref} in {f}: {len(rows)} features ({', '.join(map(str, rows['reference'].head(12)))}); "
                     f"summed area in EPSG:27700 = {fmt(ok.area.sum(), 2)} m² = {fmt(ok.area.sum() / 1e4, nd)} ha; "
                     f"area of their union (overlaps counted once) = {fmt(union.area / 1e4 if union else 0, nd)} ha"
                     f"{'; ' + str(len(sub) - len(ok)) + ' features have no parsable geometry' if len(ok) < len(sub) else ''} [{tag}]")
            done = True
            continue
        idx = rows.index[0]
        if rows.iloc[0]["reference"] != ref:  # an order number matched its only feature
            c.R.fact(f"Order {ref} has a single feature in {f}: {rows.iloc[0]['reference']}.")
            ref = rows.iloc[0]["reference"]
        g = D.geom_report(sid, idx)
        if g["geom"] is None:
            raw = str(rows.iloc[0].get(D.WKT_COL.get(f, ""), ""))[:40]
            tag = c.R.ev(sid, _row_loc(f, layer, ref, D.WKT_COL.get(f, "geometry")), f"geometry not parsable: {raw}")
            c.R.fact(f"{ref} in {f}: the published geometry is not valid WKT (value '{raw}'), so no area or length "
                     f"can be calculated from this file without replacing the boundary [{tag}]")
            done = True
            continue
        parts = []
        if want_area:
            parts.append(f"area = {fmt(g['area'], 2)} m² = {fmt(g['area'] / 1e4, nd)} ha (unrounded {g['area'] / 1e4:.6f} ha)")
            if has(c.q.question, r"acre"):
                parts.append(f"= {fmt(g['area'] / 4046.8564224, nd)} acres")
            if has(c.q.question, r"km²|km2|square kilomet"):
                parts.append(f"= {fmt(g['area'] / 1e6, 4)} km²")
        if want_len:
            parts.append(f"boundary length (perimeter) = {fmt(g['length'], nd)} m")
        r0 = rows.iloc[0]
        label = f"{r0.get('tree-preservation-zone-type', '')} zone" if "tree-preservation-zone-type" in rows else g["type"]
        crs_txt = "projected from EPSG:4326 to EPSG:27700 British National Grid metres" if f.endswith(".geojson") \
            else "native EPSG:27700 British National Grid metres"
        tag = c.R.ev(sid, _row_loc(f, layer, ref), f"{ref} {g['type']}, area {fmt(g['area'] / 1e4, nd)} ha in EPSG:27700")
        c.R.fact(f"{ref} ({label}, order {r0.get('tree-preservation-order', D.order_of(ref)) or 'n/a'}, "
                 f"{r0.get('name', '')}) in {f}: published {g['type']} geometry, {crs_txt}; " + "; ".join(parts) + f" [{tag}]")
        if g["valid"]:
            c.R.fact(f"The published geometry of {ref} is valid as supplied (no repair or replacement was needed or applied).")
        else:
            mv = g.get("area_made_valid")
            c.R.fact(f"The published geometry of {ref} is NOT valid ({g['why']}); the figure above is the planar area of the "
                     f"boundary as published, without repair" + (f"; a repaired (buffer 0) version would measure "
                                                                  f"{fmt(mv / 1e4, nd)} ha, which is a replacement, not the published boundary" if mv is not None else "") + ".")
        done = True
    if done:
        c.R.note("Areas and lengths are planar measurements in British National Grid (EPSG:27700) metres; 1 ha = 10,000 m². "
                 "GeoJSON coordinates are WGS84 longitude/latitude, so they are projected to EPSG:27700 first (pyproj "
                 "default transformation; the CSV WKT and GeoPackage are already in EPSG:27700).")
    return done


def do_distance(c: Ctx) -> bool:
    pts = []
    for ref in c.refs[:2]:
        hs = [h for h in c.holders(ref) if D.geoms_bng(h[1])[0] is not None]
        if hs:
            f, sid, rows = hs[0]
            g = D.geoms_bng(sid)[0].loc[rows.index[0]]
            if g is not None:
                pts.append((ref, f, sid, g, D.load(sid).attrs.get("layer")))
    if len(pts) < 2:
        return False
    (r1, f1, s1, g1, l1), (r2, f2, s2, g2, l2) = pts
    t1 = c.R.ev(s1, _row_loc(f1, l1, r1), f"{r1} geometry")
    t2 = c.R.ev(s2, _row_loc(f2, l2, r2), f"{r2} geometry")
    c.R.fact(f"Straight-line (planar) distance between {r1} ({f1}) and {r2} ({f2}) in EPSG:27700 = "
             f"{fmt(g1.distance(g2), _decimals(c.t))} m (nearest edges; centroid-to-centroid "
             f"{fmt(g1.centroid.distance(g2.centroid), _decimals(c.t))} m) [{t1}] [{t2}]")
    c.R.note("This is a geometric straight-line distance, not a walking or road route.")
    return True


def do_within(c: Ctx) -> bool:
    zone = next(((r, h) for r in c.refs for h in c.holders(r, [D.ZONES_GJ, D.GROUPS_CSV])
                 if h[0] in (D.ZONES_GJ, D.GROUPS_CSV)), None)
    pts_file = next((f for f in c.named if f in (D.TREES_GJ, D.TREES_CSV, D.GPKG)),
                    next((f for f in (D.TREES_GJ, D.GPKG, D.TREES_CSV) if f in c.sids), None))
    if not zone or not pts_file:
        return False
    ref, (zf, zsid, rows) = zone
    poly = D.geoms_bng(zsid)[0].loc[rows.index[0]]
    if poly is None:
        return False
    psid = c.sids[pts_file]
    pts = D.geoms_bng(psid)[0].dropna()
    inside = D.load(psid).loc[pts[pts.within(poly)].index, "reference"].tolist()
    tz = c.R.ev(zsid, _row_loc(zf, D.load(zsid).attrs.get("layer"), ref), f"{ref} polygon")
    tp = c.R.ev(psid, D.ref_locator(pts_file, D.load(psid).attrs.get("layer")), f"{len(inside)} points inside {ref}")
    c.R.fact(f"{len(inside)} tree points of {pts_file} fall inside the published polygon {ref} ({zf}), tested in "
             f"EPSG:27700: {', '.join(map(str, inside[:20]))}{' ...' if len(inside) > 20 else ''} [{tz}] [{tp}]")
    return True


# ---------- references ----------

def do_references(c: Ctx) -> bool:
    files = c.named or [f for f in (D.TREES_CSV, D.GPKG) if f in c.sids]
    if not files:
        return False
    pairs = list(itertools.combinations(files, 2)) if len(files) >= 2 else []
    for f in files:
        sid = c.sids[f]
        chk = D.ref_check(sid)
        layer = D.load(sid).attrs.get("layer")
        dup = ", ".join(f"{k} (x{v})" for k, v in list(chk["dup_values"].items())[:10])
        tag = c.R.ev(sid, D.ref_locator(f, layer), f"{chk['rows']} rows, {chk['distinct']} distinct references, "
                     f"{len(chk['dup_values'])} duplicated")
        c.R.fact(f"{f}: {chk['rows']} rows, {chk['distinct']} distinct non-null reference values, "
                 f"{chk['nulls']} null references; duplicate reference values: "
                 f"{'none' if not dup else str(len(chk['dup_values'])) + ' values repeated: ' + dup} [{tag}]")
    for fa, fb in pairs:
        r = D.compare_refs(c.sids[fa], c.sids[fb])
        only = lambda xs: "none" if not xs else f"{len(xs)} ({', '.join(xs[:10])}{' ...' if len(xs) > 10 else ''})"
        verdict = ("The reference sets match exactly" if not r["only_a"] and not r["only_b"]
                   else "The reference sets differ")
        c.R.fact(f"{verdict}: {fa} vs {fb}: {r['common']} references in both; only in {fa}: {only(r['only_a'])}; "
                 f"only in {fb}: {only(r['only_b'])}.")
        if r["common"] == 0:
            oa, ob = D.orders_in(c.sids[fa]), D.orders_in(c.sids[fb])
            c.R.fact(f"The two files use different reference schemes (e.g. '{next(iter(r['a']['set']), '')}' vs "
                     f"'{next(iter(r['b']['set']), '')}'), so references cannot be joined directly. At order level "
                     f"(TPO numbers): {len(oa)} orders in {fa}, {len(ob)} in {fb}, {len(oa & ob)} in both, "
                     f"{len(oa - ob)} only in {fa} ({', '.join(sorted(oa - ob)[:8])}), {len(ob - oa)} only in {fb} "
                     f"({', '.join(sorted(ob - oa)[:8])}).")
    if len(files) == 2 and all(f in (D.TREES_CSV, D.GPKG) for f in files):
        c.R.note("Matching reference sets with no duplicates means a one-to-one join on reference is possible; it does "
                 "not by itself show that the other attributes or the geometry are identical.")
    return True


# ---------- dates ----------

def do_dates(c: Ctx) -> bool:
    asked = [k for k, p in DATE_WORDS.items() if re.search(p, c.t)]
    done = False
    for ref in c.refs:
        prefer = [D.REGISTER] if re.fullmatch(r"TPO\d+", ref) else []
        hs = c.holders(ref, (c.named or []) + prefer)
        if not hs:
            continue
        f, sid, rows = hs[0]
        if len(rows) > 1 and f != D.REGISTER:
            continue
        row = rows.iloc[0]
        cols = D.date_cols(rows)
        keymap = {k: next((col for col in cols if col.split("-")[0].split("_")[0] == k), None) for k in DATE_WORDS}
        want = [k for k in asked if keymap.get(k)] or [k for k in ("made", "confirmed") if keymap.get(k)] or \
            [k for k in DATE_WORDS if keymap.get(k)]
        vals = {k: D.parse_date(row[keymap[k]]) for k in want}
        layer = D.load(sid).attrs.get("layer")
        tag = c.R.ev(sid, _row_loc(f, layer, ref, " and ".join(keymap[k] for k in want)),
                     f"{ref}: " + ", ".join(f"{keymap[k]} {vals[k] or 'null'}" for k in want))
        c.R.fact(f"{ref} in {f}: " + "; ".join(f"{keymap[k]} = {D.long_date(vals[k])} ({row[keymap[k]] if vals[k] else 'empty'})"
                                                for k in want) + f" [{tag}]")
        known = [k for k in want if vals[k]]
        pair = re.search(r"between (?:the |its )?(\w+)(?: dates?)? and (?:the |its )?(\w+)", c.t)
        if pair:  # "days between entry and start": use the pair as worded
            ks = [next((k for k, p in DATE_WORDS.items() if re.search(p, w)), None) for w in pair.groups()]
            if all(k in known for k in ks) and ks[0] != ks[1]:
                known = ks
        if len(known) >= 2:
            known = sorted(known[:2], key=lambda k: vals[k])  # earlier date first
            a, b = vals[known[0]], vals[known[1]]
            days = (b - a).days
            incl = has(c.q.question, r"inclusive|including both|count(ing)? both")
            c.R.fact(f"Elapsed between {keymap[known[0]]} ({D.long_date(a)}) and {keymap[known[1]]} ({D.long_date(b)}): "
                     + (f"{days + 1} calendar days counting both the start and end day (inclusive)" if incl else
                        f"{days} calendar days, excluding the starting day (simple date difference)")
                     + f"; about {fmt(days / 7, 1)} weeks.")
        missing = [k for k in want if not vals[k]]
        if missing:
            c.R.fact(f"{ref}: {', '.join(keymap[k] for k in missing)} is empty (null) in {f}, so no date is recorded "
                     f"for it there; it must not be filled from another file or a live register.")
        done = True
    return done


# ---------- lookups, counts, overview ----------

def do_lookup(c: Ctx) -> bool:
    done = False
    for ref in c.refs[:3]:
        for f, sid, rows in c.holders(ref)[:4]:
            layer = D.load(sid).attrs.get("layer")
            if len(rows) > 3:
                tag = c.R.ev(sid, "properties.tree-preservation-order=" + ref if f.endswith(".geojson") else f"tree-preservation-order={ref}" if "tree-preservation-order" in rows
                             else _row_loc(f, layer, ref + ".*"), f"{len(rows)} records of {ref}")
                c.R.fact(f"{f}: {len(rows)} records belong to {ref}: {', '.join(map(str, rows['reference'].head(15)))}"
                         f"{' ...' if len(rows) > 15 else ''} [{tag}]")
            else:
                for _, r in rows.iterrows():
                    kv = "; ".join(f"{k} = {v}" for k, v in r.items()
                                   if k not in SKIP_COLS and str(v) not in ("nan", "None", ""))
                    tag = c.R.ev(sid, _row_loc(f, layer, str(r.get("reference", ref))), f"record {r.get('reference', ref)}")
                    c.R.fact(f"{f} record: {kv} [{tag}]")
            done = True
    return done


def do_counts(c: Ctx) -> bool:
    files = c.named or list(c.sids)
    for f in files[:3]:
        sid = c.sids[f]
        df = D.load(sid)
        layer = df.attrs.get("layer")
        line = f"{f}: {len(df)} records"
        for col in df.columns:
            toks = [w for w in re.split(r"[-_]", col) if w not in ("tree", "preservation")]
            if col not in SKIP_COLS and toks and all(w in c.t for w in toks) and df[col].nunique() <= 30:
                vc = df[col].fillna("(null)").value_counts()
                line += f"; by {col}: " + ", ".join(f"{k} {v}" for k, v in vc.items())
        tag = c.R.ev(sid, f"{layer}, all features" if layer else "all features" if f.endswith(".geojson")
                     else "all rows", line[:85])
        c.R.fact(line + f" [{tag}]")
    return True


def overview(c: Ctx) -> None:
    for f, sid in c.sids.items():
        df = D.load(sid)
        layer = df.attrs.get("layer")
        crs = "EPSG:27700 WKT" if f in D.WKT_COL else (str(df.crs) if hasattr(df, "crs") and df.crs else "none")
        ex = ", ".join(map(str, df["reference"].dropna().head(2)))
        tag = c.R.ev(sid, D.ref_locator(f, layer), f"{len(df)} records, e.g. {ex}")
        c.R.fact(f"{f}: {len(df)} records, geometry {crs}, reference examples {ex}; fields: "
                 f"{', '.join(x for x in df.columns if x not in SKIP_COLS)} [{tag}]")


def guide_notes(c: Ctx) -> None:
    gsid = c.S.sid(D.GUIDE) if c.S.has(D.GUIDE) else None
    if not gsid or "liverpool" not in c.S.text(D.GUIDE).lower():
        return
    lines = D.guide_lines(gsid)
    asks = {r"legal": r"legal|permission|consent|allowed|fell|prune|work on",
            r"identical|separate": r"same|identical|copy|copies|join|match|row-for-row|version"}
    for i, s in enumerate(lines, 1):
        if not re.search(r"separate|identical|legal|nulls", s, re.I) or re.search(r"rights", s, re.I):
            continue
        tag = next((c.R.ev(gsid, f"sentence {i}", s[:85]) for k, a in asks.items()
                    if re.search(k, s, re.I) and has(c.q.question, a)), None)
        c.R.note(f"SourceGuide: {s}" + (f" [{tag}]" if tag else ""))


def retrieve(q: Question, S: Sources, R: Retrieval) -> None:
    c = Ctx(q, S, R)
    t = c.t
    done = False
    if has(q.question, r"distance|how far|apart") and len(c.refs) >= 2:
        done |= do_distance(c)
    if has(q.question, r"\bwithin\b|inside|fall in|located in|contained") and has(q.question, r"tree|point"):
        done |= do_within(c)
    if not done and c.refs and has(q.question, r"\barea\b|hectare|\bha\b|square met|m²|m2|acre|perimeter|boundary length|\bsize\b"):
        done |= do_geometry(c)
    if re.search(r"duplicate|only in|only one file|present in|missing from|reference values|reference sets?|"
                 r"identifiers?.*(match|same)|join|compare|row-for-row", t) and not (done and not re.search(r"duplicate|join", t)):
        done |= do_references(c)
    if c.refs and re.search(r"date|made|confirm|elapsed|\bdays?\b|when", t):
        done |= do_dates(c)
    if re.search(r"how many|number of|\bcount", t) and not done:
        done |= do_counts(c)
    if c.refs and not done:
        done |= do_lookup(c)
    if not done:
        overview(c)
    if c.refs and not any(c.holders(r) for r in c.refs):
        R.fact(f"Reference(s) {', '.join(c.refs)} were not found in any supplied Liverpool TPO file.")
    guide_notes(c)
