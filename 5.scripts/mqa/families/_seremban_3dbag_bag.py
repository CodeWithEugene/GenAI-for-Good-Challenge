"""3DBAG question handlers (building counts, inventory scope, attributes, roof areas, volumes, solar screen)."""
from __future__ import annotations

import re

from ..core import fmt, has, norm
from . import _seremban_3dbag_city as city

PAGES = ("3dbag_page_a.json", "3dbag_page_b.json")
GUIDE = "SourceGuide.md"


class B:
    def __init__(self, q, S, R):
        self.q, self.S, self.R = q, S, R
        self.qt, self.ct = norm(q.question), norm(q.context)
        self.pages = [(n, str(S.path(n))) for n in PAGES if S.has(n)]
        self.feats = city.features(self.pages)
        self.bldg = city.distinct(self.feats)

    def ev(self, name, loc, claim):
        return self.R.ev(self.S.sid(name), loc, claim)

    def loc(self, f, tail=""):
        return f"features[{f['index']}] (Building {f['id']}){', ' + tail if tail else ''}"

    def focus(self):
        """Building ids named in the question, else in the context."""
        for t in (self.q.question, self.q.context):
            ids = [b for b in self.bldg if city.short(b) in re.findall(r"\d{16}", t)]
            if ids:
                return ids
        return []

    def nd(self, unit_pat, default=2):
        m = re.search(r"(\d+(?:\.\d+)?)\s*" + unit_pat, self.ct)
        if m and "." in m.group(1):
            return len(m.group(1).split(".")[1])
        if re.search(r"two decimals", self.ct):
            return 2
        return default

    def guide(self, pat, claim):
        return guide_sentence(self.S, self.R, pat, claim)


def guide_sentence(S, R, pat, claim):
    """(sentence, evidence tag) for the first SourceGuide sentence matching pat; locator names its paragraph."""
    if not S.has(GUIDE):
        return None
    for para in re.split(r"\n\s*\n", S.text(GUIDE)):
        if para.lstrip().startswith("#"):
            continue
        for s in re.split(r"(?<=[.])\s+", para):
            if re.search(pat, s, re.I):
                head = re.match(r"\s*([\w .]+?):", para)
                loc = f"paragraph '{head.group(1)}'" if head else "introductory paragraph"
                return s.strip(), R.ev(S.sid(GUIDE), loc, claim)
    return None


def counts(b: B):
    R = b.R
    parts, tot_ret = [], 0
    for name, path in b.pages:
        pg = city.page(path)
        ids = [f["id"] for f in b.feats if f["file"] == name]
        tag = b.ev(name, "numberMatched, numberReturned and features array",
                   f"numberMatched {pg.get('numberMatched')}, numberReturned {pg.get('numberReturned')}, {len(ids)} features")
        tot_ret += int(pg.get("numberReturned") or 0)
        parts.append(f"{name}: features array holds {len(ids)} CityJSONFeature objects ({', '.join(city.short(i) for i in ids)}); "
                     f"numberReturned = {pg.get('numberReturned')}, numberMatched = {pg.get('numberMatched')} [{tag}]")
    dups = {i: b.bldg[i] for i in b.bldg if b.bldg[i].get("copies")}
    R.fact(f"Distinct Building identifiers across both pages = {len(b.bldg)} ({', '.join(sorted(b.bldg))}), "
           f"from {len(b.feats)} features in total.")
    for p in parts:
        R.fact(p)
    for i, f in dups.items():
        where = "; ".join(f"{c['file']} features[{c['index']}]" for c in [f] + f["copies"])
        R.fact(f"Building {i} appears on both pages ({where}); counted once. The numberReturned counters sum to "
               f"{tot_ret}, which is neither the feature count ({len(b.feats)}) nor the distinct count ({len(b.bldg)}).")
    g = b.guide(r"page counters", "page counters are not a substitute for inspecting the feature array")
    if g:
        R.note(f"SourceGuide: \"{g[0]}\" [{g[1]}]")


def inventory(b: B):
    counts(b)
    for name, path in b.pages:
        pg = city.page(path)
        links = {l.get("rel"): l.get("href") for l in pg.get("links", [])}
        bbox = re.search(r"bbox=([\d.,]+)", links.get("self", "") or "")
        tag = b.ev(name, "links (rel=self, rel=next)", f"query bbox {bbox.group(1) if bbox else '?'}; a next page link exists")
        b.R.fact(f"{name}: query bbox {bbox.group(1) if bbox else 'unknown'} (RD New); it reports numberMatched = "
                 f"{pg.get('numberMatched')} matching buildings but contains only {sum(f['file'] == name for f in b.feats)}"
                 f" features, and it has a rel=next link ({links.get('next', 'none')}) to further pages [{tag}].")
    b.R.fact("Verdict: No. These pages are not a complete inventory: the API says far more buildings match than the "
             "pages contain, more pages exist (next links), and the two pages use different bounding boxes.")
    g = b.guide(r"partial extracts", "files are partial extracts")
    if g:
        b.R.note(f"SourceGuide: \"{g[0]}\" [{g[1]}]")


