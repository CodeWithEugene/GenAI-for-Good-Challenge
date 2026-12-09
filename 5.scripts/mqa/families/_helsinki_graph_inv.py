"""Inventory-level and single-OSM-object analyses for helsinki_graph."""
import json
import math
import re
import statistics
from collections import Counter, defaultdict
from functools import lru_cache

from ..core import fmt, has, norm
from ._helsinki_graph_data import (con, edge_stats, env_area, label_counts, label_records, node, osm_tags,
                                   out_edges)

OSM_RE = r"\b(node|way|relation)s?((?:(?:[/ ]+|,\s*|\s+and\s+)\d{2,})+)"
INTEREST = ("access", "fee", "opening_hours", "operator", "covered", "capacity", "protect_class", "protected",
            "boundary", "designation", "leisure", "natural", "landuse", "amenity")


def _lab_loc(label, extra=""):
    return f"table nodes, labels_json contains exact label {label}{extra}"


# ---------- Building inventory ----------

def bld_count(C):
    B = label_records(C.path, "Building")
    keys = [p.get("source_gml_id") or p["id"] for _, p in B]
    dup = Counter(keys)
    syn = [p for _, p in B if p.get("source_gml_id")]
    t = C.R.ev(C.sid, _lab_loc("Building"), f"{len(B)} Building-labelled nodes")
    t2 = C.R.ev(C.sid, _lab_loc("Building", ", properties_json source_gml_id else id"),
                f"{len(set(keys))} distinct normalised CityGML IDs")
    C.R.fact(f"Building inventory (nodes whose labels include exactly 'Building'): {len(B)} records [{t}].")
    C.R.fact(f"Distinct original CityGML IDs, normalised as source_gml_id when present otherwise id: "
             f"{len(set(keys))} [{t2}]. {len(syn)} records carry source_gml_id (id_synthesized = true); "
             f"{sum(v - 1 for v in dup.values() if v > 1)} records repeat an ID already used, e.g. "
             f"{syn[0]['id']} -> {syn[0]['source_gml_id']}." if syn else "")
    oth = label_counts(C.path)
    C.R.fact(f"Other labels are separate: OsmBuilding = {oth.get('OsmBuilding', 0)}, OsmFeature = "
             f"{oth.get('OsmFeature', 0)} nodes (not Building records).")
    C.gnote(r"Exact label membership")
    rep = sum(v - 1 for v in dup.values() if v > 1)
    C.R.answer(f"The building inventory has {len(B):,} Building-labelled records, which represent {len(set(keys)):,} "
               f"distinct original CityGML IDs when source_gml_id is used where present and id otherwise." +
               (f" The difference is {rep:,} records whose normalised ID repeats another record's ID (for example "
                f"synthesized ids carrying a source_gml_id)." if rep else ""))


def bld_enrich(C):
    n_b = len(label_records(C.path, "Building"))
    n, s, e, by = edge_stats(C.path, "ENRICHED_BY")
    t = C.R.ev(C.sid, "table edges, relationship_type=ENRICHED_BY",
               f"{n} edges, {s} distinct start Buildings, {e} distinct end OSM nodes")
    C.R.fact(f"ENRICHED_BY join: {n} link rows (edges); {s} distinct CityGML Building records (start nodes); "
             f"{e} distinct OSM objects (end nodes) [{t}].")
    C.R.fact(f"Buildings with at least one OSM enrichment link = {s} of {n_b} Building records = "
             f"{fmt(s / n_b * 100, 2)}%; {n_b - s} Building records have none [{t}].")
    C.R.fact("Links by OSM target label: " + "; ".join(
        f"{'/'.join(x for x in json.loads(k) if x not in ('Entity', 'OsmFeature'))} = {v}" for k, v in by.most_common()) +
             ". Links exceed both object counts because one building can link several OSM objects and one OSM "
             "object can be linked from several buildings.")
    C.gnote(r"distinct endpoints")
    C.gnote(r"one-to-one")
    labs = {"/".join(x for x in json.loads(k) if x not in ("Entity", "OsmFeature")): v for k, v in by.items()}
    split = _join([f"{v:,} to {k}" for k, v in sorted(labs.items(), key=lambda kv: -kv[1])])
    if has(C.q.question, r"percent|%|at least one|share|proportion"):
        C.R.answer(f"{s:,} of the {n_b:,} CityGML Building records ({fmt(s / n_b * 100, 2)}%) have at least one OSM "
                   f"enrichment (ENRICHED_BY) link. The join itself has {n:,} links, which is a link count, not a "
                   f"building count, because a building can have several links.")
    else:
        C.R.answer(f"The {n:,} ENRICHED_BY rows are {n:,} links ({split}), and they connect {s:,} distinct CityGML "
                   f"Building records to {e:,} distinct OSM objects.")
        C.R.answer("The three counts differ because one building can link several OSM objects and one OSM object "
                   "can be linked from several buildings.")


