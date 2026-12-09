"""Page index, OCR cache and routed extractors of the Kenya road-safety report family (skips without 2.data)."""
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from mqa.core import DATA, Question, Retrieval, Sources, manifest  # noqa: E402

pytestmark = pytest.mark.skipif(not (DATA / "SourceManifest.csv").exists(), reason="2.data absent")
NAMES = ["Kenya_Road_Safety_Report_Excerpt.pdf", "PageMap.json", "Attribution.txt", "SourceGuide.txt"]


def _sid(name):
    return next(s for s, r in manifest().items() if r["Original_File"] == name)


def _ask(text):
    from mqa.families import kenya_road_safety
    q = Question("x", "c", "transport", text, "", tuple(_sid(n) for n in NAMES))
    R = Retrieval()
    kenya_road_safety.retrieve(q, Sources(q.source_ids), R)
    return R.render()


def test_pagemap_offsets_and_labels():
    from mqa.families import _kenya_road_safety_pdf as K
    S = Sources([_sid(n) for n in NAMES])
    pages = K.pages(str(S.path(NAMES[0])), str(S.path("PageMap.json")))
    assert all(p["original"] == p["n"] + 1 for p in pages)  # cover omitted
    assert pages[2]["label"] == "1"  # printed labels are a separate numbering


def test_ratio_calculators():
    out = _ask("What percentage of the transport tweets were crash reports, and reports per distinct crash?")
    assert "5.17%" in out and "= 1.50" in out
    out = _ask("The monitoring study calls 125 of its 255 firms 'half'. Percentage and firms outside?")
    assert "49.02%" in out and "= 130" in out


def test_scenario_uses_question_numbers():
    out = _ask("Imagine 500 road deaths and 100 injuries; apply the 200 high-risk locations shares.")
    assert "500 x" in out and "100 x" in out


def test_figure_ocr_reads_labels_and_legend():
    out = _ask("Explain Figure 2: which counties are labelled and what does the legend mean?")
    assert "8 labels" in out and ">5" in out and "red" in out


def test_headline_names_wrong_place_of_draft():
    out = _ask("Our draft says '71% of road deaths in Kenya were pedestrians'. Check the 71% finding and give a headline.")
    assert "not in Kenya as a whole" in out and "2012-2018" in out


def test_unknown_question_falls_back():
    assert "EVIDENCE" in _ask("What does the report say about speed governors?")