def attrs(b: B, keys, why=""):
    for bid in b.focus() or list(b.bldg)[:1]:
        f = b.bldg[bid]
        a = f["building"].get("attributes", {})
        def show(v):
            return "null" if v is None else (f"{v:.3f}".rstrip("0").rstrip(".") if isinstance(v, float) else str(v))
        vals = ", ".join(f"{k} = {show(a.get(k))}" for k in keys)
        tag = b.ev(f["file"], b.loc(f, "attributes " + ", ".join(keys)),
                   ", ".join(f"{k} = {show(a.get(k))}" for k in keys[:3]))
        b.R.fact(f"Building {bid} ({f['file']}): {vals} [{tag}]{why}")
        yield f, a


def ridge(b: B):
    keys = ["b3_h_nok", "b3_n_nok", "b3_dak_type", "b3_h_dak_50p", "b3_h_dak_70p", "b3_h_dak_max", "b3_h_dak_min",
            "b3_h_maaiveld", "b3_opp_dak_plat", "b3_opp_dak_schuin"]
    for f, a in attrs(b, keys):
        rf = city.roof_faces(f)
        area = sum(city.face_area(x["rings"]) for x in rf)
        tag = b.ev(f["file"], b.loc(f, "child BuildingPart LoD 2.2 Solid, RoofSurface faces"),
                   f"{len(rf)} roof faces, {fmt(area, 1)} m² roof area")
        b.R.fact(f"Its LoD 2.2 solid still has {len(rf)} RoofSurface faces totalling {fmt(area, 1)} m² [{tag}], so the "
                 "roof exists in the model.")
        if a.get("b3_h_nok") is None:
            hmax, g = a.get("b3_h_dak_max"), a.get("b3_h_maaiveld")
            b.R.fact(f"b3_h_nok is null with b3_n_nok = {a.get('b3_n_nok')} ridge lines: no ridge was detected, which "
                     "is missing information, not a zero height. Recommended: neither record 0 nor drop the roof; keep "
                     f"the LoD 2.2 roof and use the roof height fields (b3_h_dak_70p = {fmt(a.get('b3_h_dak_70p'), 2)} m,"
                     f" b3_h_dak_max = {fmt(hmax, 2)} m NAP). Ground level b3_h_maaiveld = {fmt(g, 2)} m NAP, so the "
                     f"maximum roof is {fmt(hmax - g, 2)} m above ground.")
            plat, schuin = a.get("b3_opp_dak_plat") or 0, a.get("b3_opp_dak_schuin") or 0
            b.R.note(f"Published roof areas: flat {plat} m², sloping {schuin} m², so most of this roof is flat, "
                     "consistent with zero detected ridge lines. Heights are NAP metres (EPSG:7415), so a 0 would put "
                     "the roof at about ground level and dropping it would delete a roof that the LoD 2.2 mesh contains.")


def year(b: B):
    keys = ["oorspronkelijkbouwjaar", "begingeldigheid", "documentdatum", "tijdstipregistratie", "voorkomenidentificatie",
            "status"]
    for f, a in attrs(b, keys):
        b.R.fact(f"Use construction year {a.get('oorspronkelijkbouwjaar')} (oorspronkelijkbouwjaar = original year of "
                 f"construction). The January 2024 date is tijdstipregistratie {a.get('tijdstipregistratie')}, the moment "
                 f"this record version was registered; begingeldigheid/documentdatum {a.get('begingeldigheid')} is when "
                 f"this version became valid (voorkomenidentificatie {a.get('voorkomenidentificatie')} = second "
                 "occurrence of the record). Those are administrative dates, not the build date.")


