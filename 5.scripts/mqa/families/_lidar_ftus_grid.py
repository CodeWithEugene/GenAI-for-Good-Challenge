"""lidar_ftus topics: teaching grids, CRS, units, dates, maximum Z, and the fallback overview."""
import datetime
import re

import numpy as np

from ..core import fmt, has, norm
from . import _lidar_ftus_data as D


def n(x):
    return f"{int(x):,}"


def ft_m(C, v):
    return f"{fmt(v)} ftUS = {fmt(v * C.m)} m"


def _date(s):
    try:
        return datetime.datetime.strptime(s[:8], "%Y%m%d").strftime("%-d %B %Y")
    except ValueError:
        return s


def _plural(unit):
    return re.sub(r"\bfoot\b", "feet", unit)


def _grids(C):
    return D.raster(C.path(D.MAXG)), D.raster(C.path(D.MING))


def _grid_ev(C, name, claim):
    G = D.raster(C.path(name))
    h, w = G["shape"]
    return C.ev(name, f"band 1, all {h} x {w} cells (NaN = no value)", claim)


def cell_area(C, G=None):
    G = G or D.raster(C.path(D.MAXG) if C.ok(D.MAXG) else C.path(D.MING))
    nums = re.findall(r"cell size (?:of )?([\d.]+)", norm(C.q.question))
    s = float(nums[0]) if nums else abs(G["res"][0])
    a_ft = s * s
    unit = G["units"] or G["tags"].get("vertical_unit", "")
    t = C.ev(D.MAXG if C.ok(D.MAXG) else D.MING, "GeoTIFF transform (pixel size) and CRS unit",
             f"cell {abs(G['res'][0]):g} x {abs(G['res'][1]):g} in {unit}")
    if not C.ok(D.MAXG) and not C.ok(D.MING):
        return a_ft * C.m ** 2
    C.R.fact(f"One teaching-grid cell is {s:g} ftUS x {s:g} ftUS (the grid CRS unit is the {unit}) = {fmt(a_ft)} ftUS² "
             f"= {fmt(a_ft)} x (1200/3937)² m² = {fmt(a_ft * C.m ** 2)} m² (full precision {a_ft * C.m ** 2:.6f} m²); "
             f"side {fmt(s * C.m, 4)} m [{t}].")
    C.R.fact(f"Treating it as {s:g} m x {s:g} m would give {fmt(a_ft)} m², overstating the area by "
             f"{fmt(a_ft - a_ft * C.m ** 2)} m² per cell ({fmt((1 / C.m ** 2 - 1) * 100)}%).")
    C.guide(r"10-US-survey-foot cell")
    C.guide(r"rather than silently becoming metres")
    if re.search(r"us survey foot", unit, re.I):
        C.R.answer(f"A cell size of {s:g} is in US survey feet, the unit of the grid's coordinate system, so one cell "
                   f"is {s:g} by {s:g} US survey feet = {a_ft:g} square US survey feet, which is "
                   f"{fmt(a_ft * C.m ** 2)} m² (1 US survey foot = 1200/3937 m; each side is {fmt(s * C.m)} m).")
        C.R.answer(f"It is not {s:g} m by {s:g} m: that would be {a_ft:g} m², overstating each cell by "
                   f"{fmt(a_ft - a_ft * C.m ** 2)} m².")
    return a_ft * C.m ** 2


