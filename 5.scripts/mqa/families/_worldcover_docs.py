"""WorldCover questions answered from the organiser notes, TIFF tags and boundary metadata.

Every caveat is quoted at run time from ProductNotes.txt / ReadingGuide.md with a section locator.
"""
from __future__ import annotations

import json
import re
from pathlib import Path

from ..core import has, numbers
from . import _worldcover_data as D


def _short(s: str, n: int = 88) -> str:
    return s if len(s) <= n else s[:n].rsplit(" ", 1)[0] + "..."


def cite(c, name: str, pattern: str, limit: int = 1) -> list[str]:
    """Quote matching sentences of a guide as notes; returns their evidence tags."""
    path = c.doc(name)
    if not path:
        return []
    tags = []
    for loc, s in D.quote(path, pattern, limit):
        tag = c.R.ev(c.S.sid(name), loc, _short(s))
        c.R.note(f'{name}, {loc}: "{s}" [{tag}]')
        tags.append(tag)
    return tags


def _meta(c) -> dict:
    p = c.doc("metadata.json")
    return json.loads(Path(p).read_text(encoding="utf-8")) if p else {}


def convention_notes(c):
    cite(c, "ReadingGuide.md", r"all_touched", 1)
    cite(c, "ReadingGuide.md", r"geodesic pixel areas", 1)


def answer_docs(c) -> list[str]:
    """Run every matching documentation handler; returns the names of those that fired."""
    fired = []
    for trigger, fn in HANDLERS:
        if has(c.t, trigger):
            fn(c)
            fired.append(fn.__name__)
    return fired


def inputquality(c):
    bands = ", ".join(f"{r['name']} {r['meta']['count']} band" for r in c.rasters)
    thr = [x for x in numbers(c.q.question) if 0 < x <= 100]
    ev = c.R.ev(c.rasters[0]["sid"], "TIFF band count and tag product_type",
                f"{c.rasters[0]['meta']['count']} band, {c.rasters[0]['meta']['tags'].get('product_type')}") if c.rasters else ""
    c.R.fact(f"No{' ' + format(thr[0], 'g') + '% ' if thr else ' '}confidence filter is possible: the supplied rasters are "
             f"single-band categorical Map files ({bands}) holding class codes only; there is no per-cell confidence or "
             f"probability layer, and no InputQuality file is supplied. InputQuality would count Sentinel-1/2 "
             f"observations and invalid observations, which is not a class-confidence percentage either [{ev}].")
    cite(c, "ProductNotes.txt", r"distinct InputQuality product")
    cite(c, "ProductNotes.txt", r"posterior|No InputQuality files")


def code_value(c):
    m = re.search(r"(?:value|code|labelled|labeled)\s+(\d+)|(\d+)\s+(?:value|code)", c.t)
    if not m:
        return
    v = int(m.group(1) or m.group(2))
    name = c.legend.get(v)
    r = next((r for r in c.rasters if v in r["meta"]["legend"]), c.rasters[0] if c.rasters else None)
    if r is None:
        return
    ev = c.R.ev(r["sid"], "TIFF tag legend", f"{v} = {name}" if name else f"legend has no code {v}")
    if name:
        c.R.fact(f"Value {v} is the class code for '{name}' in the raster legend (TIFF tag legend), i.e. the cell is "
                 f"mapped as {name}. It is a category, not a {v}% probability or a count of objects [{ev}].")
    else:
        c.R.fact(f"Value {v} is not a class code in the raster legend ({', '.join(map(str, sorted(c.legend)))}) [{ev}].")
    cite(c, "ProductNotes.txt", r"Codes identify classes")
    if name and has(name, r"built"):
        cite(c, "ProductNotes.txt", r"Built-up includes")


def created(c):
    years = {int(y) for y in re.findall(r"\b(20\d\d)\b", c.t)}
    rs = [r for r in c.rasters if int(r["meta"]["tags"].get("creation_time", "0")[:4] or 0) in years] or c.rasters
    for r in rs:
        tg = r["meta"]["tags"]
        ev = c.R.ev(r["sid"], "TIFF tags creation_time, time_start, time_end",
                    f"created {tg.get('creation_time', '')[:10]}; reference {tg.get('time_start', '')[:10]} to "
                    f"{tg.get('time_end', '')[:10]}")
        c.R.fact(f"{r['name']}: creation_time {tg.get('creation_time', '')[:10]} is when the file was produced; its "
                 f"reference period is {tg.get('time_start', '')[:10]} to {tg.get('time_end', '')[:10]} "
                 f"('{tg.get('title', '')}', product version {tg.get('product_version', '')}), so the slide should say "
                 f"{r['meta']['year']}, not the creation year [{ev}].")
    cite(c, "ProductNotes.txt", r"creation timestamp")


