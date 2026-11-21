"""Single-building analyses for helsinki_graph: heights, centre pin, OSM links, dates, storeys, roof geometry."""
import re

from ..core import fmt, has, numbers
from ._helsinki_graph_data import (building_by_address, in_edges, node, node_by_id, out_edges, surfaces,
                                   to_wgs84)

BID_RE = r"BID_[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}"
STREET = (r"katu|tie|kuja|polku|tori|ranta|väylä|kaari|rinne|piha|aukio|puistikko|silta|laituri|portti|"
          r"bulevardi|esplanadi|puistotie|kenttä|mäki|linja|raitti")
ADDR_RE = rf"((?:[A-ZÄÖÅ][a-zäöå]+ )?[A-ZÄÖÅ][a-zäöå]*(?:{STREET}))\s+(\d+[a-zA-Z]?)\b"


def resolve(C):
    """(bid, node_id, props) of the building named by BID or street address in the context/question, else None."""
    text = C.q.context + " " + C.q.question
    m = re.search(BID_RE, text)
    cands = [m.group()] if m else []
    if not cands:
        for m in re.finditer(ADDR_RE, text):
            for street in (m.group(1), m.group(1).split()[-1]):
                cands = building_by_address(C.path, f"{street} {m.group(2)}")
                if cands:
                    break
            if cands:
                break
    if not cands:
        return None
    n = node(C.db, cands[0])
    return (cands[0], n[0], n[2]) if n else None


def _loc(bid, fields):
    return f"table nodes, original_id={bid}, properties_json: {', '.join(fields)}"


def label(p):
    return f"{p.get('katuosoite') or p.get('addr_street') or 'no street address'} ({p['id']})"


def height(C, b):
    bid, _, p = b
    f = ["measured_height", "measured_height_uom", "highestroof", "lowestroof", "groundlevel",
         "brec_buildingheightnn", "buildingheightnn", "bbox_min_z", "bbox_max_z", "osm_height", "description"]
    got = {k: p[k] for k in f if p.get(k) not in (None, "")}
    t = C.R.ev(C.sid, _loc(bid, [k for k in got if k != "description"]),
               f"measured_height={p.get('measured_height')}, highestroof={p.get('highestroof')}, "
               f"groundlevel={p.get('groundlevel')}")
    mh = p.get("measured_height")
    if mh is None:
        C.R.fact(f"Building {label(p)}: no measured_height is stored (missing, not zero) [{t}].")
    else:
        C.R.fact(f"Recorded building height of {label(p)}: measured_height = {mh} m "
                 f"(unit {p.get('measured_height_uom', 'not stated')}); the record description reads "
                 f"\"{p.get('description', '')}\" [{t}].")
    hr, gl = p.get("highestroof"), p.get("groundlevel")
    if hr not in (None, "") and gl not in (None, ""):
        C.R.fact(f"Stored roof and ground levels: HighestRoof = {hr}, LowestRoof = {p.get('lowestroof')}, "
                 f"GroundLevel = {gl}, BREC_BuildingHeightNN = {p.get('brec_buildingheightnn', p.get('buildingheightnn'))}; "
                 f"HighestRoof - GroundLevel = {fmt(float(hr) - float(gl), 2)} m"
                 f"{', which equals measured_height' if mh is not None and abs(float(hr) - float(gl) - mh) < 0.006 else ''}. "
                 f"Envelope z range {p.get('bbox_min_z')} to {p.get('bbox_max_z')} m [{t}].")
    for x in numbers(C.q.question):
        hits = [k for k, v in got.items() if k != "description" and _num(v) == x]
        if hits and (mh is None or x != mh):
            C.R.fact(f"The value {x:g} in the question is the stored {', '.join(hits)} value: a roof level on the "
                     f"same vertical scale as GroundLevel = {gl} (an elevation, not a height above ground). "
                     f"Height above ground is the recorded measured_height = {mh} m [{t}].")
    if p.get("osm_height") not in (None, ""):
        C.R.fact(f"OSM enrichment also carries osm_height = {p['osm_height']} m (a separate OSM value) [{t}].")
    C.gnote(r"reported heights")


def _num(v):
    try:
        return float(v)
    except (TypeError, ValueError):
        return None


