"""Readers for the lidar_ftus family: one USGS 3DEP LAZ tile in US survey feet, two organiser teaching
rasters, FGDC XML metadata, a project-wide LazQC report, a catalogue JSON and a reading guide.

Everything is read at run time; nothing here hard-codes a value from the data.
"""
import datetime
import json
import re
import xml.etree.ElementTree as ET
from fractions import Fraction
from functools import lru_cache

import numpy as np

LAZ = "Survey.laz"
MAXG = "eligible_max_elevation_ftUS.tif"
MING = "class2_min_elevation_ftUS.tif"
XML = "SurveyMetadata.xml"
QC = "LidarQualityReport.txt"
CAT = "CatalogueItem.json"
GUIDE = "ReadingGuide.md"
US_FT = Fraction(1200, 3937)  # NIST exact definition of the US survey foot in metres
GPS_EPOCH = datetime.datetime(1980, 1, 6)


def unit_m(wkt_unit_name: str, wkt_factor: float) -> float:
    """Metres per native unit: exact 1200/3937 for the US survey foot, else the WKT factor."""
    return float(US_FT) if "us survey foot" in wkt_unit_name.lower() else wkt_factor


@lru_cache(maxsize=4)
def las(path: str) -> dict:
    """Header fields plus per-record arrays of the LAZ tile."""
    import laspy
    f = laspy.read(path)
    h = f.header
    crs = h.parse_crs()
    d = dict(
        version=f"{h.version.major}.{h.version.minor}", pdrf=h.point_format.id, count=int(h.point_count),
        by_return=[int(v) for v in h.number_of_points_by_return], scales=list(h.scales), offsets=list(h.offsets),
        mins=[float(v) for v in h.mins], maxs=[float(v) for v in h.maxs], created=h.creation_date,
        system=h.system_identifier.strip("\0 "), software=h.generating_software.strip("\0 "),
        gps_adjusted=bool(h.global_encoding.gps_time_type), crs=crs,
        X=np.asarray(f.X), Y=np.asarray(f.Y), Z=np.asarray(f.Z), z=np.asarray(f.z),
        cls=np.asarray(f.classification), wh=np.asarray(f.withheld).astype(bool),
        rn=np.asarray(f.return_number), nr=np.asarray(f.number_of_returns), gps=np.asarray(f.gps_time))
    d["n"] = len(d["z"])
    return d


def crs_parts(crs) -> dict:
    """Horizontal and vertical components of the LAS compound CRS, with units and EPSG codes."""
    subs = crs.sub_crs_list or [crs]
    hz = next(s for s in subs if s.is_projected or s.is_geographic)
    vt = next((s for s in subs if s.is_vertical), None)
    ax = hz.axis_info[0]
    out = dict(name=crs.name, epsg=crs.to_epsg(), h_name=hz.name, h_epsg=hz.to_epsg(), h_unit=ax.unit_name,
               h_factor=ax.unit_conversion_factor, h_proj=hz.coordinate_operation.method_name if hz.is_projected else "",
               h_datum=hz.datum.name, h_crs=hz)
    if vt:
        vax = vt.axis_info[0]
        out.update(v_name=vt.name, v_epsg=vt.to_epsg(), v_unit=vax.unit_name, v_factor=vax.unit_conversion_factor,
                   v_datum=vt.datum.name)
    return out


def gps_dates(L) -> tuple:
    """(first, last) record time as GPS-time datetimes (adjusted standard GPS time + 1e9 s; leap seconds ignored)."""
    g = L["gps"] + (1e9 if L["gps_adjusted"] else 0.0)
    return (GPS_EPOCH + datetime.timedelta(seconds=float(g.min())),
            GPS_EPOCH + datetime.timedelta(seconds=float(g.max())))


@lru_cache(maxsize=8)
def raster(path: str) -> dict:
    import rasterio
    with rasterio.open(path) as r:
        a = r.read(1).astype(float)
        if r.nodata is not None and not np.isnan(r.nodata):
            a[a == r.nodata] = np.nan
        return dict(a=a, transform=r.transform, res=r.res, shape=a.shape, tags=r.tags(), units=r.units[0],
                    crs=r.crs, bounds=r.bounds, nodata=r.nodata)


def cell_index(L, G):
    """(row, col) of every LAS record on the raster grid G (cell edges from the raster transform)."""
    t = G["transform"]
    col = np.floor((L["X"] * L["scales"][0] + L["offsets"][0] - t.c) / t.a).astype(np.int64)
    row = np.floor((L["Y"] * L["scales"][1] + L["offsets"][1] - t.f) / t.e).astype(np.int64)
    return row, col


@lru_cache(maxsize=4)
def xml_root(path: str):
    return ET.parse(path).getroot()


def xml_text(path: str, xpath: str) -> str:
    el = xml_root(path).find(xpath)
    return re.sub(r"\s+", " ", el.text).strip() if el is not None and el.text else ""


def xml_classes(path: str) -> dict:
    return {int(c.findtext("clascode")): c.findtext("clasitem").strip()
            for c in xml_root(path).iter("lasclass")}


def sentence(text: str, pattern: str) -> str:
    """First sentence of text matching a regex (case-insensitive), whitespace folded."""
    for s in re.split(r"(?<=[.])\s+", re.sub(r"\s+", " ", text)):
        if re.search(pattern, s, re.I):
            return s.strip()
    return ""


@lru_cache(maxsize=4)
def guide(path: str) -> list:
    """[(paragraph label, text)] of the reading guide; label = first words of a paragraph."""
    from pathlib import Path
    out = []
    for p in re.split(r"\n\s*\n", Path(path).read_text(encoding="utf-8", errors="replace")):
        p = p.strip()
        if p and not p.startswith("#"):
            m = re.match(r"([A-Z][\w ]{2,40}?):", p)
            out.append((f"paragraph '{m.group(1)}'" if m else f"paragraph {len(out) + 1}", p))
    return out


def guide_quote(path: str, pattern: str):
    """(locator, sentence) from the guide for the first sentence matching pattern, or (None, '')."""
    for label, p in guide(path):
        s = sentence(p, pattern)
        if s:
            return label, s
    return None, ""


@lru_cache(maxsize=4)
def qc_lines(path: str) -> list:
    from pathlib import Path
    return Path(path).read_text(encoding="utf-8", errors="replace").splitlines()


def qc_find(path: str, pattern: str, start: int = 0):
    """(1-based line number, stripped line) of the first QC report line matching pattern after start."""
    for i, s in enumerate(qc_lines(path)[start:], start + 1):
        if re.search(pattern, s, re.I):
            return i, s.strip()
    return None, ""


def qc_value_after(path: str, header: str, pattern: str):
    """(line, text) of the first line matching pattern inside the section that starts with header."""
    i, _ = qc_find(path, header)
    return qc_find(path, pattern, i) if i else (None, "")


@lru_cache(maxsize=4)
def catalogue(path: str) -> dict:
    from pathlib import Path
    return json.loads(Path(path).read_text(encoding="utf-8"))
