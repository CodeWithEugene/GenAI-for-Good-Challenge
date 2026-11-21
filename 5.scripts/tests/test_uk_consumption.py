"""Calculator checks for the uk_consumption family on the real files (skip when 2.data is absent)."""
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from mqa.core import DATA, Question, Retrieval, Sources, load_questions, manifest  # noqa: E402

pytestmark = pytest.mark.skipif(not (DATA / "SourceManifest.csv").exists(), reason="2.data absent")
EW, SC = "Consumption_headline_EW_2024.xlsx", "Consumption_headline_Scotland_2024.xlsx"


def _sids():
    for q in load_questions("Test"):
        if EW in {manifest()[s]["Original_File"] for s in q.source_ids}:
            return q.source_ids
    pytest.skip("no NEED question in Test.csv")


def _ask(text):
    from mqa.families import uk_consumption
    q = Question("t", "c", "d", text, "consumption year 2024", _sids())
    assert uk_consumption.match(q)
    R = Retrieval()
    uk_consumption.retrieve(q, Sources(q.source_ids), R)
    return R.render()


def test_tables_parse_and_ods_matches_xlsx():
    from mqa.families import _uk_consumption_data as D
    S = Sources(_sids())
    p, o = str(S.path(EW)), str(S.path("Consumption_headline_EW_2024.ods"))
    t = D.find_table(p, "gas", "property type")
    assert set(t.groups) == {"count", "mean", "median"} and 2024 in t.years
    for m in t.groups:
        for lab, c0 in t.groups[m].items():
            v = D.cells(p)[t.sheet][t.years[2024]][c0][0]
            assert D.ods_display(o, t.sheet, t.years[2024], c0)[0] in (v, float(v) if isinstance(v, (int, float)) else v)


def test_subtotals_sum_to_all_dwellings():
    from mqa.families import _uk_consumption_data as D
    p = str(Sources(_sids()).path(EW))
    t = D.find_table(p, "gas", "property type")
    get = lambda lab: D.value(p, t, "count", lab, 2024)[0]  # noqa: E731
    subs = D.subtotal_structure(list(t.groups["count"]))
    assert [s for s, _ in subs] == ["All houses", "All flats"]
    for sub, comps in subs:
        assert get(sub) == sum(get(x) for x in comps)
    assert sum(get(s) for s, _ in subs) == get("All dwellings")


def test_label_and_band_parsing():
    from mqa.families import _uk_consumption_data as D
    labs = ["Detached", "Semi detached", "Purpose built flat", "All houses"]
    assert [lab for _, lab in D.label_matches("semi-detached vs purpose-built flats", labs)] == ["Semi detached", "Purpose built flat"]
    assert [lab for _, lab in D.label_matches("the detached-house group", labs)] == ["Detached"]
    bands = ["50 or less", "51 - 100", "101 - 150", "Over 200", "201 - 250", "Over 250"]
    assert D.bands_in("homes up to 100 m²", bands) == ["50 or less", "51 - 100"]
    assert D.bands_in("between 201 and 250 m²", bands) == ["201 - 250"]


def test_weighted_mean_and_retrofit_use_question_numbers():
    out = _ask("Combine the two lower size bands up to 100 m² using their dwelling counts: one mean gas figure?")
    assert "9,130.2 kWh" in out and "11,525,188" in out
    out = _ask("Hypothetical retrofit: 80 detached homes and 120 purpose-built flats at their 2024 England and Wales gas means, "
               "use falls 12%, at £0.07 per kWh?")
    assert "241.75 MWh" in out and "£16,922.78" in out
    out = _ask("Hypothetical retrofit: 10 detached homes, use falls 50%, at £0.10 per kWh?")
    assert "x 10 homes" in out and "50% reduction" in out


def test_median_combination_is_refused_and_unknown_question_falls_back():
    out = _ask("Can I get the exact median of detached and purpose-built flats by weighting the medians by counts?")
    assert "Verdict: No" in out
    assert "All dwellings" in _ask("Tell me something about this publication.")