def coords(C, b):
    bid, _, p = b
    x, y = p["center_x"], p["center_y"]
    lon, lat = to_wgs84(x, y)
    loc = p.get("location") or {}
    crs = (loc.get("crs") or {})
    t = C.R.ev(C.sid, _loc(bid, ["center_x", "center_y", "location"]),
               f"stored centre E {x}, N {y} (EPSG:3879); location srid {crs.get('srid')} {crs.get('name')}")
    C.R.fact(f"Stored centre of {label(p)}: center_x = {x}, center_y = {y} (EPSG:3879 easting, northing in metres) "
             f"[{t}]. Transformed to WGS84 (pyproj, EPSG:3879 -> EPSG:4326, x/y order): longitude {lon:.6f}, "
             f"latitude {lat:.6f} (lon, lat = {lon:.6f}, {lat:.6f}; about {lat:.5f} N, {lon:.5f} E).")
    if loc:
        C.R.fact(f"The location property is a Neo4j point with the same numbers {loc.get('coordinates')} and "
                 f"crs srid {crs.get('srid')} name \"{crs.get('name')}\": that is Neo4j's generic cartesian point "
                 f"type, not a geographic CRS; the numbers are EPSG:3879 metres, not degrees [{t}].")
    bx = (p["bbox_min_x"] + p["bbox_max_x"]) / 2, (p["bbox_min_y"] + p["bbox_max_y"]) / 2
    if abs(bx[0] - x) < 0.01 and abs(bx[1] - y) < 0.01:
        C.R.note("The stored centre equals the midpoint of the building's bbox envelope (bbox_min/max x, y), so it "
                 "is an envelope centre, not a footprint centroid or entrance.")
    ds = C.dataset()
    if ds:
        tag = C.R.ev(C.sid, "table nodes, label Dataset, properties_json.crs", f"crs = {ds.get('crs')}")
        C.R.note(f"Dataset node crs = {ds.get('crs')} [{tag}].")
    C.pnote("original_properties", r"Neo4j points")
    C.gnote(r"Projected coordinates use EPSG:3879")


def osm_links(C, b):
    bid, nid, p = b
    links = out_edges(C.db, nid, "ENRICHED_BY")
    if not links:
        C.R.fact(f"Building {label(p)} has no outgoing ENRICHED_BY edge (no OSM enrichment link).")
    for end, ep in links:
        oid, labs, op = node_by_id(C.db, end)
        refs = in_edges(C.db, end, "ENRICHED_BY")
        starts = sorted({s for s, _ in refs})
        t1 = C.R.ev(C.sid, f"table edges, relationship_type=ENRICHED_BY, start {bid} -> end {oid}",
                    f"match_type={ep.get('match_type')}, is_primary={ep.get('is_primary')}, "
                    f"jaccard={round(ep.get('jaccard', 0), 4)}")
        t2 = C.R.ev(C.sid, f"table edges, relationship_type=ENRICHED_BY, end_node_id of {oid}",
                    f"{len(refs)} ENRICHED_BY edges from {len(starts)} distinct Building records")
        others = []
        for s in starts:
            so, _, sp = node_by_id(C.db, s)
            e = next(pp for ss, pp in refs if ss == s)
            others.append(f"{sp.get('katuosoite') or '(no address)'} {so} (is_primary={e.get('is_primary')}, "
                          f"jaccard={round(e.get('jaccard', 0), 4)})")
        verdict = "exclusive (only this building points to it)" if len(starts) == 1 else \
            f"shared, not exclusive: {len(starts)} distinct CityGML Building records point to it"
        C.R.fact(f"{label(p)} is linked by ENRICHED_BY to {oid} ({'/'.join(labs[1:])}, name "
                 f"\"{op.get('name', '')}\"); edge match_type = {ep.get('match_type')}, is_primary = "
                 f"{ep.get('is_primary')}, jaccard = {round(ep.get('jaccard', 0), 4)}, overlap_ratio = "
                 f"{round(ep.get('overlap_ratio', 0), 4)} [{t1}].")
        C.R.fact(f"{oid} is {verdict} [{t2}]: " + "; ".join(others) + ".")
    if "osm_shared" in p or "osm_match_type" in p:
        t = C.R.ev(C.sid, _loc(bid, ["osm_match_type", "osm_match_count", "osm_shared", "osm_best_jaccard"]),
                   f"osm_match_type={p.get('osm_match_type')}, osm_shared={p.get('osm_shared')}")
        C.R.fact(f"Building-side match metadata: osm_match_type = {p.get('osm_match_type')}, osm_match_count = "
                 f"{p.get('osm_match_count')} (OSM objects linked from this building), osm_shared = "
                 f"{p.get('osm_shared')}, osm_best_jaccard = {p.get('osm_best_jaccard')} [{t}].")
    C.gnote(r"distinct endpoints")
    C.gnote(r"one-to-one")