def boundary_date(c):
    m = _meta(c)
    if not m:
        return
    sid = c.S.sid("metadata.json")
    ev = c.R.ev(sid, "boundaryYearRepresented, buildDate, sourceDataUpdateDate",
                f"year represented {m.get('boundaryYearRepresented')}; build {m.get('buildDate')}")
    ev2 = c.R.ev(sid, "boundaryType, boundaryCanonical", f"{m.get('boundaryType')} = {m.get('boundaryCanonical')}")
    names = ", ".join(f["name"] for f in D.features(c.gjp)) if c.gjp else ""
    c.R.fact(f"No: metadata.json gives boundaryYearRepresented = {m.get('boundaryYearRepresented')}; buildDate "
             f"{m.get('buildDate')} is when the geoBoundaries release was built and sourceDataUpdateDate "
             f"{m.get('sourceDataUpdateDate')} is the source-data update, not the year the boundaries represent [{ev}]. "
             f"They are {m.get('boundaryType')} units, which the metadata calls '{m.get('boundaryCanonical')}'; the "
             f"supplied subset has {len(names.split(', ')) if names else 0} features: {names} [{ev2}].")
    p = c.doc("DERIVATION.json")
    if p:
        bs = json.loads(Path(p).read_text(encoding="utf-8")).get("boundary_source", "")
        tag = c.R.ev(c.S.sid("DERIVATION.json"), "boundary_source", _short(bs))
        c.R.note(f'DERIVATION.json boundary_source: "{bs}" [{tag}]')


def population(c):
    props = sorted({k for f in D.features(c.gjp) for k in f["props"]}) if c.gjp else []
    texts = [n for n in c.S.names() if n.lower().endswith((".txt", ".md", ".json"))
             and re.search(r"population|resident|inhabitant", c.S.text(n), re.I)]
    ev = c.R.ev(c.S.sid(c.gj), "feature properties", "fields: " + ", ".join(props)) if c.gj else ""
    c.R.fact(f"Not from these files: none of the supplied sources contains population or resident counts"
             f"{' (only ' + ', '.join(texts) + ' mention such words)' if texts else ''}; the boundary features carry only "
             f"{', '.join(props)} [{ev}], and the rasters hold land-cover class codes. Anything per resident, or the share "
             f"of residents, cannot be computed from this case without an external population source.")
    if has(c.t, r"park|walk"):
        legend = ", ".join(c.legend.values())
        c.R.fact(f"There is also no park layer or walking/path network: the legend classes are {legend}; a 10-minute walk "
                 f"needs routes on a street network, which a land-cover raster does not provide (a straight-line "
                 f"distance is not a walking route).")
        cite(c, "ProductNotes.txt", r"urban parks")


def road(c):
    c.R.fact("No: Built-up cells mix buildings, roads and other constructed surfaces in one class of 10 m area cells; "
             "the files contain no road centrelines or road class, so road-network length (km) cannot be derived - "
             "cell counts give area (km²), not length.")
    cite(c, "ProductNotes.txt", r"Built-up includes")


def label(c):
    r = c.primary
    m = _meta(c)
    feat = r["feat"]["name"] if r and r.get("feat") else "the boundary"
    if r:
        mm = r["meta"]
        by = m.get("boundaryYearRepresented")
        c.R.fact(f"Suggested label: \"Mapped Tree cover class area, ESA WorldCover {mm['year']} {mm['version'].lower()} "
                 f"(10 m), within the {by + ' ' if by else ''}{feat} boundary\" - a historical land-cover map "
                 f"statistic for reference year {mm['year']}, not a measured canopy area, a current tree survey or a tree "
                 f"count.")
    cite(c, "ProductNotes.txt", r"Tree cover includes")
    cite(c, "ReadingGuide.md", r"historical map-based")


def objects(c):
    c.R.fact("A cell count is the number of 10 m map cells labelled Tree cover, not a number of trees: one tree can "
             "span several cells, one cell can contain many trees, and Tree cover only means tree cover of at least 10%.")
    cite(c, "ProductNotes.txt", r"individual-object counts")


def roof(c):
    c.R.fact("Not as roof area: Built-up is a land-cover class that includes buildings, roads and other constructed "
             "surfaces, so its area is constructed ground surface, not roof area; the files hold no building footprints, "
             "roof geometry, orientation or shading. Use the figure only as a starting context number.")
    cite(c, "ProductNotes.txt", r"Built-up includes")


def green(c):
    cite(c, "ProductNotes.txt", r"Cropland describes")


HANDLERS = [
    (r"inputquality|confidence|probabilit", inputquality),
    (r"(value|code|labell?ed)\s+\d+|\d+\s+(value|code)\b", code_value),
    (r"creat|timestamp|production date", created),
    (r"build date|boundar\w* .*\b20\d\d|district", boundary_date),
    (r"resident|population|per capita|inhabitant|\bwalk|\bpark", population),
    (r"\broads?\b|street|length of", road),
    (r"canopy|measured|survey|label for|defensible label|call (it|this|the)|okay label", label),
    (r"number of trees|as the number|individual trees|count of trees", objects),
    (r"roof|solar", roof),
    (r"\bgreen\b", green),
]
