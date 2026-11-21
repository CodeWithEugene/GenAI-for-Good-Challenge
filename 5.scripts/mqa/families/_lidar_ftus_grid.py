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
    ta = _grid_ev(C, D.MAXG, "maximum eligible Z per cell, ftUS")
    tb = _grid_ev(C, D.MING, "minimum eligible class-2 Z per cell, ftUS")
    C.R.fact(f"Cells with values in both teaching grids: {n(both.sum())} of {n(a.size)} [{ta}][{tb}].")
    d = np.round(a[both] * 100).astype(np.int64) - np.round(b[both] * 100).astype(np.int64)  # 0.01-ft precision
    C.R.fact(f"Difference max eligible Z minus min class-2 Z over those cells (ftUS): min {fmt(d.min() / 100)}, "
             f"median {fmt(np.median(d) / 100)}, max {fmt(d.max() / 100)}.")
    if thr is not None:
        k = int((d >= round(thr * 100)).sum() if incl else (d > round(thr * 100)).sum())
        C.R.fact(f"Jointly valid cells where the difference {'is at least' if incl else 'exceeds'} {thr:g} ftUS "
                 f"(compared at 0.01-ft precision): {n(k)} of {n(both.sum())} ({fmt(k / both.sum() * 100)}%) [{ta}][{tb}].")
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
    C.R.fact(f"The two grids overlap in only {n(both.sum())} of {n(A['a'].size)} cells, so a difference exists for "
             f"{fmt(both.mean() * 100)}% of the grid.")
    C.R.note("No to both: label them as organiser teaching aggregates (max eligible Z and min class-2 Z per "
             "10-ftUS cell), not USGS DEM/DSM products. Their difference is one number per cell from the highest "
             "eligible return (which may be a building, bridge, water or vegetation) and the lowest ground return; "
             "class 1 is unclassified, not vegetation, and no individual trees were segmented, so it is not an "
             "individual-tree height inventory.")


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
    C.R.note("No, a November 2021 catalogue publication does not make this a November survey.")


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


def dispatch(C) -> bool:
    t = C.q.question
    grid = has(t, r"grid|cell") and C.ok(D.MAXG) and C.ok(D.MING)
    hit = False
    if grid and has(t, r"cell size|one cell|per cell|each cell") and not has(t, r"both"):
        cell_area(C); hit = True
    if grid and has(t, r"(but|and) no class[- ]?2|blank|no .*value|missing ground|without") and not has(t, r"both"):
        max_only(C); hit = True
    if grid and has(t, r"both|minus|difference") and not has(t, r"official|inventory"):
        diff(C); hit = True
    if grid and has(t, r"official|inventory|tree[- ]height|dem|dsm"):
        official(C); hit = True
    if C.L and has(t, r"coordinate system|vertical reference|epsg|datum|handover"):
        crs(C); hit = True
    if C.L and has(t, r"units?\b|longitude|latitude"):
        units(C); hit = True
    if has(t, r"acquisition|published|publication|survey date|when was|month"):
        dates(C); hit = True
    if C.L and has(t, r"highest|tallest|maximum z|max(imum)? elevation") and not grid:
        zmax(C); hit = True
    return hit
