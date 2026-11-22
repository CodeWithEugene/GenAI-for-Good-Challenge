"""Esplanades IFC readers and geometry on the real model file."""
import os
import sys

import pytest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from mqa.core import DATA, Question, Retrieval, Sources, manifest  # noqa: E402

IFC = "1807_EP_AR_v18.ifc"
pytest.importorskip("ifcopenshell")
SID = next((k for k, v in manifest().items() if v["Original_File"] == IFC), None) if (DATA / "SourceManifest.csv").exists() else None
pytestmark = pytest.mark.skipif(SID is None, reason="2.data absent")


def _path():
    return str(Sources([SID]).path(IFC))


def test_area_labels_need_decimal_comma():
    from mqa.families._ifc_esplanaad_model import parse_area
    assert parse_area("63,8") == 63.8 and parse_area("20") == 20.0
    assert parse_area("18-5") is None and parse_area("7.7") is None and parse_area(None) is None


def test_body_footprint_matches_footprint_polyline():
    from mqa.families import _ifc_esplanaad_model as M
    p = _path()
    for s in M.spaces(p)[:5]:
        g = M.body(p, s["name"])
        assert abs(g["fp"].area - M.footprint_curve_area(p, s["name"])) < 1e-6
        assert M.bbox_area(g["bbox"]) >= g["fp"].area - 1e-9 and g["zmax"] > g["zmin"]


def test_units_and_storeys_are_read_not_assumed():
    from mqa.families import _ifc_esplanaad_model as M
    p = _path()
    assert M.length_scale(p) == 0.001
    sts = M.storeys(p)
    assert sum(s["spaces"] for s in sts) == len(M.spaces(p))


def test_answer_names_space_as_the_question_does():
    from mqa.families._ifc_esplanaad_answers import _noun
    assert _noun("charge per m² of corridor 119's footprint", "119") == "Corridor 119"
    assert _noun("do rooms 3-1 and 3-3 touch", "3-3", cap=False) == "room 3-3"
    assert _noun("no noun here 7", "7") == "Space 7"


def _composed(question):
    from mqa.families import ifc_esplanaad
    wb = next(k for k, v in manifest().items() if v["Original_File"] == "Lisa-1-UBN-hoonete-andmesisu-nouded.xlsx")
    R = Retrieval()
    ifc_esplanaad.retrieve(Question("x", "c", "d", question, "", (SID, wb)), Sources([SID, wb]), R)
    return R.draft()


def test_composed_heated_and_netfloorarea_wording():
    d = _composed("For the supplied space inventory, how many spaces are marked heated, and how many are "
                  "explicitly unheated?")
    assert d and "heated" in d and "None" not in d
    d = _composed("Does the export actually supply a typed NetFloorArea quantity?")
    assert d.startswith(("No.", "Yes.")) and " a IfcLabel" not in d


def test_retrieve_does_not_crash_on_unknown_question():
    from mqa.families import ifc_esplanaad
    R = Retrieval()
    ifc_esplanaad.retrieve(Question("x", "c", "d", "Tell me about this building.", "", (SID,)), Sources([SID]), R)
    assert R.facts and "IFC2X3" in R.render()