def _join(xs):
    xs = list(xs)
    return xs[0] if len(xs) == 1 else ", ".join(xs[:-1]) + " and " + xs[-1]


def bld_height(C):
    B = label_records(C.path, "Building")
    v = [float(p["measured_height"]) for _, p in B if p.get("measured_height") not in (None, "")]
    uom = Counter(p.get("measured_height_uom") for _, p in B if p.get("measured_height") not in (None, ""))
    t = C.R.ev(C.sid, _lab_loc("Building", ", properties_json.measured_height"),
               f"{len(v)} values, mean {fmt(statistics.fmean(v), 2)} m, {len(B) - len(v)} missing")
    C.R.fact(f"Mean recorded building height (measured_height, unit {', '.join(map(str, uom))}) over the "
             f"{len(v)} Building records that have it = {fmt(statistics.fmean(v), 4)} m ≈ "
             f"{fmt(statistics.fmean(v), 2)} m; {len(B) - len(v)} of {len(B)} records have no measured_height and "
             f"are excluded, not counted as zero (range {min(v)} to {max(v)} m) [{t}].")
    C.gnote(r"Missing properties are not zero")
    C.gnote(r"reported heights")
    miss = len(B) - len(v)
    C.R.answer(f"The average recorded building height (measured_height) is {fmt(statistics.fmean(v), 2)} m across "
               f"the {len(v):,} Building records that have a value. {miss:,} of the {len(B):,} records have no "
               f"recorded height and were left out rather than counted as zero.")