def max_only(C):
    A, B = _grids(C)
    a, b = A["a"], B["a"]
    mo = ~np.isnan(a) & np.isnan(b)
    cell = abs(A["res"][0] * A["res"][1]) * C.m ** 2
    ta = _grid_ev(C, D.MAXG, f"{n((~np.isnan(a)).sum())} cells with a value")
    tb = _grid_ev(C, D.MING, f"{n((~np.isnan(b)).sum())} cells with a value; rest NaN")
    C.R.fact(f"Cells with a maximum-grid value but NaN in the class-2 minimum grid: {n(mo.sum())} cells x "
             f"{fmt(cell, 6)} m² per {abs(A['res'][0]):g}x{abs(A['res'][1]):g}-ftUS cell = {fmt(mo.sum() * cell)} m² "
             f"= {fmt(mo.sum() * cell / 1e4)} ha [{ta}][{tb}].")
    C.R.fact(f"Grid totals ({A['shape'][0]} x {A['shape'][1]} cells incl. one-cell padding): maximum grid valid in "
             f"{n((~np.isnan(a)).sum())} cells, class-2 grid valid in {n((~np.isnan(b)).sum())}, both in "
             f"{n((~np.isnan(a) & ~np.isnan(b)).sum())}.")
    if C.L:
        from .lidar_ftus import eligible
        L = C.L
        el = eligible(C)
        row, col = D.cell_index(L, A)
        hit = np.zeros(a.shape, bool)
        s = el & (L["cls"] == 9)
        hit[row[s], col[s]] = True
        C.R.fact(f"Of those {n(mo.sum())} cells, {n((hit & mo).sum())} contain eligible class 9 (water) records; none "
                 f"contains an eligible class-2 record, which is why the class-2 grid is blank there.")
    gq = C.ok(D.GUIDE) and D.guide_quote(C.path(D.GUIDE), r"No interpolation or gap-filling")[1]
    if mo.any():
        C.R.answer(f"{n(mo.sum())} teaching-grid cells have a maximum-grid value but no class-2 value; at "
                   f"{fmt(cell)} m² per {abs(A['res'][0]):g} by {abs(A['res'][1]):g} US-survey-foot cell that is "
                   f"{fmt(mo.sum() * cell / 1e4)} ha ({fmt(mo.sum() * cell)} m²).")
        C.R.answer("No, a blank class-2 cell does not mean the ground elevation is zero: it means no eligible "
                   "bare-earth (class 2) record fell in that cell"
                   + (f" (for example, {n((hit & mo).sum())} of these cells contain water returns)" if C.L else "")
                   + (", and the grids are not interpolated or gap-filled, so the ground elevation there is unknown "
                      "(NaN), not 0." if gq else ", so the ground elevation there is unknown (NaN), not 0."))
    C.guide(r"No interpolation or gap-filling")
    C.R.note("No: a blank (NaN) class-2 cell means no eligible bare-earth (class 2) record fell in that cell (for "
             "example water, buildings or other cover). Its ground elevation is unknown, not zero; filling it with 0 "
             "would invent a ground surface at the vertical datum.")


def diff(C):
    A, B = _grids(C)
    a, b = A["a"], B["a"]
    both = ~np.isnan(a) & ~np.isnan(b)
    t = norm(C.q.question)
    m = re.search(r"(at least|reach\w*|>=|exceed\w*|more than|greater than|above|over)\s*(?:at least\s*)?([\d.]+)", t)
    thr = float(m.group(2)) if m else None
    incl = not m or bool(re.match(r"at least|reach|>=", m.group(1)))
    d = np.round(a[both] * 100).astype(np.int64) - np.round(b[both] * 100).astype(np.int64)  # 0.01-ft precision
    k = int((d >= round(thr * 100)).sum() if incl else (d > round(thr * 100)).sum()) if thr is not None else None
    ta = _grid_ev(C, D.MAXG, f"max eligible Z per cell: {n((~np.isnan(a)).sum())} cells with a value; "
                  f"{n(both.sum())} also have a class-2 value")
    tb = _grid_ev(C, D.MING, f"min class-2 Z per cell: {n((~np.isnan(b)).sum())} cells with a value"
                  + (f"; max minus min {'>=' if incl else '>'} {thr:g} ftUS in {n(k)}" if k is not None else ""))
    C.R.fact(f"Cells with values in both teaching grids: {n(both.sum())} of {n(a.size)} [{ta}][{tb}].")
    C.R.fact(f"Difference max eligible Z minus min class-2 Z over those cells (ftUS): min {fmt(d.min() / 100)}, "
             f"median {fmt(np.median(d) / 100)}, max {fmt(d.max() / 100)}.")
    if thr is not None:
        C.R.fact(f"Jointly valid cells where the difference {'is at least' if incl else 'exceeds'} {thr:g} ftUS "
                 f"(compared at 0.01-ft precision): {n(k)} of {n(both.sum())} ({fmt(k / both.sum() * 100)}%) [{ta}][{tb}].")
        C.R.answer(f"{n(both.sum())} cells have both teaching-grid values, and in {n(k)} of them the maximum eligible "
                   f"Z minus the minimum class-2 Z {'is at least' if incl else 'exceeds'} {thr:g} US survey feet, "
                   f"compared at the source's 0.01-foot precision.")
        C.R.answer("Cells missing either value were left out rather than filled with zero, and the result is only a "
                   "screening statistic, not a measured tree or building height.")
    C.guide(r"Subtraction uses only jointly valid")
    C.guide(r"Missing values are NaN")
    C.R.note("Cells missing either value were left out, not filled with zero. The difference is a screening statistic "
             "(highest eligible return minus lowest ground return in the same cell), not a tree or building height.")


