"""Composed answers for WorldCover documentation questions (organiser notes, TIFF tags, boundary metadata).
Helpers come from _worldcover_answer, which imports this module lazily to avoid a cycle."""
from __future__ import annotations

import json
import re
from pathlib import Path

from ..core import has, numbers
from . import _worldcover_data as D
from ._worldcover_answer import _meta, cname, ed, joined, km, pct, pn_has, single_target, stats, ver


def _a_inputquality(c):
    if not c.rasters or {r["meta"]["count"] for r in c.rasters} != {1}:
        return
    if not (pn_has(c, r"distinct InputQuality product") and pn_has(c, r"No InputQuality files")):
        return
    thr = [x for x in numbers(c.q.question) if 0 < x <= 100]
    level = f"{format(thr[0], 'g')}% confidence" if thr else "a confidence threshold"
    c.R.answer(f"No: the supplied WorldCover rasters are single-band categorical Map files that store only class codes, "
               f"with no per-cell confidence or probability values, so the cells cannot be filtered to {level}.")
    c.R.answer("According to ProductNotes, InputQuality is a separate product that counts Sentinel-1 and Sentinel-2 "
               "observations and the percentage of invalid Sentinel-2 observations, which describes the input data rather "
               "than class probabilities, and no InputQuality files are supplied.")


def _a_code_value(c):
    m = re.search(r"(?:value|code|labell?ed)\s+(\d+)|(\d+)\s+(?:value|code)", c.t)
    if not m or not pn_has(c, r"Codes identify classes"):
        return
    v = int(m.group(1) or m.group(2))
    name = c.legend.get(v)
    if not name:
        return
    lead = "No: " if has(c.t, r"chance|probab|percent|%|likel|confiden") else ""
    c.R.answer(f"{lead}value {v} is the class code for {name} in the raster legend (TIFF legend tag), so the cell is "
               f"mapped as {name}.")
    c.R.answer(f"Class codes identify categories; they are not probabilities or counts of objects, so {v} does not mean "
               f"a {v}% chance of anything.")


def _a_created(c):
    years = {int(y) for y in re.findall(r"\b(20\d\d)\b", c.t)}
    rs = [r for r in c.rasters if int(r["meta"]["tags"].get("creation_time", "0")[:4] or 0) in years]
    if not rs or not pn_has(c, r"creation timestamp"):
        return
    refs = {r["meta"]["year"] for r in rs}
    cys = {int(r["meta"]["tags"]["creation_time"][:4]) for r in rs}
    if len(refs) != 1 or len(cys) != 1:
        return
    ref, cy = refs.pop(), cys.pop()
    if ref == cy:
        return
    tg = rs[0]["meta"]["tags"]
    dates = joined(sorted({r["meta"]["tags"]["creation_time"][:10] for r in rs}))
    c.R.answer(f"No, {cy} is the wrong year for the slide: {cy} comes from the TIFF creation_time ({dates}), which "
               f"records when the file was produced, while the file's reference period is {tg.get('time_start', '')[:10]} "
               f"to {tg.get('time_end', '')[:10]} (ESA WorldCover {ref} {ver(rs[0])}), so the slide should say {ref}.")


def _a_boundary_date(c):
    m = _meta(c)
    yr = str(m.get("boundaryYearRepresented", ""))
    qy = re.findall(r"\b(20\d\d)\b", c.t)
    if not yr or not qy or yr in qy:
        return
    der = ""
    p = c.doc("DERIVATION.json")
    if p and yr in json.loads(Path(p).read_text(encoding="utf-8")).get("boundary_source", ""):
        der = f", and DERIVATION.json describes them as {yr} boundaries"
    names = joined([f["name"] for f in D.features(c.gjp)]) if c.gjp else ""
    c.R.answer(f"No: metadata.json gives boundaryYearRepresented = {yr}; the {qy[0]} build date ({m.get('buildDate')}) is "
               f"when the geoBoundaries release was built, not the year the boundaries represent{der}.")
    c.R.answer(f"They are {m.get('boundaryType')} units, which the metadata labels '{m.get('boundaryCanonical')}', and the "
               f"supplied subset contains {names}.")


