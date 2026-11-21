"""IFC model and workbook readers for the Esplanades (Maleva 18) family.

All values are read from the files at run time. Geometry comes from ifcopenshell.geom with world
coordinates (output in SI metres); footprints are the shapely union of XY-projected Body triangles.
"""
from __future__ import annotations

import contextlib
import io
import re
from functools import lru_cache

import numpy as np
import openpyxl
from shapely.geometry import Polygon
from shapely.ops import unary_union

with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
    import ifcopenshell  # prints "No stream support" without lark
    import ifcopenshell.geom
    import ifcopenshell.util.element as ue
    import ifcopenshell.util.placement as up
    import ifcopenshell.util.unit as uu

VALID_AREA = re.compile(r"\d+(,\d+)?")  # Context: valid decimal-comma labels, e.g. "63,8"


@lru_cache(maxsize=2)
def model(path: str):
    return ifcopenshell.open(path)


@lru_cache(maxsize=2)
def header(path: str) -> dict:
    """FILE_NAME / FILE_SCHEMA / FILE_DESCRIPTION header fields as raw text."""
    with open(path, encoding="latin-1") as fh:
        head = fh.read(20000).split("ENDSEC;")[0]
    out = {}
    for key in ("FILE_DESCRIPTION", "FILE_NAME", "FILE_SCHEMA"):
        m = re.search(key + r"\((.*?)\);\s*(?=FILE_|$)", head, re.S)
        out[key] = m.group(1) if m else ""
    return out


def export_option(path: str, name: str) -> str | None:
    m = re.search(r"Option \[" + re.escape(name) + r": ([^\]]*)\]", header(path)["FILE_DESCRIPTION"])
    return m.group(1) if m else None


def units(path: str) -> dict:
    """{unit type: (entity id, text)} from the project's IfcUnitAssignment."""
    f = model(path)
    out = {}
    for u in f.by_type("IfcProject")[0].UnitsInContext.Units:
        if u.is_a("IfcSIUnit"):
            out[u.UnitType] = (u.id(), f"{(u.Prefix or '').lower()}{u.Name.lower()}".replace("_", " "))
        elif hasattr(u, "UnitType") and hasattr(u, "Name"):
            out[u.UnitType] = (u.id(), str(u.Name))
    return out


def length_scale(path: str) -> float:
    return uu.calculate_unit_scale(model(path))


@lru_cache(maxsize=2)
def spaces(path: str) -> tuple:
    """One dict per IfcSpace, in file order."""
    out = []
    for x in model(path).by_type("IfcSpace"):
        p = ue.get_psets(x)
        agg = [r.RelatingObject for r in x.Decomposes]
        out.append({
            "id": x.id(), "guid": x.GlobalId, "name": x.Name, "long": x.LongName,
            "storey": agg[0].Name if agg else None, "storey_id": agg[0].id() if agg else None,
            "ar": {k: v for k, v in p.get("AR_Ruum", {}).items() if k != "id"},
            "ar_id": p.get("AR_Ruum", {}).get("id"),
            "category": p.get("Pset_SpaceCommon", {}).get("Category"),
            "pset_common_id": p.get("Pset_SpaceCommon", {}).get("id"),
            "psets": sorted(k for k in p),
            "qtos": [r.RelatingPropertyDefinition.Name for r in x.IsDefinedBy if r.is_a("IfcRelDefinesByProperties")
                     and r.RelatingPropertyDefinition.is_a("IfcElementQuantity")],
        })
    return tuple(out)


def space(path: str, name: str) -> dict | None:
    return next((s for s in spaces(path) if s["name"] == name), None)


def ar(s: dict, suffix: str):
    """AR_Ruum property whose name starts with a numeric code, e.g. ar(s, '120') -> '63,8'."""
    return next((v for k, v in s["ar"].items() if k.startswith(suffix + "_")), None)


def ar_key(s: dict, suffix: str) -> str:
    return next((k for k in s["ar"] if k.startswith(suffix + "_")), suffix)


def parse_area(label) -> float | None:
    """Decimal-comma area label -> m²; None when invalid (left unrepaired)."""
    t = str(label).strip() if label is not None else ""
    return float(t.replace(",", ".")) if VALID_AREA.fullmatch(t) else None