def official(C):
    A, B = _grids(C)
    tg = A["tags"]
    t = C.ev(D.MAXG, "GeoTIFF metadata tags (derivative, interpolation)",
             f"derivative: {tg.get('derivative', '')[:60]}; interpolation: {tg.get('interpolation', '')}")
    C.R.fact(f"The raster files label themselves: derivative = \"{tg.get('derivative', '')}\", interpolation = "
             f"\"{tg.get('interpolation', '')}\", source = {tg.get('source', '')} [{t}].")
    C.guide(r"not official USGS DEM/DSM")
    C.guide(r"minimum grid stores")
    if C.ok(D.XML):
        s = D.sentence(D.xml_text(C.path(D.XML), ".//abstract"), r"Derived products include")
        t2 = C.ev(D.XML, "idinfo/descript/abstract", s[:85])
        C.R.note(f"SurveyMetadata.xml abstract: \"{s}\" Those official USGS/contractor products are not the supplied "
                 f"teaching grids [{t2}].")
    both = ~np.isnan(A["a"]) & ~np.isnan(B["a"])
    _grid_ev(C, D.MAXG, f"{n((~np.isnan(A['a'])).sum())} of {n(A['a'].size)} cells with a value; "
             f"{n(both.sum())} also have a class-2 value")
    _grid_ev(C, D.MING, f"{n((~np.isnan(B['a'])).sum())} of {n(B['a'].size)} cells with a value")
    C.R.fact(f"The two grids overlap in only {n(both.sum())} of {n(A['a'].size)} cells, so a difference exists for "
             f"{fmt(both.mean() * 100)}% of the grid.")
    C.R.note("No to both: label them as organiser teaching aggregates (max eligible Z and min class-2 Z per "
             "10-ftUS cell), not USGS DEM/DSM products. Their difference is one number per cell from the highest "
             "eligible return (which may be a building, water or vegetation) and the lowest ground return; "
             "class 1 is unclassified, not vegetation, and no individual trees were segmented, so it is not an "
             "individual-tree height inventory.")
    deriv = tg.get("derivative", "")
    gq = C.ok(D.GUIDE) and D.guide_quote(C.path(D.GUIDE), r"not official USGS DEM/DSM")[1]
    if re.search(r"not an? official", deriv, re.I) or gq:
        why = []
        if re.search(r"not an? official", deriv, re.I):
            why.append(f"their own GeoTIFF tag reads \"{deriv}\"")
        if gq:
            why.append("the reading guide says these organiser-made grids are not official USGS DEM/DSM products, "
                       "tree heights or a reconstruction of individual objects")
        C.R.answer("No to both. The two rasters are organiser teaching aggregates (the highest eligible Z and the "
                   "lowest class-2 Z per 10-US-survey-foot cell), not official USGS terrain (DEM) or surface (DSM) "
                   "products: " + " and ".join(why) + ".")
        C.R.answer(f"Their difference is a single value per cell, available in only {n(both.sum())} of "
                   f"{n(A['a'].size)} cells, taken from whatever return is highest (a building, bridge, water or "
                   f"vegetation), and no individual trees were identified, so it is not an individual-tree height "
                   f"inventory.")