def dataset_bbox(C):
    ds = C.dataset()
    B = [p for _, p in label_records(C.path, "Building")]
    mn = [min(p[k] for p in B) for k in ("bbox_min_x", "bbox_min_y", "bbox_min_z")]
    mx = [max(p[k] for p in B) for k in ("bbox_max_x", "bbox_max_y", "bbox_max_z")]
    inside = sum(ds["bbox_min_x"] <= p["bbox_min_x"] and p["bbox_max_x"] <= ds["bbox_max_x"] and
                 ds["bbox_min_y"] <= p["bbox_min_y"] and p["bbox_max_y"] <= ds["bbox_max_y"] for p in B)
    cin = sum(ds["bbox_min_x"] <= p["center_x"] <= ds["bbox_max_x"] and
              ds["bbox_min_y"] <= p["center_y"] <= ds["bbox_max_y"] for p in B)
    t = C.R.ev(C.sid, "table nodes, label Dataset, properties_json bbox_min_x..bbox_max_z",
               f"Dataset bbox x {ds['bbox_min_x']}-{ds['bbox_max_x']}, y {ds['bbox_min_y']}-{ds['bbox_max_y']}")
    t2 = C.R.ev(C.sid, _lab_loc("Building", ", properties_json bbox_min_x/y/z, bbox_max_x/y/z"),
                f"records span x {mn[0]}-{mx[0]}, y {mn[1]}-{mx[1]}")
    C.R.fact(f"Dataset node bbox (EPSG:3879): x {ds['bbox_min_x']} to {ds['bbox_max_x']}, y {ds['bbox_min_y']} to "
             f"{ds['bbox_max_y']}, z {ds['bbox_min_z']} to {ds['bbox_max_z']}: only "
             f"{fmt(ds['bbox_max_x'] - ds['bbox_min_x'], 2)} m x {fmt(ds['bbox_max_y'] - ds['bbox_min_y'], 2)} m [{t}].")
    C.R.fact(f"Actual envelope of all {len(B)} Building records: x {mn[0]} to {mx[0]}, y {mn[1]} to {mx[1]} "
             f"({fmt(mx[0] - mn[0], 1)} m x {fmt(mx[1] - mn[1], 1)} m), z {mn[2]} to {mx[2]} m [{t2}].")
    C.R.fact(f"Verdict: No. Only {inside} of {len(B)} Building envelopes lies fully inside the Dataset bbox "
             f"({cin} stored centres fall inside it), so the Dataset bbox cannot frame the records; use the "
             f"envelope computed from the records instead [{t}][{t2}].")
    C.gnote(r"envelope coordinates")
    if inside == len(B):
        C.R.answer(f"Yes. All {len(B):,} Building envelopes lie inside the Dataset node's bounding box (x "
                   f"{ds['bbox_min_x']} to {ds['bbox_max_x']}, y {ds['bbox_min_y']} to {ds['bbox_max_y']} in EPSG:3879).")
        return
    C.R.answer(f"No. The Dataset node's bounding box spans only {fmt(ds['bbox_max_x'] - ds['bbox_min_x'], 2)} m by "
               f"{fmt(ds['bbox_max_y'] - ds['bbox_min_y'], 2)} m (x {ds['bbox_min_x']} to {ds['bbox_max_x']}, y "
               f"{ds['bbox_min_y']} to {ds['bbox_max_y']} in EPSG:3879) and fully contains only {inside:,} of the "
               f"{len(B):,} Building envelopes.")
    C.R.answer(f"The records actually span x {mn[0]} to {mx[0]} and y {mn[1]} to {mx[1]} (about "
               f"{fmt((mx[0] - mn[0]) / 1000, 1)} km by {fmt((mx[1] - mn[1]) / 1000, 1)} km), so fit the map to an "
               f"envelope computed from the Building records instead.")


# ---------- label inventories (OsmRoad, OsmVegetation, ...) ----------

def find_labels(C):
    known = set(label_counts(C.path))
    text = C.q.context + " " + C.q.question
    labs = [w for w in re.findall(r"\b(Osm[A-Z]\w+|Building)\b", text) if w in known]
    words = {"OsmRoad": r"\broad", "OsmVegetation": r"vegetation", "OsmFurniture": r"furniture",
             "OsmPOI": r"\bpoi", "OsmLandUse": r"land ?use", "OsmWater": r"\bwater"}
    labs += [k for k, pat in words.items() if has(C.q.question, pat) and k in known]
    return list(dict.fromkeys(labs))


