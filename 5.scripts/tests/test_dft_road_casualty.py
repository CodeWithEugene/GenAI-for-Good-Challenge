"""Calculator checks for the dft_road_casualty family on the real files (skip when 2.data is absent)."""
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from mqa.core import DATA, Question, Retrieval, Sources, manifest  # noqa: E402

pytestmark = pytest.mark.skipif(not (DATA / "SourceManifest.csv").exists(), reason="2.data absent")


def _sids(*names):
    from mqa.families import _dft_road_casualty_data as D
    out = [D.find_sid(n) for n in names]
    if not all(out):
        pytest.skip("DfT road casualty files not in the manifest")
    return tuple(out)


def _ask(text, context=""):
    from mqa.families import _dft_road_casualty_data as D
    from mqa.families import dft_road_casualty as F
    sids = _sids(D.COLLISION, D.VEHICLE, D.CASUALTY, D.GUIDE_RE, D.SEVERITY_TXT)
    q = Question("t", "c", "d", text, context, sids)
    assert F.match(q)
    R = Retrieval()
    F.retrieve(q, Sources(q.source_ids), R)
    return R.render()


def _frames():
    from mqa.families import _dft_road_casualty_data as D
    col, veh, cas = (D.table(D.path(s)) for s in _sids(D.COLLISION, D.VEHICLE, D.CASUALTY))
    return col, veh, cas


def test_match_covers_subsets_only_by_family_filenames():
    from mqa.families import _dft_road_casualty_data as D
    from mqa.families import dft_road_casualty as F
    assert F.match(Question("t", "c", "d", "", "", _sids(D.REVISIONS, D.HISTORY_TXT)))
    other = [s for s, r in manifest().items() if r["Original_File"] == "Analysis.md"
             and "road-safety-open-data" not in r["Source_URL"]]
    if other:
        assert not F.match(Question("t", "c", "d", "", "", (other[0],)))


def test_bus_linked_counts_match_independent_merge():
    col, veh, cas = _frames()
    met = col.loc[col.police_force == 1, "collision_index"]
    bus = veh[(veh.vehicle_type == 11) & veh.collision_index.isin(met)][["collision_index", "vehicle_reference"]]
    linked = cas.merge(bus, on=["collision_index", "vehicle_reference"])
    in_col = cas[cas.collision_index.isin(bus.collision_index)]
    text = _ask("Pedestrian casualties in collisions involving a bus versus linked to the bus vehicle, and passengers?",
                "Metropolitan Police bus and coach review.")
    assert f"= {(in_col.casualty_class == 3).sum():,} of {len(in_col):,}" in text
    assert f"= {(linked.casualty_class == 3).sum():,} of {len(linked):,}" in text
    assert f"{bus.collision_index.nunique():,} distinct collisions" in text


def test_adjusted_serious_sums_non_fatal_probabilities():
    col, _, cas = _frames()
    x = cas[cas.collision_index.isin(col.loc[col.police_force == 43, "collision_index"])]
    adj = x.loc[x.casualty_severity != 1, "casualty_adjusted_severity_serious"].sum()
    text = _ask("For Thames Valley, recorded serious versus severity-adjusted serious total, plus fatalities?")
    assert f"unrounded {adj:.5f}" in text
    assert f"recorded fatal casualties (casualty_severity 1) = {(x.casualty_severity == 1).sum()}" in text


def test_severity_description_carries_guidance_uncertainty():
    text = _ask("For Thames Valley, compare recorded serious with adjusted serious. How should we describe the adjusted number?")
    assert "modelled estimate" in text and "non-injury-based system (NIBRS)" in text


def test_child_ages_keep_zero_and_exclude_missing():
    text = _ask("For West Midlands, what percentage of casualties were under 16, all and known ages?")
    assert "age recorded as 0" in text and "excluding age -1" in text


def test_unknown_question_falls_back_without_crash():
    assert "rows; columns" in _ask("Tell me something about this dataset.")