def crs(C):
    cp = C.cp
    t = C.ev(D.LAZ, "WKT VLR (LASF_Projection 2112), COMPD_CS", f"{cp['h_name']} + {cp.get('v_name', '')}"[:85])
    C.R.fact(f"Horizontal: {cp['h_name']} (EPSG:{cp['h_epsg']}), {cp['h_proj']}, datum {cp['h_datum']}, unit "
             f"{cp['h_unit']} [{t}].")
    if cp.get("v_name"):
        C.R.fact(f"Vertical: {cp['v_name']} (EPSG:{cp['v_epsg']}), datum {cp['v_datum']}, unit {cp['v_unit']} [{t}].")
    C.R.fact(f"The LAS WKT is a compound CRS named \"{cp['name']}\"; it carries "
             + ("no single EPSG code of its own" if not cp["epsg"] else f"EPSG:{cp['epsg']}")
             + ", only the separate horizontal and vertical authority codes above.")
    if C.ok(D.QC):
        p = C.path(D.QC)
        i, s = D.qc_value_after(p, r"^Horizontal Projected Coordinate", r":\s*\d+\s*$")
        j, s2 = D.qc_value_after(p, r"^Vertical Coordinate Reference", r":\s*\d+\s*$")
        if i:
            C.ev(D.QC, f"lines {i} and {j}, horizontal / vertical CRS sections", f"{s} / {s2}"[:85])
    if C.ok(D.XML):
        p = C.path(D.XML)
        hz = (D.xml_text(p, ".//horizdn"), D.xml_text(p, ".//spcszone"), D.xml_text(p, ".//plandu"))
        vt = (D.xml_text(p, ".//altdatum"), D.xml_text(p, ".//altunits"))
        t2 = C.ev(D.XML, "spref/horizsys (horizdn, spcszone, plandu) and vertdef/altsys",
                  f"{hz[0]}, SPCS zone {hz[1]}, {hz[2]}; {vt[0]}, {vt[1]}"[:85])
        C.R.fact(f"SurveyMetadata.xml agrees: horizontal datum {hz[0]}, State Plane zone {hz[1]}, planar unit {hz[2]}; "
                 f"vertical datum {vt[0]}, unit {vt[1]} [{t2}].")
    if C.ok(D.MAXG):
        G = D.raster(C.path(D.MAXG))
        C.R.note(f"The teaching rasters carry the same compound CRS (\"{G['crs'].to_wkt().split(chr(34))[1]}\").")
    C.R.note("Record horizontal and vertical references separately; do not invent one combined EPSG code.")
    if cp["h_epsg"] and cp.get("v_epsg"):
        geoid = D.xml_text(C.path(D.XML), ".//ldrgeoid") if C.ok(D.XML) else ""
        gpart = f" (orthometric heights computed with {geoid})" if geoid and geoid.replace(" ", "").lower() not in \
            cp["v_name"].replace(" ", "").lower() else ""
        C.R.answer(f"Write the horizontal coordinate system as {cp['h_name']} (EPSG:{cp['h_epsg']}), a {cp['h_proj']} "
                   f"projection on the {cp['h_datum']} datum in {_plural(cp['h_unit'])}, and the vertical reference "
                   f"separately as {cp['v_name']} (EPSG:{cp['v_epsg']}){gpart}, in {_plural(cp['v_unit'])}.")
        if not cp["epsg"]:
            C.R.answer("The LAS file stores the two together as one compound WKT that has no single EPSG code of its "
                       "own, so keep the two codes separate rather than inventing a combined one.")