def dates(C, b):
    bid, _, p = b
    f = [k for k in ("valmistunut", "creation_date", "integration_date", "osm_start_date", "rakennuksen_tila")
         if p.get(k) not in (None, "")]
    t = C.R.ev(C.sid, _loc(bid, f), ", ".join(f"{k}={p[k]}" for k in f))
    if p.get("valmistunut"):
        C.R.fact(f"Recorded completion date of {label(p)}: Valmistunut (completed) = {p['valmistunut']} [{t}].")
    else:
        C.R.fact(f"{label(p)} has no Valmistunut (completion date) property; it is missing, not a date [{t}].")
    C.R.fact(f"Other dates on the record are processing dates, not completion: creation_date = "
             f"{p.get('creation_date')} (CityGML record creation), integration_date = {p.get('integration_date')} "
             f"(integration step by {p.get('integrating_person', 'n/a')}); building status rakennuksen_tila = "
             f"{p.get('rakennuksen_tila', 'not stored')} [{t}].")
    for y in re.findall(r"\b(1[89]\d\d|20\d\d)\b", C.q.question):
        hit = [k for k in f if str(p[k]).startswith(y)]
        if hit:
            C.R.fact(f"The year {y} in the question matches {', '.join(hit)} = "
                     f"{', '.join(str(p[k]) for k in hit)}, not the completion date [{t}].")
    C.gnote(r"construction/processing dates")


def storeys(C, b):
    bid, _, p = b
    f = [k for k in ("kerroksia", "storeys_above_ground", "osm_building_levels") if p.get(k) not in (None, "")]
    t = C.R.ev(C.sid, _loc(bid, f), ", ".join(f"{k}={p[k]}" for k in f))
    if p.get("kerroksia") not in (None, ""):
        C.R.fact(f"CityGML attribute Kerroksia (number of storeys) for {label(p)} = {p['kerroksia']} "
                 f"(i.e. {fmt(float(p['kerroksia']), 0)} storeys) [{t}].")
    if p.get("storeys_above_ground") not in (None, ""):
        C.R.fact(f"CityGML storeys_above_ground = {p['storeys_above_ground']} [{t}].")
    if p.get("osm_building_levels") not in (None, ""):
        C.R.fact(f"OSM enrichment value osm_building_levels (OSM building:levels) = {p['osm_building_levels']}; it "
                 f"comes from the linked OSM object, a different source from the CityGML attribute [{t}].")
        links = [node_by_id(C.db, e) for e, _ in out_edges(C.db, b[1], "ENRICHED_BY")]
        for oid, _, op in links:
            n = len({s for s, _ in in_edges(C.db, node(C.db, oid)[0], "ENRICHED_BY")})
            if n > 1:
                t2 = C.R.ev(C.sid, f"table edges, relationship_type=ENRICHED_BY, end_node_id of {oid}",
                            f"{oid} is linked from {n} Building records")
                C.R.fact(f"The OSM object {oid} (\"{op.get('name', '')}\", building:levels = "
                         f"{op.get('osm_building_levels')}) is shared by {n} CityGML Building records, so its level "
                         f"count describes the OSM object, not necessarily this one building [{t2}].")
    if not f:
        C.R.fact(f"No storey count is stored for {label(p)} [{t}].")
    C.pnote("original_properties", r"osm_\*")
    C.gnote(r"Source identity, match metadata")