def _a_population(c):
    if any(re.search(r"population|resident|inhabitant", c.S.text(n), re.I)
           for n in c.S.names() if n.lower().endswith((".txt", ".md", ".json"))):
        return
    props = joined(sorted({k for f in D.features(c.gjp) for k in f["props"]})) if c.gjp else "no attributes"
    park = has(c.t, r"park|walk")
    c.R.answer(f"No: none of the supplied files contains population or resident figures"
               f"{', park locations or a walking network' if park else ''}; the boundary features carry only {props}, "
               f"and the rasters hold land-cover class codes, so this cannot be calculated from the attached files.")
    if park and pn_has(c, r"urban parks") and not any(has(n, r"park") for n in c.legend.values()):
        c.R.answer("ProductNotes also says urban parks and sports grounds are not part of the Built-up class, and the "
                   "legend has no park class, so parks cannot be picked out of the map either.")
    st = single_target(c)
    if st and len(c.classes) == 1:
        feat, r = st
        tb, n, a = stats(c, feat, r)
        k = c.classes[0]
        c.R.answer(f"Only the area itself can be given: mapped {cname(c, k)} is {km(tb.get(k, (0, 0.0))[1], c.nd)} "
                   f"within the {feat['name']} boundary in the {ed(r)}.")


def _a_road(c):
    if not pn_has(c, r"Built-up includes buildings, roads"):
        return
    c.R.answer("No: Built-up cells are 10 m land-cover cells that combine buildings, roads and other constructed "
               "surfaces in one class, and the files contain no road centrelines or road class, so they give an area "
               "(km²), not a road-network length.")


def _a_label(c):
    st = single_target(c)
    s = pn_has(c, r"Tree cover includes")
    if not st or len(c.classes) != 1 or not s or not has(cname(c, c.classes[0]), r"tree"):
        return
    feat, r = st
    k = c.classes[0]
    tb, n, a = stats(c, feat, r)
    ar = tb.get(k, (0, 0.0))[1]
    m = re.search(r"at least (\d+)\s*%", s)
    by = _meta(c).get("boundaryYearRepresented")
    bnd = f"{by} {feat['name']}" if by else feat["name"]
    label = f"Mapped {cname(c, k)} class area, ESA WorldCover {r['meta']['year']} {ver(r)} (10 m), {bnd} boundary"
    if has(c.t, r"measured|okay label|canopy"):
        if not m:
            return
        c.R.answer(f"No: {cname(c, k)} is a map class for areas dominated by trees with at least {m.group(1)}% tree cover, "
                   f"where other surfaces can occur beneath the canopy, so its total is not a measured canopy area.")
        c.R.answer(f"Call it \"{label}\", which is {km(ar, c.nd)} within the {feat['name']} boundary.")
    elif has(c.t, r"can we|could we|use|defensible|suggest"):
        c.R.answer(f"Yes, as a historical map statistic: the {ed(r)} labels {km(ar, c.nd)} as {cname(c, k)} within the "
                   f"{bnd} boundary ({pct(ar / a * 100)} of the valid mapped area).")
        c.R.answer(f"A defensible label is \"{label}\", which does not present it as measured canopy, a tree count or a "
                   f"current survey.")


def _a_objects(c):
    st = single_target(c)
    if not st or len(c.classes) != 1 or not pn_has(c, r"individual-object counts"):
        return
    feat, r = st
    k = c.classes[0]
    cells, ar = stats(c, feat, r)[0].get(k, (0, 0.0))
    s = pn_has(c, r"Tree cover includes")
    m = re.search(r"at least (\d+)\s*%", s or "")
    c.R.answer(f"In the {ed(r)}, {cells:,} cells inside the {feat['name']} boundary are labelled {cname(c, k)}, covering "
               f"{km(ar, c.nd)}.")
    extra = (f", and a {cname(c, k)} cell only means tree cover of at least {m.group(1)}%, so one cell can contain many "
             f"trees or only part of one") if m and has(cname(c, k), r"tree") else ""
    c.R.answer(f"That is a count of 10 m map cells, not of individual objects: ProductNotes says class codes are not "
               f"individual-object counts{extra}.")


def _a_roof(c):
    st = single_target(c)
    if not st or len(c.classes) != 1 or not has(cname(c, c.classes[0]), r"built"):
        return
    if not pn_has(c, r"Built-up includes buildings, roads"):
        return
    feat, r = st
    k = c.classes[0]
    tb, n, a = stats(c, feat, r)
    ar = tb.get(k, (0, 0.0))[1]
    c.R.answer(f"No: the mapped Built-up area within the {feat['name']} boundary is {km(ar, c.nd)} ({pct(ar / a * 100)} "
               f"of the valid mapped area, {ed(r)}), but Built-up includes buildings, roads and other constructed "
               f"surfaces, so it measures constructed land cover, not available roof area.")
    c.R.answer("Use it only as a starting context figure; roof area would need building footprint or roof data, which "
               "these files do not contain.")


DOC = {"inputquality": _a_inputquality, "code_value": _a_code_value, "created": _a_created,
       "boundary_date": _a_boundary_date, "population": _a_population, "road": _a_road, "label": _a_label,
       "objects": _a_objects, "roof": _a_roof}