def units(C):
    L, cp = C.L, C.cp
    t = C.ev(D.LAZ, "public header block (scale factors, min/max X Y Z) and WKT VLR units",
             f"scale {L['scales'][0]}; X/Y/Z in {cp['h_unit']}")
    C.R.fact(f"X and Y are projected {cp['h_name']} coordinates (EPSG:{cp['h_epsg']}) in {cp['h_unit']}; Z is "
             f"{cp.get('v_name', '')} elevation in {cp.get('v_unit', '')}. Stored integers x scale {L['scales'][0]} "
             f"(0.01 ftUS steps) [{t}].")
    C.R.fact(f"Ranges: X {L['mins'][0]:,.2f} to {L['maxs'][0]:,.2f}, Y {L['mins'][1]:,.2f} to {L['maxs'][1]:,.2f}, "
             f"Z {L['mins'][2]:,.2f} to {L['maxs'][2]:,.2f} ftUS (Z range {ft_m(C, L['mins'][2])} to "
             f"{ft_m(C, L['maxs'][2])}); 1 ftUS = 1200/3937 m = {C.m:.10f} m, not 0.3048 m.")
    from pyproj import Transformer
    tr = Transformer.from_crs(cp["h_crs"], "EPSG:4269", always_xy=True)
    xs = [L["mins"][0], L["maxs"][0], L["maxs"][0], L["mins"][0]]
    ys = [L["mins"][1], L["mins"][1], L["maxs"][1], L["maxs"][1]]
    lon, lat = tr.transform(xs, ys)
    C.R.fact(f"Reprojected with pyproj to NAD83 geographic degrees, the extent corners span longitude "
             f"{min(lon):.5f} to {max(lon):.5f}, latitude {min(lat):.5f} to {max(lat):.5f}.")
    if C.ok(D.CAT):
        bb = D.catalogue(C.path(D.CAT)).get("boundingBox", {})
        tc = C.ev(D.CAT, "boundingBox and moreInfo", f"lon {bb.get('minX', 0):.4f}..{bb.get('maxX', 0):.4f}, "
                  f"lat {bb.get('minY', 0):.4f}..{bb.get('maxY', 0):.4f}")
        C.R.fact(f"CatalogueItem.json boundingBox (degrees): longitude {bb.get('minX'):.5f} to {bb.get('maxX'):.5f}, "
                 f"latitude {bb.get('minY'):.5f} to {bb.get('maxY'):.5f} [{tc}].")
        s = D.sentence(D.catalogue(C.path(D.CAT)).get("moreInfo", ""), r"longitude")
        if s:
            C.R.note(f"The catalogue's generic wording (\"{s}\") is collection boilerplate; this file stores projected "
                     f"feet, not degrees [{tc}].")
    if C.ok(D.XML):
        p = C.path(D.XML)
        t2 = C.ev(D.XML, "spref/horizsys/planar/planci/plandu and vertdef/altsys/altunits",
                  f"planar {D.xml_text(p, './/plandu')}; elevation {D.xml_text(p, './/altunits')}")
        C.R.note(f"SurveyMetadata.xml: planar unit {D.xml_text(p, './/plandu')}, elevation unit "
                 f"{D.xml_text(p, './/altunits')}, resolution {D.xml_text(p, './/absres')} [{t2}].")
    C.guide(r"Original data units remain valid")
    C.R.note("No: raw x/y cannot go straight onto a longitude/latitude map; they are State Plane feet and must be "
             "reprojected (with the source CRS declared) first.")
    if cp.get("v_unit") and all(re.search(r"us survey foot", u, re.I) for u in (cp["h_unit"], cp["v_unit"])):
        C.R.answer(f"The x and y values are projected {cp['h_name']} (EPSG:{cp['h_epsg']}) grid coordinates in US "
                   f"survey feet, and the z values are elevations in the {cp['v_name']} vertical system "
                   f"(EPSG:{cp['v_epsg']}, datum {cp['v_datum']}), also in "
                   f"US survey feet; all three are stored in steps of {L['scales'][0]:g} ft, and 1 US survey foot = "
                   f"1200/3937 m.")
        C.R.answer(f"No, the raw x/y values cannot go straight onto a longitude/latitude map: they are planar "
                   f"distances in feet, not degrees, and must first be reprojected from the declared coordinate system "
                   f"(the tile lies at roughly longitude {min(lon):.4f} to {max(lon):.4f} and latitude "
                   f"{min(lat):.4f} to {max(lat):.4f}).")