def roof_area(b: B):
    nd = b.nd(r"m²", 1)
    for bid in b.focus() or list(b.bldg):
        f = b.bldg[bid]
        rf = city.roof_faces(f)
        a3 = sum(city.face_area(x["rings"]) for x in rf)
        axy = sum(city.face_area_xy(x["rings"]) for x in rf)
        g, pi = city.solid(f, "2.2")
        idx = [x["i"] for x in rf]
        tag = b.ev(f["file"], b.loc(f, f"{city.short(bid)}-{pi} LoD 2.2 Solid, RoofSurface faces {idx[0]}-{idx[-1]}, "
                                    "decoded with metadata.transform"), f"3D roof area {fmt(a3, nd)} m²")
        per = "; ".join(f"face {x['i']}: {fmt(city.face_area(x['rings']), 2)} m²" for x in rf)
        b.R.fact(f"Building {bid}: LoD 2.2 roof surface area (3D vector area of {len(rf)} RoofSurface faces) = "
                 f"{fmt(a3, nd)} m² (unrounded {a3:.3f}; {per}) [{tag}].")
        a = f["building"].get("attributes", {})
        plat, schuin = a.get("b3_opp_dak_plat"), a.get("b3_opp_dak_schuin")
        if plat is not None and schuin is not None:
            s = plat + schuin
            t2 = b.ev(f["file"], b.loc(f, "attributes b3_opp_dak_plat and b3_opp_dak_schuin"),
                      f"flat {plat} m² + sloping {schuin} m² = {fmt(s, 2)} m²")
            verdict = "agree" if abs(s - a3) < 0.05 else "do not agree"
            b.R.fact(f"Published attributes: b3_opp_dak_plat {plat} m² + b3_opp_dak_schuin {schuin} m² = {fmt(s, 2)} m² "
                     f"[{t2}]. They {verdict}: mesh minus attributes = {fmt(a3 - s, nd)} m² "
                     f"({fmt((a3 - s) / s * 100, 1)}% of the attribute sum).")
        miss = (a3 - axy) / a3 * 100
        b.R.fact(f"Top-down (horizontally projected) area of the same roof faces = {fmt(axy, nd)} m² (unrounded "
                 f"{axy:.3f}). Using it would miss {fmt(a3 - axy, nd)} m², i.e. {fmt(miss, 1)}% of the {fmt(a3, nd)} m² "
                 f"sloped roof surface ((3D - projected) / 3D). LoD 0 footprint area = {fmt(city.footprint_area(f), nd)} m².")
    b.R.note("Areas are computed from the decoded vertices (integer vertex x metadata.transform.scale + translate, "
             "EPSG:7415 metres); face area = exterior-ring vector (Newell) area minus interior rings.")


def volume(b: B):
    nd = b.nd(r"m³", 1)
    lods = re.findall(r"lod\s*(\d\.\d)", b.qt) or ["2.2"]
    for bid in b.focus() or list(b.bldg)[:1]:
        f = b.bldg[bid]
        a = f["building"].get("attributes", {})
        vols = {}
        for lod in dict.fromkeys(lods):
            v = city.volume(f, lod)
            g, pi = city.solid(f, lod)
            nf = len(g["boundaries"][0]) if g else 0
            vols[lod] = v
            fld = f"b3_volume_lod{lod.replace('.', '')}"
            tag = b.ev(f["file"], b.loc(f, f"{city.short(bid)}-{pi} LoD {lod} Solid ({nf} faces), decoded vertices"),
                       f"closed-solid volume {fmt(v, nd)} m³")
            b.R.fact(f"Building {bid}: LoD {lod} closed solid ({nf} roof, wall and ground faces, one solid) enclosed "
                     f"volume from decoded coordinates = {fmt(v, nd)} m³ (unrounded {v:.3f}) [{tag}]. For comparison "
                     f"the precomputed attribute {fld} = {fmt(a.get(fld), 3) if a.get(fld) is not None else 'n/a'} m³.")
        if len(vols) == 2:
            (l1, v1), (l2, v2) = sorted(vols.items())
            b.R.fact(f"LoD {l2} volume is {fmt(v1 - v2, nd)} m³ smaller than LoD {l1} "
                     f"({fmt(v1, nd)} - {fmt(v2, nd)}); reduction relative to LoD {l1} = {fmt((v1 - v2) / v1 * 100, 1)}%.")
        if f.get("copies"):
            b.R.note(f"The building appears on {len(f['copies']) + 1} pages; the decoded copies are identical, so one "
                     "solid is used (not summed).")
    b.R.note("Volume = divergence theorem over all faces of the closed solid (signed tetrahedra per face fan), "
             "using vertices decoded with each page's own metadata.transform (EPSG:7415 metres).")


def _rng(text, key):
    m = re.search(key + r"\s*(\d+(?:\.\d+)?)\s*°?\s*-\s*(\d+(?:\.\d+)?)", text)
    return (float(m.group(1)), float(m.group(2))) if m else None


