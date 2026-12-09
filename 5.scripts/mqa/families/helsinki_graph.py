"""AuthentiCity Helsinki CityGML + OpenStreetMap graph, as a labelled SQLite projection.

Routes by what the Context/question names: a specific OSM object (osm:relation/N), a specific CityGML
Building (BID_... or street address), the Building inventory, or an exact-label OSM inventory (OsmRoad,
OsmVegetation, ...). Guide sentences (SourceGuide.md, SourceProjection.json, Attribution.md) are quoted
at run time as notes with their own evidence locators.
"""
import json
import re
from dataclasses import dataclass, field

from ..core import Question, Retrieval, Sources, has
from . import _helsinki_graph_bldg as bl
from . import _helsinki_graph_inv as inv
from ._helsinki_graph_data import ATTR, DB_FILE, GUIDE, PROJ, con, edge_stats, guide_sentence, label_counts


def _clip(s: str, n: int = 88) -> str:
    """Evidence claim of at most about n characters, cut at a word boundary instead of mid-word."""
    return s if len(s) <= n else s[:n].rsplit(" ", 1)[0] + " ..."


def match(q: Question) -> bool:
    return Sources(q.source_ids).has(DB_FILE)


@dataclass
class Ctx:
    q: Question
    S: Sources
    R: Retrieval
    path: str
    sid: str
    _seen: set = field(default_factory=set)

    @property
    def db(self):
        return con(self.path)

    def dataset(self):
        r = self.db.execute("SELECT properties_json FROM nodes WHERE labels_json='[\"Dataset\"]'").fetchone()
        return json.loads(r[0]) if r else None

    def _doc_note(self, name, pattern, para_word="paragraph"):
        if not self.S.has(name) or (name, pattern) in self._seen:
            return
        self._seen.add((name, pattern))
        i, s = guide_sentence(self.S.text(name), pattern)
        if s:
            t = self.R.ev(self.S.sid(name), f"{para_word} {i}", _clip(s))
            self.R.note(f"{name}: \"{s}\" [{t}]")

    def gnote(self, pattern):
        self._doc_note(GUIDE, pattern)

    def anote(self, pattern):
        self._doc_note(ATTR, pattern)

    def pnote(self, key, pattern):
        """Quote the sentence matching pattern from SourceProjection.json coverage.<key>."""
        if not self.S.has(PROJ) or (PROJ, key) in self._seen:
            return
        self._seen.add((PROJ, key))
        val = str(json.loads(self.S.text(PROJ)).get("coverage", {}).get(key, ""))
        s = next((x for x in re.split(r"(?<=\.)\s+", val) if re.search(pattern, x, re.I)), "")
        if s:
            t = self.R.ev(self.S.sid(PROJ), f"coverage.{key}", _clip(s))
            self.R.note(f"{PROJ} coverage.{key}: \"{s}\" [{t}]")


BUILDING_TOPICS = (
    (r"roof.*(surface|area|tilt|pitch|kwp|panel|plane|slop|faces)|(surface|tilt|kwp|panel).*roof|"
     r"from above|plan area", bl.roof),
    (r"height|tall|how high|above ground", bl.height),
    (r"longitude|latitude|\bpin\b|wgs ?84|srid|lon/lat|geographic", bl.coords),
    (r"\bosm\b.*(link|object|match)|shared|exclusive|point to", bl.osm_links),
    (r"complet|construct|\bbuilt\b|finished|valmist|\b(18|19|20)\d\d\b", bl.dates),
    (r"storey|stories|\bstory\b|floors?\b|levels?\b", bl.storeys),
)
INVENTORY_TOPICS = (
    (r"headline|original citygml ids?|how many building records|total (number of )?buildings", inv.bld_count),
    (r"enrich|osm.*link|link.*osm|join", inv.bld_enrich),
    (r"average|mean|median", inv.bld_height),
    (r"bounding box|bbox|dataset node|extent|fit every", inv.dataset_bbox),
)


def retrieve(q: Question, S: Sources, R: Retrieval) -> None:
    C = Ctx(q, S, R, str(S.path(DB_FILE)), S.sid(DB_FILE))
    building = bl.resolve(C)
    objs = inv.find_objects(C, q.question) or inv.find_objects(C, q.context)
    labels = inv.find_labels(C)
    count_q = has(q.question, r"how many|count|records|inventory|break.*down|number of")
    if objs and not (count_q and labels and not inv.find_objects(C, q.question)):
        todo = objs if inv.find_objects(C, q.question) else objs[:3]
        for oid in todo:
            inv.osm_object(C, oid, building)
        if any(inv.node(C.db, oid) is None for oid in todo):
            R.answers.clear()  # an object is missing: a partial draft would be wrong, leave it to the model
        if R.answers and has(q.question, r"bounding|rectangle|envelope|bbox|map.layout"):
            R.answer("These are rectangular envelopes for map layout only, not the actual mapped (green-space) areas "
                     "of the features.")
        return
    if building:
        hits = [fn for pat, fn in BUILDING_TOPICS if has(q.question, pat)]
        for fn in dict.fromkeys(hits) or [bl.profile]:
            fn(C, building)
        return
    if "Building" in labels or has(q.question + q.context, r"building (inventory|records)"):
        hits = [fn for pat, fn in INVENTORY_TOPICS if has(q.question, pat)]
        for fn in dict.fromkeys(hits or [inv.bld_count, inv.bld_enrich]):
            fn(C)
        return
    osm_labels = [lab for lab in labels if lab != "Building"]
    if osm_labels:
        for lab in osm_labels[:2]:
            inv.label_inventory(C, lab)
        return
    overview(C)


def overview(C):
    """Fallback for unrecognised questions: label and relationship counts plus the guide's reading rules."""
    lc = label_counts(C.path)
    t = C.R.ev(C.sid, "table nodes, labels_json (exact label membership)",
               f"Building {lc.get('Building', 0)}, OsmFeature {lc.get('OsmFeature', 0)} nodes")
    C.R.fact("Node counts by exact label: " + ", ".join(f"{k} = {v}" for k, v in lc.most_common()) + f" [{t}].")
    rels = [r for (r,) in C.db.execute("SELECT DISTINCT relationship_type FROM edges")]
    parts = [f"{r} = {edge_stats(C.path, r)[0]}" for r in sorted(rels)]
    t2 = C.R.ev(C.sid, "table edges, grouped by relationship_type", "edge counts per relationship type")
    C.R.fact("Edge counts by relationship type: " + ", ".join(parts) + f" [{t2}].")
    for pat in (r"not a new municipal survey", r"Exact label membership", r"distinct endpoints",
                r"Missing properties are not zero", r"Projected coordinates use EPSG:3879", r"Missing exported geometry"):
        C.gnote(pat)
    C.pnote("geometry", r"48 source buildings")
