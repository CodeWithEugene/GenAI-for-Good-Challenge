"""Behaviour tests for the zurich_trees toolkit on the real files (skipped when 2.data is absent)."""
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from mqa.core import DATA, Question, Retrieval, Sources, manifest  # noqa: E402

pytestmark = pytest.mark.skipif(not (DATA / "SourceManifest.csv").exists(), reason="2.data absent")


def _q(text):
    """A synthetic question over the family's full source set (taken from the manifest by publisher)."""
    ids = [sid for sid, r in manifest().items() if r["Publisher"].startswith("Stadt Zürich")]
    return Question("t", "c", "urban_greenery", text, "", tuple(ids))


def _run(text):
    from mqa.families import zurich_trees
    q = _q(text)
    assert zurich_trees.match(q)
    R = Retrieval(family="zurich_trees")
    zurich_trees.retrieve(q, Sources(q.source_ids), R)
    return R.render()


def test_radius_count_includes_boundary_and_anchor():
    from mqa.families._zurich_trees_data import REG, layer_lv95
    q = _q("x")
    reg = layer_lv95(Sources(q.source_ids), REG)
    p = reg.geometry[reg["baumnummer"] == "WD-10651"].iloc[0]
    d = reg.distance(p).sort_values()
    rad = float(d.iloc[3])  # put a record exactly on the boundary
    txt = _run(f"How many register records lie within {rad!r} m of WD-10651, including the anchor?")
    assert f"anchor included: {int((d <= rad + 1e-9).sum())}" in txt


def test_nearest_and_crown_area_difference():
    txt = _run("Which other register entry is nearest to WD-10651?")
    assert "Nearest other register entry to WD-10651: WD-10650" in txt
    txt = _run("How many square metres larger is WD-6294's supplied crown footprint than SE-5521's?")
    assert "Difference WD-6294 minus SE-5521" in txt and "= 98.19 m²" in txt


def test_stamm_z_span_and_service_ratio():
    txt = _run("For BK_WD-10651, what vertical extent does the supplied Stamm geometry have?")
    assert "height span max(Z)-min(Z) = 4.50 m" in txt and "hoehe_baum_total = 20.00 m" in txt
    txt = _run("The service reports many 3D features. How many features are Stamm?")
    assert "exactly two features per inventory record" in txt


def test_street_cohort_other_street_and_threshold():
    txt = _run("Among register entries whose strasse is exactly FH Nordheim and whose planting year is known, "
               "what share were planted in 1990 or later?")
    assert "strasse exactly 'FH Nordheim'" in txt and "Planted in 1990 or later:" in txt


def test_key_audit_partitions_register():
    txt = _run("Strip the leading BK_ from inventory IDs and compare with register baumnummer values. How many keys occur in both?")
    import re
    both, ronly = (int(x.replace(",", "")) for x in re.search(r"in both: ([\d,]+); only in the register: ([\d,]+)", txt).groups())
    regn = int(re.search(r"register baumnummer values ([\d,]+)", txt).group(1).replace(",", ""))
    assert both + ronly == regn


def test_unknown_question_falls_back():
    txt = _run("Tell me something about these files.")
    assert "register.geojson (Baumkataster" in txt and "Bounded views" in txt