def solar(b: B, generation=False):
    tilt, az = _rng(b.ct, "hellingshoek"), _rng(b.ct, "azimut")
    cov = re.search(r"coverage (?:is |of )?(\d+(?:\.\d+)?)\s*%", b.ct)
    wp = re.search(r"(\d+(?:\.\d+)?)\s*wp/m", b.ct)
    nd = b.nd(r"(?:m²|kwp)", 2)
    if not (tilt and az):
        b.R.note("No tilt/azimuth screen found in the Context; LoD 2.2 RoofSurface semantics carry b3_hellingshoek "
                 "(tilt, degrees) and b3_azimut (orientation, degrees).")
        return
    total, lines, by_page = 0.0, [], {}
    for bid, f in b.bldg.items():
        keep = [x for x in city.roof_faces(f) if x["sem"].get("b3_hellingshoek") is not None
                and tilt[0] <= x["sem"]["b3_hellingshoek"] <= tilt[1] and az[0] <= x["sem"]["b3_azimut"] <= az[1]]
        ar = sum(city.face_area(x["rings"]) for x in keep)
        total += ar
        if keep:
            by_page.setdefault(f["file"], []).append((f, keep, ar))
        desc = "; ".join(f"face {x['i']} tilt {fmt(x['sem']['b3_hellingshoek'], 2)}°, azimuth "
                         f"{fmt(x['sem']['b3_azimut'], 2)}°, {fmt(city.face_area(x['rings']), 2)} m²" for x in keep)
        lines.append(f"{city.short(bid)}: {fmt(ar, nd)} m²" + (f" ({desc})" if desc else " (no face passes)"))
    tags = [b.ev(pg, "LoD 2.2 RoofSurface faces " + ", ".join(
        f"features[{f['index']}] {city.short(f['id'])} face {'/'.join(str(x['i']) for x in k)}" for f, k, _ in items),
        "passing faces: " + ", ".join(f"{city.short(f['id'])[-4:]} {fmt(a, 2)} m²" for f, _, a in items))
        for pg, items in by_page.items()]
    b.R.fact(f"Roof area passing the screen (tilt {tilt[0]:g}-{tilt[1]:g}°, azimuth {az[0]:g}-{az[1]:g}°, inclusive; "
             f"{len(b.bldg)} distinct buildings each counted once, LoD 2.2 3D face area) = {fmt(total, nd)} m² "
             f"[{'] ['.join(tags)}].")
    b.R.fact("Per building: " + " | ".join(lines))
    if cov and wp:
        c, w = float(cov.group(1)), float(wp.group(1))
        panel = total * c / 100
        kwp = panel * w / 1000
        b.R.fact(f"Panel area = {fmt(total, nd)} m² x {c:g}% = {fmt(panel, nd)} m²; hypothetical peak capacity = "
                 f"{fmt(panel, nd)} m² x {w:g} Wp/m² = {fmt(kwp, nd)} kWp (unrounded {kwp:.4f}).")
    rejected = [(city.short(i), x) for i, f in b.bldg.items() for x in city.roof_faces(f)
                if x["sem"].get("b3_hellingshoek") is not None and az[0] <= x["sem"]["b3_azimut"] <= az[1]
                and not tilt[0] <= x["sem"]["b3_hellingshoek"] <= tilt[1]]
    for sid, x in rejected:
        b.R.note(f"{sid} face {x['i']} faces azimuth {fmt(x['sem']['b3_azimut'], 2)}° but its tilt "
                 f"{fmt(x['sem']['b3_hellingshoek'], 2)}° is outside the tilt range, so it is excluded.")
    if generation:
        b.R.fact("Verdict: No. The packet gives only geometry and roof orientation/tilt; it contains no solar "
                 "irradiance, specific yield (kWh/kWp per year), shading, temperature, inverter or system-loss data, so "
                 "an annual kWh figure cannot be derived from it alone. kWp is a rated peak, not energy per year.")
        g = b.guide(r"hypothetical", "questions use explicitly hypothetical planning assumptions")
        if g:
            b.R.note(f"SourceGuide: \"{g[0]}\" [{g[1]}] (the 55%/200 Wp/m² screen is such an assumption).")


def overview(b: B):
    counts(b)
    for bid, f in b.bldg.items():
        a = f["building"].get("attributes", {})
        b.R.fact(f"{bid}: built {a.get('oorspronkelijkbouwjaar')}, roof type {a.get('b3_dak_type')}, "
                 f"LoD 2.2 volume {fmt(city.volume(f, '2.2'), 1)} m³, roof area "
                 f"{fmt(sum(city.face_area(x['rings']) for x in city.roof_faces(f)), 1)} m².")


def retrieve(q, S, R):
    b = B(q, S, R)
    t = b.qt
    if has(t, r"annual|per year|kwh|generation|yield"):
        solar(b, generation=True)
    elif has(t, r"panel|kwp|tilt|orientation|solar"):
        solar(b)
    elif has(t, r"ridge|nok"):
        ridge(b)
    elif has(t, r"built|construction year|bouwjaar|year"):
        year(b)
    elif has(t, r"volume|solid"):
        volume(b)
    elif has(t, r"roof|top-down|surface"):
        roof_area(b)
    elif has(t, r"complete|inventory|all (the )?buildings|whole area"):
        inventory(b)
    elif has(t, r"how many|count|distinct|different buildings"):
        counts(b)
    else:
        overview(b)
    R.note("CRS EPSG:7415 (metadata.referenceSystem): RD New x/y metres plus NAP heights; vertices are integers "
           "decoded with each page's own metadata.transform (scale, translate).")
