"""Calculator checks for the Urban Building Energy Stock v3 family on the real source files."""
import math
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from mqa.core import DATA, Question, Retrieval, Sources, manifest  # noqa: E402

pytestmark = pytest.mark.skipif(not (DATA / "SourceManifest.csv").exists(), reason="2.data absent")
NAMES = ["urban_building_stock_datasets_21022024.csv", "ReadMe_21022024.xlsx", "SourceNote.txt"]


def _sids():
    return tuple(next(k for k, r in manifest().items() if r["Original_File"] == n) for n in NAMES)


def _run(question, context=""):
    from mqa.families import ubem_stock
    q = Question("t", "c", "buildings_energy", question, context, _sids())
    R = Retrieval()
    ubem_stock.retrieve(q, Sources(q.source_ids), R)
    return R.render()


@pytest.fixture(scope="module")
def D():
    from mqa.families import _ubem_stock_data as D
    path = str(Sources(_sids()).path(NAMES[0]))
    return D, D.frame(path), path


def test_line_numbers_match_raw_file(D):
    mod, df, path = D
    assert mod.file_lines(path) == len(df) + 1
    with open(path, encoding="utf-8") as f:
        f.readline()
        f.readline()
        line3 = f.readline().strip().split(",")
    assert float(line3[-1]) == mod.row(df, 3)["Energy_Use_Intensity"]


def test_parsers():
    from mqa.families import _ubem_stock_data as D
    assert D.lines_in("from CSV lines 3 and 4") == [3, 4]
    assert D.lines_in("the first data record") == [2]
    assert D.num_after("a hypothetical 160.5 m² room", r"m²") == 160.5
    assert D.num_before("boiler efficiency 0.8.", r"efficiency") == 0.8
    import numpy as np
    assert D.val(np.float64(0.0)) == "0" and D.val(np.float64(1233.25)) == "1233.25" and D.val(7.0) == "7"


def test_group_means_independent_sum(D):
    _, df, _ = D
    eui = df["Energy_Use_Intensity"]
    assert abs(math.fsum(eui) / len(eui) - eui.mean()) < 1e-9


def test_header_mismatch_and_formula():
    out = _run("Our import expects Heating_Usage but the CSV lookup fails. What are the mismatching headers?")
    assert "Heating_Usage" in out and "Heating_Energy" in out
    out = _run("For CSV line 2 calculate (Total_Heating_Energy/HVAC_Efficiency × Heating_Primary_Conversion_Factor + "
               "Total_Electricity_Energy × Electricity_Primary_Conversion_Factor)/Total_Building_Area. Does it match "
               "the reported Energy_Use_Intensity?")
    assert "Match to two decimals" in out
    assert "ANSWER" in out and "Yes." in out


def test_shortlist_rounding_tie_changes_pick():
    ctx = ("Shortlist: Historical weather, Terraced type, renewable usage Yes, HVAC_Efficiency ≥ 3.5, "
           "Wall_Insulation_U-Value ≤ 0.35. Rank by full-precision Energy_Use_Intensity ascending, then CSV line number.")
    out = _run("If the spreadsheet rounds EUI before sorting, does it select the same 10th record? We can review 10.", ctx)
    assert "Position 10" in out and "simulation rows" in out


def test_unknown_question_falls_back():
    assert "data rows" in _run("Tell me something about line 5.")
