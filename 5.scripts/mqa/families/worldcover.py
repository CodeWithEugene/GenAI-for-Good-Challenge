"""ESA WorldCover 10 m land-cover crops (2020 v100, 2021 v200) with a municipal boundary subset.

Rasters are rectangular native-grid crops, not masked municipal totals. Numbers follow ReadingGuide.md:
cells whose centre is inside the boundary (all_touched=False), nodata 0 excluded, water kept in the
denominator unless the question excludes it, area = sum of WGS84 geodesic cell areas, areas to 0.1 km²
and shares to 0.01 percentage points. Class names are decoded from each TIFF's legend tag.
"""
import re

from ..core import Question, Retrieval, Sources, has, norm
from . import _worldcover_answer as A
from . import _worldcover_data as D
from . import _worldcover_docs as W
from . import _worldcover_stats as T

STOP = {"cover", "bodies", "permanent", "vegetation", "and", "herbaceous", "sparse"}
SYNONYMS = {"crop": "farm"}  # everyday wording for cultivated land
WATER_DEN = (r"(keep|keeping|include|including|exclude|excluding|without|with)\s+(the\s+)?(mapped\s+)?water"
             r"|water\s+(in|from|out of)\s+(the\s+)?(total|denominator)")
CMP = (r"edition|newer|older|align|resampl|cell-by-cell|newly|stopped being|move[sd]? from|in a year"
       r"|net change|different label|both (years|maps|editions)\b|two (maps|editions|crops)\b")
STAT = r"\barea\b|share|percent|how (much|many)|\bcount|km|figure|total|cells? (are|is) labelled"
WORDS = {"one": 1, "two": 2, "three": 3}


def match(q: Question) -> bool:
    return bool(D.wc_sids(q.source_ids))


def class_pattern(name: str) -> str:
    stems = []
    for w in re.findall(r"[a-z]+(?:-[a-z]+)?", name.lower()):
        if w in STOP:
            continue
        if w.endswith("land") and len(w) > 7:
            w = w[:-4]
        if len(w) > 4 and w.endswith("s") and not w.endswith("ss"):  # 'mangroves' -> 'mangrove', keep 'grass'
            w = w[:-1]
        stems.append(w.replace("-", "[- ]?"))
        if w in SYNONYMS:
            stems.append(SYNONYMS[w])
    # whole words only (so 'cropped' is not Cropland), never after 'non-' ('non-crop vegetation')
    return r"(?<!non-)\b(" + "|".join(stems) + r")(land|s|es)?\b" if stems else r"(?!x)x"


class Ctx:
    def __init__(self, q: Question, S: Sources, R: Retrieval):
        self.q, self.S, self.R, self.t = q, S, R, norm(q.question)
        gj = [n for n in S.names() if n.lower().endswith(".geojson")]
        self.gj = gj[0] if gj else None
        self.gjp = str(S.path(self.gj)) if self.gj else None
        self.rasters = []
        for sid in D.wc_sids(q.source_ids):
            p = D.data_path(sid)
            r = {"sid": sid, "name": S.name(sid), "path": p, "meta": D.raster_meta(p)}
            r["feat"] = D.feature_for(p, self.gjp) if self.gjp else None
            self.rasters.append(r)
        self.legend = {}
        for r in self.rasters:
            self.legend.update(r["meta"]["legend"])
        self.water = next((c for c, n in self.legend.items() if re.search(r"water", n, re.I)), None)
        m = re.search(r"\b(one|two|three|[123])\s+decimal", self.t)
        self.nd = (WORDS.get(m.group(1)) or int(m.group(1))) if m else 1
        self.classes = self._classes()
        self.excl_water = bool(self.water) and has(self.t, r"water") and has(self.t, r"exclud|without")
        self.by_city = {}
        for r in sorted(self.rasters, key=lambda r: r["meta"]["year"]):
            if r["feat"] is not None:
                self.by_city.setdefault(r["feat"]["i"], []).append(r)
        self.cities = self._cities()
        years = {int(y) for y in re.findall(r"\b(20\d\d)\b", self.t)}
        self.targets = []  # (feature, rasters chosen for single-edition statistics)
        for fi in self.cities:
            rs = self.by_city[fi]
            pick = [r for r in rs if r["meta"]["year"] in years] or rs[-1:]
            self.targets.append((rs[0]["feat"], pick))
        self.primary = self.targets[0][1][-1] if self.targets else (self.rasters[-1] if self.rasters else None)

    def _classes(self) -> list[int]:
        t = re.sub(WATER_DEN, " ", self.t)
        found = []
        for c, n in self.legend.items():
            m = re.search(class_pattern(n), t)
            if m:
                found.append((m.start(), c))
        return [c for _, c in sorted(found)]

    def _cities(self) -> list[int]:
        if not self.gjp:
            return []
        for text in (self.q.question, self.q.context):
            fs = [f["i"] for f in D.find_feature(self.gjp, text) if f["i"] in self.by_city]
            if fs:
                return fs
        return list(self.by_city)

    def doc(self, name: str):
        return str(self.S.path(name)) if self.S.has(name) else None

    def cname(self, c: int) -> str:
        return f"{self.legend.get(c, 'code ' + str(c))} ({c})"


def retrieve(q: Question, S: Sources, R: Retrieval) -> None:
    c = Ctx(q, S, R)
    fired = W.answer_docs(c)
    t = c.t
    # 'green' with no class named (or only cropland, e.g. 'farms'): report vegetation groups instead
    green = has(t, r"\bgreen\b") and all(has(c.legend[k], r"crop") for k in c.classes)
    if green:
        c.classes = []
    cmp = has(t, CMP) or has(q.context, r"\bcompar")
    stat = has(t, STAT)
    run_stats = T.wants_rect(t) or T.wants_coverage(t) or T.wants_tile(t) \
        or ((bool(c.classes) or green) and (stat or not fired)) or (not fired and stat)
    if not fired and not run_stats:
        run_stats = True  # unknown question: compact overview
    if run_stats:
        for feat, picked in c.targets:
            editions = c.by_city[feat["i"]]
            if cmp and len(editions) >= 2:
                T.compare(c, feat, editions[0], editions[-1])
            else:
                for r in picked:
                    T.single(c, feat, r, green=green)
        W.convention_notes(c)
    A.compose(c, fired, cmp, green)
