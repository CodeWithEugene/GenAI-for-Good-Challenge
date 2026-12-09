"""Behaviour tests for the transit_reports toolkit on the real PDFs/HTML (skipped when 2.data is absent)."""
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from mqa.core import DATA, Question, Retrieval, Sources, manifest  # noqa: E402

pytestmark = pytest.mark.skipif(not (DATA / "SourceManifest.csv").exists(), reason="2.data absent")

NAMES = ("kenya.pdf", "kenya.html", "accra.pdf", "accra.html", "burgos.pdf", "burgos.html", "SourceGuide.md")


def _q(question, context=""):
    ids = tuple(sid for sid, r in manifest().items() if r["Original_File"] in NAMES)
    return Question("t", "c", "transport", question, context, ids)


def _doc(key):
    from mqa.families._transit_docs import Doc
    return Doc(key, Sources(_q("x").source_ids))


def _run(question, context):
    from mqa.families import transit_reports
    q = _q(question, context)
    R = Retrieval()
    transit_reports.retrieve(q, Sources(q.source_ids), R)
    return R.render()


def test_kenya_table3_parses_all_counties_with_seven_scenarios():
    from mqa.families import _transit_kenya as K
    t3 = K.table3(_doc("kenya"))
    assert len(t3) == 48 and all(len(r["s"]) == 7 for r in t3.values())
    assert t3["wajir"]["s"][7] == (24.21, 21.47, 27.23) and t3["wajir"]["page"] == 14


def test_kenya_outside_share_and_upper_bound_threshold():
    out = _run("Among Garissa, Wajir and Mandera, whose scenario 7 one-hour share is below 30% at the upper end? "
               "What share is outside one hour?", "Macharia et al. (2021)")
    assert "75.79%" in out and "Qualifying: Wajir." in out


def test_accra_block_gap_and_consistent_denominator():
    from mqa.families import _transit_accra as A
    g = next(b for b in A.blocks(_doc("accra")) if b["heading"].endswith("Gender"))
    assert sum(c for _, c, _ in g["rows"] if c) == 1828 and g["n"] == 1914


def test_accra_distance_band_bounds_and_ndvi():
    out = _run("How many users live less than 150 metres from their preferred green space?", "Amegah et al. (2023)")
    assert "give 17 (minimum)" in out and "up to 27" in out
    out = _run("Landsat 8 band 5 is 0.42 and band 4 is 0.18. What NDVI?", "Amegah et al. (2023)")
    assert "= 0.400" in out


def test_burgos_requirement_counts_and_integer_search():
    from mqa.families import _transit_burgos as B
    reqs = B.requirements(_doc("burgos"))
    assert sum(k.startswith(("CA", "CS")) for k in reqs) == 12 and sum(k.startswith("NC") for k in reqs) == 11
    out = _run("68.91% or 73.33% after excluding unidentified stops: what whole-number count fits both?",
               "Elorduy et al. (2025)")
    assert "consistent with both: 297" in out


def test_kenya_complement_and_burgos_tree_pits_wording():
    out = _run("For the pragmatic scenario, what national figures for people within one hour and outside two hours? "
               "Are those complementary groups?", "Macharia et al. (2021)")
    assert "12.6% outside one hour" in out
    out = _run("Should we describe tree pits and manhole covers as having the same reported condition?",
               "Elorduy et al. (2025)")
    assert "61.8" not in out and "tree surrounds were either not covered or not flush" in out