def label_inventory(C, label):
    recs = label_records(C.path, label)
    types = Counter(p.get("osm_type") for _, p in recs)
    t = C.R.ev(C.sid, _lab_loc(label, ", grouped by properties_json.osm_type"),
               f"{len(recs)} {label} records: " + ", ".join(f"{k} {v}" for k, v in types.most_common()))
    C.R.fact(f"{label} inventory (exact label): {len(recs)} records [{t}]. By OSM element type: " +
             ", ".join(f"{k} records = {types.get(k, 0)}" for k in ("node", "way", "relation")) + ".")
    q = norm(C.q.question)
    want_type = next((k for k in ("node", "way", "relation") if re.search(rf"\b{k}s?\b", q)), None)
    m = re.search(r"tagged\s+(?:as\s+)?[\"']?([a-z_:]+(?:=[a-z_:]+)?)", q) or re.search(r"\b([a-z]+:?[a-z_]*=[a-z_]+)\b", q)
    done = False
    if m:
        done = tag_count(C, label, recs, m.group(1), want_type) or done
    if has(C.q.question, r"(separate|distinct|individual) (roads|streets)|number of (roads|streets)|counterexample"):
        done = road_split(C, label, recs, types) or done
    if label == "OsmVegetation" or has(C.q.question, r"\btrees?\b"):
        done = tree_check(C, label, recs, types) or done
    C.gnote(r"Exact label membership")
    C.gnote(r"not a new municipal survey")
    C.anote(r"not the complete upstream|current city census")
    if not done and has(C.q.question, r"how many|break.*down|count|records|inventory"):
        C.R.answer(f"The {label} inventory (records with the exact {label} label) has {len(recs):,} records: "
                   f"{types.get('node', 0):,} OSM nodes, {types.get('way', 0):,} ways and "
                   f"{types.get('relation', 0):,} relations.")


def tag_count(C, label, recs, tag, want_type):
    key, _, val = tag.rpartition("=") if "=" in tag else ("", "", tag)
    hits, keys = [], Counter()
    for o, p in recs:
        if want_type and p.get("osm_type") != want_type:
            continue
        for k, v in osm_tags(p).items():
            if str(v) == val and (not key or k == key):
                hits.append(o)
                keys[k] += 1
                break
    kdesc = ", ".join(f"{k}={val}" for k in keys) or f"={val}"
    t = C.R.ev(C.sid, _lab_loc(label, f", osm_type={want_type or 'any'}, properties_json osm_{kdesc}"),
               f"{len(hits)} {label} {want_type or ''} records tagged {kdesc}")
    C.R.fact(f"{label} {want_type + ' ' if want_type else ''}records tagged {kdesc} in this snapshot: {len(hits)} [{t}]. This counts "
             f"OSM records in the extract, not verified working objects on the ground.")
    if len(keys) != 1:
        return False
    C.R.answer(f"There are {len(hits):,} {label} {want_type + ' ' if want_type else ''}records tagged {kdesc} in "
               f"this extract. That is a snapshot count of mapped OSM records, not a verified count of every "
               f"working object on the ground.")
    return True


def road_split(C, label, recs, types):
    names = defaultdict(list)
    name, ids = None, []
    for o, p in recs:
        if p.get("osm_type") == "way" and p.get("name"):
            names[p["name"]].append(o)
    if names:
        name, ids = max(names.items(), key=lambda kv: (len(kv[1]), kv[0]))
        t = C.R.ev(C.sid, _lab_loc(label, f", osm_type=way, properties_json.name={name}"),
                   f"{len(ids)} separate way records named {name}")
        C.R.fact(f"Counterexample: the single street \"{name}\" is stored as {len(ids)} separate OsmRoad way "
                 f"records (e.g. {', '.join(sorted(ids)[:3])}), so one road is many records [{t}].")
    nodes = Counter(osm_tags(p).get("highway") for _, p in recs if p.get("osm_type") == "node")
    if types.get("node"):
        top = ", ".join(f"highway={k} {v}" for k, v in nodes.most_common(3) if k)
        t = C.R.ev(C.sid, _lab_loc(label, ", osm_type=node, properties_json.osm_highway"),
                   f"{types['node']} node records, e.g. {top}")
        C.R.fact(f"{types['node']} of the records are OSM nodes (points such as {top}), not road segments; "
                 f"{types.get('relation', 0)} are relations [{t}]. So the record count is not a count of separate roads.")
    if len(ids) < 2 and not types.get("node"):
        return False
    parts = []
    if len(ids) > 1:
        parts.append(f"the single street {name} is stored as {len(ids):,} separate way records")
    if types.get("node"):
        k, v = next(((k, v) for k, v in nodes.most_common() if k), (None, 0))
        parts.append(f"{types['node']:,} records are point nodes rather than road segments" +
                     (f" (including {v:,} highway={k} nodes)" if k else ""))
    C.R.answer(f"No. The {len(recs):,} {label} records are OSM elements, not separate roads: for example, "
               f"{_join(parts)}, and {types.get('relation', 0):,} records are relations.")
    return True


