"""Behaviour tests for the dft_bus toolkit on the real ODS files (skipped when 2.data is absent)."""
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from mqa.core import DATA, Question, Retrieval, Sources, manifest  # noqa: E402
from mqa.families import _dft_bus_data as D, dft_bus  # noqa: E402

pytestmark = pytest.mark.skipif(not (DATA / "SourceManifest.csv").exists(), reason="2.data absent")
CONTEXT = "Use the numbers as they are visibly formatted in the supplied workbooks. Report percentages to two decimal places."


def _src():
    ids = {r["Original_File"]: k for k, r in manifest().items() if r["Publisher"] == "UK Department for Transport"}
    if "bus01.ods" not in ids:
        pytest.skip("dft_bus sources absent")
    return tuple(v for k, v in ids.items() if k in dft_bus.ODS + (dft_bus.QUALITY,))


def _render(text):
    q = Question("t", "c", "transport", text, CONTEXT, _src())
    R = Retrieval()
    dft_bus.retrieve(q, Sources(q.source_ids), R)
    return R.render()


def _path(name):
    return str(Sources(_src()).path(name))


def test_cells_keep_displayed_text_and_stored_value():
    txt, v = D.sheets(_path("bus01.ods"))["BUS01a"][(23, 7)]  # H23
    assert txt == "2,198" and abs(v - 2197.786121) < 1e-6
    assert D.num(txt) == 2198.0 and D.num("[z]") is None and D.num("-3.5%") == -3.5


def test_table_index_and_notes():
    t = next(t for t in D.tables(_path("bus01.ods"), "bus01.ods") if t.sheet == "BUS01a")
    assert t.hrow == 8 and t.year_col == 0 and t.label(19) == "England outside London"
    assert t.shorthand["[z]"][0] == "not applicable" and t.unit == "Passenger journeys (millions)"
    assert "cannot be split" in D.notes(_path("bus04ii.ods"))[4][1]
    assert D.note_refs("Year [notes 7, 8] x [note 2]") == [7, 8, 2]


def test_area_parsing_consumes_longest_phrase_first():
    assert dft_bus.parse_areas("London or the rest of England") == ["London", "England outside London"]
    assert dft_bus.parse_areas("metropolitan or non-metropolitan group") == \
        ["English metropolitan areas", "English non-metropolitan areas"]


def test_percent_of_base_year_uses_displayed_values():
    out = _render("Compare London and England outside London bus passenger journeys in year ending March 2025 "
                  "with 2019 as a percentage.")
    assert "sheet BUS01a, cell H23" in out and "82.85%" in out and "87.60%" in out


def test_marker_cells_are_not_zero_and_note_found():
    out = _render("Can we publish a zero share of operating revenue for metropolitan and non-metropolitan areas "
                  "in the year ending March 2022?")
    assert "[z] = not applicable" in out and "not a measured zero" in out and "Notes, note 4" in out


def test_distance_per_journey_and_nts_year():
    out = _render("Estimate average distance per passenger journey in England in year ending March 2025 from "
                  "passenger-kilometre and journey totals. Which National Travel Survey year underlies it?")
    assert "6.07 kilometres per journey" in out and "calendar year 2024" in out


def test_unknown_question_falls_back():
    assert "Most relevant DfT bus tables" in _render("Tell me something.")