def roof(C, b):
    bid, nid, p = b
    st = "RoofSurface"
    for k in ("WallSurface", "GroundSurface"):
        if has(C.q.question + " " + C.q.context, k.lower().replace("surface", r" ?surface")):
            st = k
    lod = (re.search(r"lod ?(\d)", C.q.context + " " + C.q.question, re.I) or [None, None])[1]
    ss = surfaces(C.db, nid, st, lod)
    if not ss:
        C.R.fact(f"No {st} geometry branch is exported for {label(p)} in this projection (geometry is supplied "
                 f"only for the declared building subset).")
        C.gnote(r"Missing exported geometry")
        return
    for i, s in enumerate(ss, 1):
        sp = s["props"]
        t = C.R.ev(C.sid, f"table nodes, BoundarySurface original_id={s['original_id']}, ring pos_list via "
                          f"HAS_POLYGON/HAS_EXTERIOR_RING", f"{st} {i}: stored area={sp.get('area')}, "
                          f"roofpitch={sp.get('roofpitch')}, 3D area {fmt(s['area3d'], 2)} m2")
        C.R.fact(f"{st} {i} (faceuuid {sp.get('faceuuid', '?')}, LoD{sp.get('lod')}): area from 3D ring coordinates "
                 f"= {fmt(s['area3d'], 4)} m2 (≈ {fmt(s['area3d'], 1)} m2); horizontal plan projection = "
                 f"{fmt(s['plan'], 4)} m2 (≈ {fmt(s['plan'], 1)} m2); tilt above horizontal from the plane normal "
                 f"= {fmt(s['tilt'], 2)}° (≈ {fmt(s['tilt'], 1)}°); stored fields: area = {sp.get('area')}, "
                 f"roofpitch = {sp.get('roofpitch')}, rooforientation = {sp.get('rooforientation')}; "
                 f"{s['rings']} ring(s), {s['holes']} interior hole(s) [{t}].")
        if sp.get("area") and abs(float(sp["area"]) - s["area3d"]) > 0.01 * s["area3d"] + 0.1:
            C.R.fact(f"{st} {i}: the stored area field ({sp['area']}) differs from the coordinate-derived area "
                     f"({fmt(s['area3d'], 1)} m2)" + (f"; the surface has {s['rings'] - s['holes']} polygons and the "
                     f"stored value does not cover them all" if s['rings'] - s['holes'] > 1 else "") +
                     "; use the coordinate-derived value.")
    a3, pl = sum(s["area3d"] for s in ss), sum(s["plan"] for s in ss)
    stored = [float(s["props"]["area"]) for s in ss if s["props"].get("area")]
    C.R.fact(f"Total {st} surface area from 3D coordinates ({len(ss)} surfaces, LoD{lod or 'any'}, holes excluded) "
             f"= {fmt(a3, 4)} m2, reported to 0.1 m2 = {fmt(a3, 1)} m2. Sum of the rounded stored area fields = "
             f"{fmt(sum(stored), 1)} m2 (for comparison only).")
    if has(C.q.question, r"above|plan|horizontal|footprint|underst|from the top|projected"):
        C.R.fact(f"Plan (horizontal) area of these {len(ss)} surfaces = {fmt(pl, 4)} m2 ≈ {fmt(pl, 1)} m2. It "
                 f"understates the sloping 3D area by {fmt(a3 - pl, 1)} m2 = (3D - plan) / 3D = "
                 f"{fmt((a3 - pl) / a3 * 100, 1)}% of the sloping area (equivalently the sloping area is "
                 f"{fmt((a3 - pl) / pl * 100, 1)}% larger than the plan area).")
    if has(C.q.question, r"tilt|pitch|angle|slope"):
        pitches = sorted({s["props"].get("roofpitch") for s in ss if s["props"].get("roofpitch")})
        C.R.fact("Tilt above horizontal (from 3D plane normals): " +
                 "; ".join(f"surface {i} = {fmt(s['tilt'], 1)}°" for i, s in enumerate(ss, 1)) +
                 f". The stored roofpitch value(s) {', '.join(pitches) or 'n/a'} do not equal these tilts, so the "
                 f"stored field cannot be copied as tilt above horizontal" +
                 (f" (90° minus the stored {pitches[0]} = {fmt(90 - float(pitches[0]), 1)}°, so the stored value "
                  f"appears to use a different reference)." if len(pitches) == 1 and
                  abs(90 - float(pitches[0]) - ss[0]["tilt"]) < 1 else "."))
    share = re.search(r"(\d+(?:\.\d+)?)\s*%", C.q.question)
    dens = re.search(r"(\d+(?:\.\d+)?)\s*w(?:p)?\b[^.?]*?(?:per|/)\s*(?:square met|m2|m²)", C.q.question, re.I)
    if share and dens:
        f, d = float(share.group(1)) / 100, float(dens.group(1))
        kwp = a3 * f * d / 1000
        C.R.fact(f"Hypothetical peak capacity = 3D roof area {fmt(a3, 4)} m2 x {share.group(1)}% usable x "
                 f"{dens.group(1)} Wp/m2 = {fmt(a3 * f, 2)} m2 of panel x {dens.group(1)} Wp/m2 = "
                 f"{fmt(kwp * 1000, 1)} Wp = {fmt(kwp, 2)} kWp (≈ {fmt(kwp, 1)} kWp). This is installed peak "
                 f"capacity under the stated assumptions, not an energy generation (kWh) forecast.")
    C.gnote(r"pos_list contains")
    C.gnote(r"Keep surface type and LoD explicit")
    C.gnote(r"different explicit definition")


def profile(C, b):
    bid, nid, p = b
    keys = [k for k in ("katuosoite", "kayttotarkoitus", "measured_height", "kerroksia", "valmistunut",
                        "center_x", "center_y", "osm_name", "osm_building") if p.get(k) not in (None, "")]
    t = C.R.ev(C.sid, _loc(bid, keys), f"Building record {bid}")
    C.R.fact(f"Building {bid}: " + "; ".join(f"{k} = {p[k]}" for k in keys) +
             f"; ENRICHED_BY links = {len(out_edges(C.db, nid, 'ENRICHED_BY'))}, HAS_POI links = "
             f"{len(out_edges(C.db, nid, 'HAS_POI'))} [{t}].")