@lru_cache(maxsize=2)
def tree_labels(path):
    return con(path).execute("SELECT labels_json, count(*) FROM nodes WHERE json_extract(properties_json, "
                             "'$.osm_natural')='tree' GROUP BY 1").fetchall()


def tree_check(C, label, recs, types):
    trees = Counter()
    for lj, k in tree_labels(C.path):
        trees["/".join(x for x in json.loads(lj) if x not in ("Entity", "OsmFeature")) or "OsmFeature"] += k
    inv = sum(1 for _, p in recs if p.get("osm_natural") == "tree")
    nat = Counter(p.get("osm_natural") or p.get("osm_landuse") or p.get("osm_leisure") for _, p in recs)
    t = C.R.ev(C.sid, _lab_loc(label, ", properties_json osm_natural/osm_landuse/osm_leisure"),
               ", ".join(f"{k} {v}" for k, v in nat.most_common(4)))
    C.R.fact(f"{label} records by natural/landuse/leisure tag value: " +
             ", ".join(f"{k} = {v}" for k, v in nat.most_common(6)) + f"; natural=tree records under {label} = "
             f"{inv} [{t}].")
    for lab, n in trees.items():
        if lab != label:
            t2 = C.R.ev(C.sid, _lab_loc(lab, ", properties_json.osm_natural=tree"), f"{n} natural=tree nodes")
            C.R.fact(f"Individually mapped trees (natural=tree) sit under a different label: {n} {lab} node "
                     f"records [{t2}]. So the {label} record count is not a tree count.")
    if inv or not has(C.q.question, r"\btrees?\b"):
        return False
    top = _join([k for k, _ in nat.most_common(3) if k])
    shape = "mapped vegetation areas (OSM ways and relations)" if not types.get("node") else "mapped vegetation features"
    C.R.answer(f"The {label} inventory has {len(recs):,} records ({types.get('way', 0):,} ways, "
               f"{types.get('relation', 0):,} relations and {types.get('node', 0):,} nodes), which are {shape} such "
               f"as {top}, not individual trees.")
    other = [(lab, n) for lab, n in trees.items() if lab != label]
    if len(other) == 1:
        C.R.answer(f"Individually mapped trees (natural=tree) are a separate set of {other[0][1]:,} {other[0][0]} "
                   f"records, and even those are mapped OSM objects rather than a tree census.")
    return True


# ---------- single OSM objects ----------

def find_objects(C, text):
    """OSM ids named as 'osm:relation/1', 'relation 1' or 'relations 1 and 2' (several numbers per type word)."""
    ids = []
    for m in re.finditer(OSM_RE, text, re.I):
        for num in re.findall(r"\d+", m.group(2)):
            oid = f"osm:{m.group(1).lower()}/{num}"
            if oid not in ids:
                ids.append(oid)
    return ids


