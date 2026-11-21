"""Calculator checks for the UCI ENB2012 family on the real source files."""
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from mqa.core import DATA, manifest  # noqa: E402

pytestmark = pytest.mark.skipif(not (DATA / "SourceManifest.csv").exists(), reason="2.data absent")


def _path(name):
    return str(DATA / next(r["File"] for r in manifest().values() if r["Original_File"] == name))


@pytest.fixture(scope="module")
def wb():
    from mqa.families import _uci_enb2012_calc as C
    return C, C.workbook(_path("ENB2012_data.xlsx"))


def test_table_shape_and_extent(wb):
    C, w = wb
    assert len(w["recs"]) == 768 and w["names"][-2:] == ["Y1", "Y2"]
    assert w["recs"][0]["row"] == 2 and w["last_row"] == 769 and not w["missing"]
    assert w["max_row"] > w["last_row"] and w["extra_nonempty"] == 0  # formatted extent is not data


def test_csv_concordance_flags_rounded_cell(wb):
    C, w = wb
    k = C.concordance(w["recs"], C.csv_rows(_path("data.csv")), 1e-10)
    assert k["matched"] == 768 and not k["diffs"]["Y2"]
    (wrec, crec), = k["diffs"]["Y1"]
    assert round(float(wrec["Y1"]), 2) == crec["Y1"] and wrec["Y1"] != crec["Y1"]


def test_pareto_rows_are_not_dominated(wb):
    C, w = wb
    p = C.pareto(w["recs"])
    assert p
    for r in p:
        assert not any(s["Y1"] <= r["Y1"] and s["Y2"] <= r["Y2"] and (s["Y1"], s["Y2"]) != (r["Y1"], r["Y2"])
                       for s in w["recs"])


def test_tie_alpha_equalises_scores(wb):
    C, w = wb
    a, b = w["recs"][24], w["recs"][26]
    al = C.tie_alpha(a, b)
    s = lambda r: al * r["Y1"] + (1 - al) * r["Y2"]
    assert abs(s(a) - s(b)) < 1e-9


def test_select_and_groups(wb):
    C, w = wb
    assert {C.num(r["X7"]) for r in C.select(w["recs"], [("X8", "=", 0)])} == {"0"}
    g = C.groups(w["recs"], [f for f in C.FEATS if f != "X6"])
    assert sum(len(v) for v in g.values()) == 768
    assert C.num(6.366) == "6.366" and C.num(514.5) == "514.5"


def test_answer_helpers():
    from mqa.families import _uci_enb2012_calc as C
    assert C.listing(["2", "3", "4"]) == "2, 3 and 4" and C.listing([5]) == "5"
    assert C.yesno("which codes occur? does the catalogue say which is north?")
    assert not C.yesno("how many rows have y1 > y2?")
