"""Calculator checks for the rnb_lille family on the real files (skip when 2.data is absent)."""
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from mqa.core import DATA, Question, Retrieval, Sources, load_questions, manifest  # noqa: E402

pytestmark = pytest.mark.skipif(not (DATA / "SourceManifest.csv").exists(), reason="2.data absent")
NAMES = ("Records.json", "BuildingDetails.json", "Buildings.geojson", "Collection.json", "SourceGuide.txt")


def _sids():
    for q in load_questions("Test"):
        if set(NAMES) <= {manifest()[sid]["Original_File"] for sid in q.source_ids}:
            return q.source_ids
    pytest.skip("no rnb question in Test.csv")


def _ask(text):
    from mqa.families import rnb_lille
    q = Question("t", "c", "d", text, "", _sids())
    assert rnb_lille.match(q)
    R = Retrieval()
    rnb_lille.retrieve(q, Sources(q.source_ids), R)
    return R.render()


def test_areas_match_geopandas():
    import geopandas as gpd
    from mqa.families._rnb_lille_data import load
    S = Sources(_sids())
    B = load(S)["blds"]
    g = gpd.read_file(S.path("Buildings.geojson")).to_crs(2154)
    ref = dict(zip(g["rnb_id"], g.area))
    for i, b in B.items():
        assert abs((b["area"] or 0.0) - ref[i]) < 1e-6
    assert sum(1 for b in B.values() if not b["poly"]) == sum(ref[i] == 0 for i in ref)


def test_hole_overstatement_is_interior_ring_area():
    from shapely.geometry import Polygon
    from mqa.families._rnb_lille_data import load
    B = load(Sources(_sids()))["blds"]
    for b in B.values():
        if b["holes"]:
            rings = sum(Polygon(r).area for p in b["g93"].geoms for r in p.interiors)
            assert abs((b["filled"] - b["area"]) - rings) < 1e-6


def test_radius_inclusive_and_nearest_consistent():
    out = _ask("Our zone is 400 metres from CG81TDJ17AXG's marker. Which other supplied markers fall inside or on that limit?")
    near = _ask("Starting at the marker for CG81TDJ17AXG, which other supplied building marker is closest?")
    first = near.split("Closest other marker to CG81TDJ17AXG: ")[1].split(" ")[0]
    assert first in out


def test_budget_and_postage_parse_question_numbers():
    a = _ask("Visit every supplied building with more than one address link. Charge €100 per building plus €10 "
             "for each of its supplied address links. Budget?")
    assert "x €100.00" in a and "x €10.00" in a
    p = _ask("One letter per distinct address ID at €1.00 per letter. Postage bill?")
    assert "x €1.00" in p


def test_unknown_question_falls_back():
    assert "building records" in _ask("Tell me something about this extract.")


def test_half_cent_areas_also_print_three_decimals():
    from mqa.families._rnb_lille_data import m2
    assert m2(4002.485000043) == "4,002.49 m² (4,002.485 m² at three decimals)"
    assert m2(362.884999999) == "362.88 m² (362.885 m² at three decimals)"
    assert m2(987.18) == "987.18 m²" and m2(6.9321) == "6.93 m²"


def test_hole_answer_arithmetic_is_consistent():
    import re
    from mqa.families._rnb_lille_data import load
    b = next(b for b in load(Sources(_sids()))["blds"].values() if b["holes"])
    out = _ask(f"The outline for {b['id']} has an internal hole. By how many square metres would its footprint be overstated?")
    ans = out.split("\n")[1]
    filled, net = (float(x.replace(",", "")) for x in re.findall(r"([\d,]+\.\d{3}) m² with the hole", ans))
    hole = float(re.search(r"\(([\d,]+\.\d{3}) m² at three decimals\)|by ([\d,.]+) m²", ans).group(1) or 0) or filled - net
    assert abs(filled - net - hole) < 1e-9 and "(interior ring)" in out