def osm_object(C, oid, building=None):
    n = node(C.db, oid)
    if not n:
        t = C.R.ev(C.sid, f"table nodes, original_id={oid}", "no node with this original_id")
        C.R.fact(f"{oid} is not present in this projection [{t}].")
        return
    nid, labs, p = n
    tags = osm_tags(p)
    t = C.R.ev(C.sid, f"table nodes, original_id={oid}, properties_json (osm_* and other_tags)",
               "tags " + ", ".join(f"{k}={v}" for k, v in list(tags.items())[:5]))
    C.R.fact(f"{oid} (labels {'/'.join(labs)}, name \"{p.get('name', '')}\"): tags " +
             ", ".join(f"{k}={v}" for k, v in tags.items()) +
             f"; matched = {str(p.get('matched')).lower()}, unmatched_reason = {p.get('unmatched_reason', 'none')} [{t}].")
    absent = [k for k in INTEREST if k not in tags]
    q = C.q.question
    if has(q, r"access|public|protect|legal|unrestrict|open to|advertis|free|fee|covered"):
        C.R.fact(f"Not tagged on {oid}: {', '.join(absent)}. Absent tags are unknowns, not negative "
                 f"observations [{t}].")
        if has(q, r"access|public|unrestrict|open to|advertis"):
            acc = tags.get("access")
            C.R.fact(f"Access as tagged on {oid}: " + (f"access={acc} (an OSM access-permission tag)" if acc else
                     "no access tag, and no fee or opening_hours tag, so the record cannot establish unrestricted "
                     "public access") + (f"; operator={tags['operator']}" if tags.get("operator") else "") + f" [{t}].")
        if has(q, r"protect|legal|designat|reserve"):
            C.R.fact(f"No protection-designation tag (protect_class, protected, boundary=protected_area, "
                     f"designation) is recorded on {oid}; an access tag or a maintenance/class tag is not a legal "
                     f"protection status, so legal protection cannot be established from this OSM record [{t}].")
        C.gnote(r"Missing properties are not zero")
        C.gnote(r"not a new municipal survey")
        _access_answer(C, oid, tags)
    if has(q, r"bounding|rectangle|envelope|bbox|map.layout"):
        a = env_area(p)
        tb = C.R.ev(C.sid, f"table nodes, original_id={oid}, properties_json bbox_min_x/y, bbox_max_x/y",
                    f"envelope {fmt(p['bbox_max_x'] - p['bbox_min_x'], 2)} x {fmt(p['bbox_max_y'] - p['bbox_min_y'], 2)} m")
        C.R.fact(f"{oid} bounding rectangle (EPSG:3879): {fmt(p['bbox_max_x'] - p['bbox_min_x'], 2)} m x "
                 f"{fmt(p['bbox_max_y'] - p['bbox_min_y'], 2)} m = {fmt(a, 1)} m2 = {fmt(a / 1e4, 2)} ha. This "
                 f"rectangular envelope is not the actual polygon (green-space) area [{tb}].")
        C.R.answer(f"The bounding rectangle of {_oname(oid)} is {fmt(p['bbox_max_x'] - p['bbox_min_x'], 2)} m by "
                   f"{fmt(p['bbox_max_y'] - p['bbox_min_y'], 2)} m in EPSG:3879, which is {fmt(a / 1e4, 2)} ha.")
        if not out_edges(C.db, nid, "HAS_FOOTPRINT"):
            C.R.note(f"No HAS_FOOTPRINT geometry branch is exported for {oid}, so its true polygon area cannot be "
                     f"computed from this projection.")
            C.gnote(r"Missing exported geometry")
    if building and has(q, r"far|distance|metres|meters|walk|straight"):
        bid, _, bp = building
        d = math.dist((p["center_x"], p["center_y"]), (bp["center_x"], bp["center_y"]))
        tb = C.R.ev(C.sid, f"table nodes, original_id={bid}, properties_json center_x, center_y",
                    f"{bp.get('katuosoite', bid)} centre E {bp['center_x']}, N {bp['center_y']}")
        to = C.R.ev(C.sid, f"table nodes, original_id={oid}, properties_json center_x, center_y",
                    f"centre E {round(p['center_x'], 3)}, N {round(p['center_y'], 3)}")
        C.R.fact(f"Straight-line 2D distance between the stored centres of {oid} ({round(p['center_x'], 3)}, "
                 f"{round(p['center_y'], 3)}) and {bp.get('katuosoite', bid)} ({bp['center_x']}, {bp['center_y']}) "
                 f"in EPSG:3879 = {fmt(d, 4)} m ≈ {fmt(d, 1)} m [{to}][{tb}].")
        C.R.note("A straight-line distance between stored centres is not a walking distance: the projection holds "
                 "no routed path between them, and real walking routes follow streets and paths, so they are "
                 "normally longer.")
        place = bp.get("katuosoite") if bp.get("katuosoite") and "�" not in bp["katuosoite"] else "the building"
        desc = f" ({tags['amenity'].replace('_', ' ')})" if tags.get("amenity") else ""
        C.R.answer(f"The straight-line (2D) distance between the stored centres of {_oname(oid)}{desc} and {place} "
                   f"in EPSG:3879 is {fmt(d, 1)} m.")
        if has(q, r"walk"):
            C.R.answer("No, it should not be quoted as a walking distance: it is a geometric distance between two "
                       "centre points, the projection contains no walking route, and a real walking route along "
                       "streets and paths would normally be longer.")
    if has(q, r"people|cycl|bikes?|brief|candidate|meet|fail"):
        brief(C, oid, tags, t)
    if has(q, r"matched|delete|nonexist|not exist|remove"):
        lab = next((x for x in labs if x.startswith("Osm") and x != "OsmFeature"), "OsmFeature")
        same = sum(1 for _, pp in label_records(C.path, lab) if pp.get("unmatched_reason") == p.get("unmatched_reason"))
        C.R.fact(f"matched={str(p.get('matched')).lower()} with unmatched_reason={p.get('unmatched_reason')} is "
                 f"enrichment match metadata: the matching found no containing CityGML building for this OSM object. "
                 f"It does not say the object is absent; the record still carries its OSM tags. {same} {lab} records "
                 f"share this reason [{t}]. Do not delete it on this basis; verify on the ground or in current OSM.")
        C.gnote(r"match metadata")
        C.gnote(r"Missing properties are not zero")
        C.anote(r"Source extract")
        if p.get("matched") is False and has(q, r"delete|nonexist|not exist|remove"):
            what = tags.get("amenity", "OSM object").replace("_", " ")
            shown = _join([f"{k}={v}" for k, v in tags.items() if k != "type"][:3])
            C.R.answer(f"No. matched=false with unmatched_reason={p.get('unmatched_reason')} is enrichment match "
                       f"metadata: the matching step did not link this OSM object to a containing CityGML building, "
                       f"which is not evidence that the {what} does not exist.")
            C.R.answer(f"The record still carries its OSM tags ({shown}), so it should be checked on the ground or "
                       f"in current OSM rather than deleted.")
    if "fee" in tags and has(q, r"free|fee|charge|cost|brief"):
        C.gnote(r"fee=no")


