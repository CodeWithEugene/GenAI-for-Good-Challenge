"""Behaviour tests for the durban_electricity toolkit on the real source files (skipped if 2.data is absent)."""
import os
import sys

import pytest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from mqa.core import DATA, Question, Retrieval, Sources, load_questions  # noqa: E402

pytestmark = pytest.mark.skipif(not (DATA / "SourceManifest.csv").exists(), reason="2.data not available")


def _ask(text):
    from mqa.families import durban_electricity as fam
    q0 = next(q for q in load_questions("Test") if fam.match(q))
    q = Question("t", "c", "d", text, q0.context, q0.source_ids)
    R = Retrieval()
    fam.retrieve(q, Sources(q.source_ids), R)
    return "\n".join(R.facts + R.notes)


def test_reader_finds_populated_rows_and_columns():
    from mqa.families import _durban_electricity_data as d
    q0 = next(q for q in load_questions("Test") if Sources(q.source_ids).has(d.ELEC))
    E = d.load_elec(Sources(q0.source_ids).path(d.ELEC))
    assert len(E.rows) == 41 and E.rows[0].label == "1978/1979" and E.rows[-1].label == "2018/2019"
    assert E.cols["sold"] == "D" and E.cols["sold_g"] == "E" and E.cols["cust"] == "K"
    first = E.rows[0]
    assert E.v(first, "pf") is None and E.v(first, "lf") is None  # blank, not zero


def test_period_labels_resolve_short_and_long_forms():
    from mqa.families._durban_electricity_data import find_periods
    labels = ["2016/2017", "2017/2018", "1978/1979"]
    assert find_periods("match 17/18 to 2017/2018 and 1978/1979", labels) == ["2017/2018", "1978/1979"]
    assert find_periods("2020/2021", labels) == []


def test_pair_change_and_published_growth():
    out = _ask("How much did energy sold grow in 2018/2019 relative to 2017/2018?")
    assert "0.76%" in out and "=(D42-D41)/D41" in out


def test_loss_recomputed_differs_from_published():
    out = _ask("For 2009/2010, compare the published loss percentage with the recomputed one.")
    assert "4.97%" in out and "5.00%" in out and "Retain the published" in out


def test_screen_parses_thousands_and_strictness():
    out = _ask("Keep periods with reported loss strictly above 7% and at least 700,000 customer accounts.")
    assert "4 qualify" in out and "1998/1999 (" not in out.split("Meet all")[0]
    assert out.split("Meet all")[1].count("/") == 6  # every near miss listed, not the last three


def test_stored_zero_growth_and_empty_tail():
    out = _ask("The dashboard says zero peak growth for 1997/1998. Was maximum kVA exactly unchanged?")
    assert "stores 0)" in out and "rounds" not in out and "inconsistent" in out
    assert "hold no values" in _ask("The sheet looks longer than its data. How many records are populated?")
    assert "MVA" not in _ask("When was the largest recorded maximum kVA?")


def test_pooled_loss_vs_simple_average():
    out = _ask("For 2014/2015 through 2018/2019 combined, what loss follows from total purchases minus total sales?")
    assert "7.93%" in out and "7.92%" in out


def test_fbe_ratio_and_rule_threshold():
    assert "13.46%" in _ask("Divide 17/18 average FBE claims by all customer accounts of 2017/2018.")
    out = _ask("Under the consumption test, how would 149 kWh and 150 kWh in a month be treated?")
    assert "149 kWh in a month: meets" in out and "150 kWh in a month: fails" in out


def test_unknown_question_falls_back_without_crashing():
    out = _ask("What was energy sold in 2020/2021?")
    assert "not in the utility series" in out


def test_composed_answers_and_partial_fallback():
    from mqa.families import durban_electricity as fam
    q0 = next(q for q in load_questions("Test") if fam.match(q))

    def draft(text):
        R = Retrieval()
        fam.retrieve(Question("t", "c", "d", text, q0.context, q0.source_ids), Sources(q0.source_ids), R)
        return R.draft()
    d = draft("From 2014/2015 to 2015/2016, did sales and purchases move in the same direction?")
    assert d.startswith("No,") and "1.99%" in d and "1.32%" in d
    assert draft("What was energy sold in 2020/2021?") == ""  # overview only: no composed answer
    assert "stores this growth" not in d  # stored fraction only when the question asks for it
    assert "stores this growth" in draft("How much did energy sold grow in 2018/2019 relative to 2017/2018? "
                                         "Report an ordinary percentage.")