def dates(C):
    if C.ok(D.XML):
        p = C.path(D.XML)
        b, e = D.xml_text(p, ".//rngdates/begdate"), D.xml_text(p, ".//rngdates/enddate")
        t = C.ev(D.XML, "idinfo/timeperd/timeinfo/rngdates (begdate, enddate)", f"{b} to {e}")
        C.R.fact(f"Project acquisition window in SurveyMetadata.xml: {_date(b)} to {_date(e)} "
                 f"(begdate {b}, enddate {e}; currentness: {D.xml_text(p, './/timeperd/current')}) [{t}].")
        pd = D.xml_text(p, ".//citeinfo/pubdate")
        t1 = C.ev(D.XML, "idinfo/citation/citeinfo/pubdate", f"pubdate {pd}")
        C.R.fact(f"The XML metadata citation publication date is {_date(pd)} [{t1}].")
    if C.ok(D.CAT):
        c = D.catalogue(C.path(D.CAT))
        t2 = C.ev(D.CAT, "publicationDate, lastUpdated", f"publicationDate {c.get('publicationDate')}")
        C.R.fact(f"CatalogueItem.json publicationDate = {c.get('publicationDate')} (lastUpdated "
                 f"{str(c.get('lastUpdated'))[:10]}): the date the catalogue item was published, not when the "
                 f"data were flown [{t2}].")
    if C.L:
        a, z = D.gps_dates(C.L)
        t3 = C.ev(D.LAZ, "point records gps_time (adjusted standard GPS time); header creation date",
                  f"records {a:%Y-%m-%d}; file created {C.L['created']}")
        C.R.fact(f"This tile's point GPS timestamps all fall on {a:%-d %B %Y}"
                 + ("" if a.date() == z.date() else f" to {z:%-d %B %Y}")
                 + f" (GPS time), inside the project window; the LAS header file-creation date is {C.L['created']} [{t3}].")
    if C.ok(D.QC):
        i, s = D.qc_find(C.path(D.QC), r"Min GPS Time")
        j, s2 = D.qc_find(C.path(D.QC), r"Max GPS Time")
        if i:
            C.ev(D.QC, f"lines {i} and {j}, GPS Time Min/Max (all 1,294 project files)", f"{s}; {s2}"[:85])
            C.R.note(f"LidarQualityReport.txt (project-wide, all tiles) lists \"{s}\" and \"{s2}\", wider than the XML "
                     f"window; the XML rngdates is the stated project acquisition window, and this tile's own "
                     f"timestamps are within it.")
    C.guide(r"acquisition dates, publication dates")
    C.R.note("A catalogue publication date does not make the survey happen in that month.")
    if not C.ok(D.XML):
        return
    months = ["january", "february", "march", "april", "may", "june", "july", "august", "september", "october",
              "november", "december"]
    qm = [i + 1 for i, mname in enumerate(months) if re.search(rf"\b{mname}\b", norm(C.q.question))]
    try:
        bd, ed = (datetime.datetime.strptime(s[:8], "%Y%m%d") for s in (b, e))
    except ValueError:
        return
    span, y, mo = set(), bd.year, bd.month
    while (y, mo) <= (ed.year, ed.month):
        span.add(mo)
        y, mo = (y + 1, 1) if mo == 12 else (y, mo + 1)
    if not qm or qm[0] in span:
        return  # verdict would be yes or unclear: let the model handle it
    pub = ""
    if C.ok(D.CAT):
        try:
            pub = datetime.datetime.strptime(str(c.get("publicationDate"))[:10], "%Y-%m-%d").strftime("%-d %B %Y")
        except ValueError:
            pub = ""
    C.R.answer(f"No: {pub + ' is' if pub else 'the ' + months[qm[0] - 1].title() + ' date is'} when the catalogue "
               f"entry was published, not when the lidar was collected.")
    tile = ""
    if C.L and bd <= a and z < ed + datetime.timedelta(days=1):
        tile = (f", and this tile's own point timestamps fall on {a:%-d %B %Y}" if a.date() == z.date()
                else f", and this tile's own point timestamps fall between {a:%-d %B} and {z:%-d %B %Y}")
    C.R.answer(f"The source project metadata (SurveyMetadata.xml) gives an acquisition window of {_date(b)} to "
               f"{_date(e)}{tile}.")