def brief(C, oid, tags, t):
    q = C.q.question
    m = re.search(r"(\d+)\s+(?:people|persons|cyclists|riders|bikes|bicycles|participants)", q, re.I)
    parts = []
    if m and "capacity" in tags:
        need, cap = int(m.group(1)), tags["capacity"]
        try:
            ok = int(cap) >= need
            parts.append(f"capacity: recorded capacity={cap} {'>=' if ok else '<'} {need} needed -> "
                         f"{'meets' if ok else 'fails'} on recorded capacity (not live free spaces)")
        except ValueError:
            parts.append(f"capacity: recorded capacity={cap} (not numeric)")
    elif m:
        parts.append(f"capacity: no capacity tag recorded -> cannot confirm space for {m.group(1)}")
    if has(q, r"free|fee|charge|cost"):
        fee = tags.get("fee")
        parts.append(f"free of charge: fee={fee} -> " + ("meets (no fee recorded)" if fee == "no" else
                     "fails (fee recorded)" if fee == "yes" else "unknown"))
    if has(q, r"covered|sheltered|roofed"):
        cov = tags.get("covered")
        parts.append(f"covered: covered={cov} -> " + ("fails (recorded as not covered)" if cov == "no" else
                     "meets" if cov == "yes" else "unknown (not tagged)"))
    if parts:
        C.R.fact(f"Brief check for {oid}: " + "; ".join(parts) + f" [{t}].")
    else:
        return
    segs, caveats = [], []
    if m:
        cap = _int(tags.get("capacity"))
        if cap is None:
            segs.append(f"cannot be confirmed for capacity, because no numeric capacity is recorded for {m.group(1)} people")
        else:
            ok = cap >= int(m.group(1))
            segs.append(f"{'meets' if ok else 'fails'} the capacity need, with a recorded capacity of {cap} for "
                        f"{m.group(1)} people")
            caveats.append("the capacity is the mapped number of spaces, not live availability")
    if has(q, r"free|fee|charge|cost"):
        fee = tags.get("fee")
        segs.append("meets the free-of-charge requirement (fee=no)" if fee == "no" else
                    f"fails the free-of-charge requirement (fee={fee})" if fee == "yes" else
                    "cannot be confirmed as free of charge (no fee tag)")
        if fee == "no":
            caveats.append("fee=no records that no fee is charged, not that spaces will be available")
    if has(q, r"covered|sheltered|roofed"):
        cov = tags.get("covered")
        segs.append("fails the covered requirement (covered=no)" if cov == "no" else
                    "meets the covered requirement (covered=yes)" if cov == "yes" else
                    "cannot be confirmed as covered (no covered tag)")
    if len(segs) > 1 and segs[-1].startswith("fails") and not any(s.startswith("fails") for s in segs[:-1]):
        segs[-1] = "but " + segs[-1]
    C.R.answer(f"Based on what is recorded, {_oname(oid)} " + (", ".join(segs[:-1]) + ", " + segs[-1]
                                                              if len(segs) > 1 else segs[0]) + ".")
    if caveats:
        C.R.answer(" ".join(c[0].upper() + c[1:] + "." for c in caveats))