@lru_cache(maxsize=2)
def storeys(path: str) -> tuple:
    out = []
    for st in model(path).by_type("IfcBuildingStorey"):
        kids = [o for r in st.IsDecomposedBy for o in r.RelatedObjects]
        cont = [e for r in st.ContainsElements for e in r.RelatedElements]
        types: dict = {}
        for e in cont:
            types[e.is_a()] = types.get(e.is_a(), 0) + 1
        out.append({"id": st.id(), "guid": st.GlobalId, "name": st.Name, "elev_raw": st.Elevation,
                    "spaces": sum(1 for k in kids if k.is_a("IfcSpace")), "contained": len(cont),
                    "types": dict(sorted(types.items(), key=lambda kv: -kv[1]))})
    return tuple(out)


def site_info(path: str) -> dict:
    s = model(path).by_type("IfcSite")[0]
    loc = s.ObjectPlacement.RelativePlacement.Location.Coordinates
    return {"id": s.id(), "loc_id": s.ObjectPlacement.RelativePlacement.Location.id(), "loc": tuple(loc),
            "ref_elev": s.RefElevation}


def project_info(path: str) -> dict:
    p = model(path).by_type("IfcProject")[0]
    return {"id": p.id(), "guid": p.GlobalId, "name": p.Name, "phase": p.Phase}


# ---------------------------------------------------------------- geometry (metres, world XY)

@lru_cache(maxsize=None)
def body(path: str, name: str) -> dict:
    """Body mesh of one space: footprint polygon (union of XY triangles), z range, bbox."""
    x = model(path).by_id(space(path, name)["id"])
    st = ifcopenshell.geom.settings()
    st.set("use-world-coords", True)
    sh = ifcopenshell.geom.create_shape(st, x)
    v = np.array(sh.geometry.verts).reshape(-1, 3)
    fa = np.array(sh.geometry.faces).reshape(-1, 3)
    tris = [Polygon(v[t][:, :2]) for t in fa]
    fp = unary_union([t for t in tris if t.area > 1e-12]).buffer(0)
    holes = sum(len(p.interiors) for p in getattr(fp, "geoms", [fp]))
    return {"fp": fp, "zmin": float(v[:, 2].min()), "zmax": float(v[:, 2].max()), "bbox": fp.bounds,
            "holes": holes, "filled_area": unary_union([Polygon(p.exterior) for p in getattr(fp, "geoms", [fp])]).area}


def bbox_area(b) -> float:
    return (b[2] - b[0]) * (b[3] - b[1])


def footprint_curve_area(path: str, name: str) -> float | None:
    """Second method: the space's FootPrint polyline, placed in world coordinates, as a polygon (m²)."""
    x = model(path).by_id(space(path, name)["id"])
    rep = next((r for r in x.Representation.Representations if r.RepresentationIdentifier == "FootPrint"), None)
    if rep is None:
        return None
    m = up.get_local_placement(x.ObjectPlacement)
    k = length_scale(path)
    polys = []
    for item in rep.Items:
        for c in getattr(item, "Elements", [item]):
            if c.is_a("IfcPolyline"):
                pts = np.array([list(p.Coordinates) + [0.0] * (3 - len(p.Coordinates)) for p in c.Points])
                w = (m @ np.c_[pts, np.ones(len(pts))].T).T[:, :2] * k
                polys.append(Polygon(w))
    return unary_union(polys).area if polys else None


# ---------------------------------------------------------------- workbook

@lru_cache(maxsize=2)
def workbook_rows(path: str, sheet: str) -> tuple:
    """((row, {col letter: value}), ...) for non-empty rows."""
    import warnings
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        ws = openpyxl.load_workbook(path)[sheet]  # read_only yields EmptyCell objects without .row
        out = []
        for row in ws.iter_rows():
            vals = {c.column_letter: c.value for c in row if getattr(c, "value", None) not in (None, "")}
            if vals:
                out.append((row[0].row, vals))
    return tuple(out)


def requirement(path: str, sheet: str, code: str) -> tuple | None:
    """Row of the requirement sheet whose column B starts with a property code, e.g. '120'."""
    for r, vals in workbook_rows(path, sheet):
        if str(vals.get("B", "")).startswith(code + "_"):
            return r, vals
    return None