def zmax(C):
    L = C.L
    stated = [float(v) for v in re.findall(r"-?\d+\.\d+", norm(C.q.question))]
    i = int(np.argmax(L["z"]))
    c = int(L["cls"][i])
    names = D.xml_classes(C.path(D.XML)) if C.ok(D.XML) else {}
    t = C.ev(D.LAZ, "public header block max Z; point record with max Z (classification, withheld)",
             f"max Z {L['z'][i]:.2f} ftUS, class {c}, withheld {bool(L['wh'][i])}")
    for v in stated:
        C.R.fact(f"{fmt(v)} ftUS x 1200/3937 = {fmt(v * C.m)} m (full precision {v * C.m:.4f} m).")
    C.R.fact(f"Maximum Z in Survey.laz = {ft_m(C, L['z'][i])} (header max Z {L['maxs'][2]:.2f}), a class {c} "
             f"({names.get(c, '')}) record that {'carries' if L['wh'][i] else 'does not carry'} the withheld flag [{t}].")
    from .lidar_ftus import eligible
    el = eligible(C)
    j =np.flatnonzero(el)[np.argmax(L["z"][el])]
    C.R.fact(f"Highest non-withheld, non-noise record: {ft_m(C, L['z'][j])}, class {int(L['cls'][j])}; class 2 ground "
             f"in the tile spans {ft_m(C, L['z'][L['cls'] == 2].min())} to {ft_m(C, L['z'][L['cls'] == 2].max())}.")
    if C.cp.get("v_name"):
        C.R.note(f"Z is elevation above the vertical datum ({C.cp['v_name']}), i.e. orthometric elevation, not height "
                 f"above local ground.")
    C.R.note("No: the maximum is one withheld, unclassified return (likely spurious) measured as elevation above "
             "NAVD88, not a building's height above ground; no building class exists in this file, and a height "
             "would need ground at the same spot subtracted.")
    from .lidar_ftus import _vdatum
    zi = float(L["z"][i])
    v = stated[0] if stated else zi
    if abs(v - zi) < 0.005 and C.cp.get("v_name"):
        no_bldg = bool(names) and not any(re.search(r"build", s, re.I) for s in names.values())
        C.ev(D.LAZ, "point records, highest Z among non-withheld, non-noise records",
             f"{fmt(L['z'][j])} ftUS, class {int(L['cls'][j])}")
        if C.ok(D.XML):
            px = C.path(D.XML)
            C.ev(D.XML, "vertdef/altsys (altdatum, altunits)",
                 f"{D.xml_text(px, './/altdatum')}; {D.xml_text(px, './/altunits')}"[:85])
            C.ev(D.XML, "lidar/lasinfo/lasclass (clascode, clasitem)", "class list: " + ", ".join(map(str, names)))
        C.R.answer(f"{fmt(v)} US survey feet is {fmt(v * C.m)} m (multiplying by 1200/3937 m per US survey foot).")
        C.R.answer(f"No, it should not be described as the height of the tallest building above ground: Z is an "
                   f"elevation above the {_vdatum(C)} in US survey feet, not a height above local ground, and this "
                   f"maximum is a single class {c}" + (f" ({names[c]})" if c in names else "") + " record"
                   + (" carrying the withheld flag" if L["wh"][i] else "")
                   + f"; the highest non-withheld, non-noise record is {fmt(L['z'][j])} US survey feet "
                   f"({fmt(L['z'][j] * C.m)} m)" + (", and the file's class list has no building class." if no_bldg
                                                   else "."))