def _int(v):
    try:
        return int(str(v).strip())
    except (TypeError, ValueError):
        return None


def _oname(oid):
    """'osm:relation/123' -> 'OSM relation 123' for answer prose."""
    return "OSM " + oid.split(":", 1)[-1].replace("/", " ")


def _access_answer(C, oid, tags):
    q = C.q.question
    on = _oname(oid)
    prot = [k for k in ("protect_class", "protected", "protection_title", "designation") if k in tags]
    if tags.get("boundary") in ("protected_area", "national_park") or tags.get("leisure") == "nature_reserve":
        prot.append("boundary/leisure")
    main = _join([f"{k}={v}" for k, v in tags.items() if k not in ("type", "access")]) or "no other tags"
    if has(q, r"protect|legal|designat|reserve"):
        if prot:
            return  # a protection tag exists: let the model weigh it
        acc = tags.get("access")
        C.R.answer(f"{on} is tagged access={acc} (alongside {main})." if acc else f"{on} has no access tag ({main}).")
        C.R.answer("No, that does not establish legal protection: an access tag only records OSM access permission, "
                   "and the record carries no protection-designation tag (such as protect_class or "
                   "boundary=protected_area), so protected status cannot be concluded from this record.")
    elif has(q, r"public|unrestrict|open to|advertis|access"):
        missing = [k for k in ("access", "fee", "opening_hours") if k not in tags]
        if "access" not in missing:
            return
        kind = tags.get("leisure") or tags.get("amenity") or "site"
        gone = ", ".join(missing[:-1]) + " or " + missing[-1] if len(missing) > 1 else missing[0]
        C.R.answer(f"No. {on} is tagged {main}, but it has no {gone} tag, so this record alone cannot "
                   f"establish that it is an unrestricted public {kind.replace('_', ' ')}; absent tags are unknowns, "
                   f"not evidence of open access.")