def overview(C):
    if C.L:
        L, cp = C.L, C.cp
        t = C.ev(D.LAZ, "public header block and WKT VLR", f"{n(L['count'])} records; {cp['h_name']}"[:85])
        C.R.fact(f"Survey.laz: LAS {L['version']} PDRF {L['pdrf']}, {n(L['count'])} point records; CRS {cp['h_name']} "
                 f"(EPSG:{cp['h_epsg']}) + {cp.get('v_name', '')} (EPSG:{cp.get('v_epsg')}); units {cp['h_unit']}; "
                 f"X {L['mins'][0]:,.2f}-{L['maxs'][0]:,.2f}, Y {L['mins'][1]:,.2f}-{L['maxs'][1]:,.2f}, "
                 f"Z {L['mins'][2]:,.2f}-{L['maxs'][2]:,.2f} ftUS [{t}].")
        from .lidar_ftus import _cls_line
        C.R.fact("Records by class: " + _cls_line(C) + f". Withheld: {n(L['wh'].sum())}.")
    if C.ok(D.MAXG) and C.ok(D.MING):
        A, B = _grids(C)
        C.R.fact(f"Teaching grids {A['shape'][0]}x{A['shape'][1]} cells of {abs(A['res'][0]):g} ftUS: max grid valid "
                 f"{n((~np.isnan(A['a'])).sum())}, class-2 grid valid {n((~np.isnan(B['a'])).sum())}, both "
                 f"{n((~np.isnan(A['a']) & ~np.isnan(B['a'])).sum())}.")
    if C.ok(D.XML):
        p = C.path(D.XML)
        C.R.fact(f"Acquisition window (XML rngdates): {_date(D.xml_text(p, './/begdate'))} to "
                 f"{_date(D.xml_text(p, './/enddate'))}.")
    if C.ok(D.GUIDE):
        for label, para in D.guide(C.path(D.GUIDE))[:4]:
            C.R.note(f"ReadingGuide.md {label}: {para[:600]}")


def dispatch(C) -> int:
    """Run every grid/provenance topic the wording asks for; returns how many fired."""
    t = C.q.question
    grid = has(t, r"grid|cell") and C.ok(D.MAXG) and C.ok(D.MING)
    hit = 0
    if grid and has(t, r"cell size|one cell|per cell|each cell") and not has(t, r"both"):
        cell_area(C); hit += 1
    if grid and has(t, r"(but|and) no class[- ]?2|blank|no .*value|missing ground|without") and not has(t, r"both"):
        max_only(C); hit += 1
    if grid and has(t, r"both|minus|difference") and not has(t, r"official|inventory"):
        diff(C); hit += 1
    if grid and has(t, r"official|inventory|tree[- ]height|\bdem\b|\bdsm\b"):
        official(C); hit += 1
    if C.L and has(t, r"coordinate system|vertical reference|epsg|datum|handover"):
        crs(C); hit += 1
    if C.L and has(t, r"units?\b|longitude|latitude"):
        units(C); hit += 1
    if has(t, r"acquisition|published|publication|survey date|when was|month"):
        dates(C); hit += 1
    if C.L and has(t, r"highest|tallest|maximum z|max(imum)? elevation") and not grid \
            and not has(t, r"class[- ]?2|bare[- ]earth"):
        zmax(C); hit += 1
    return hit
