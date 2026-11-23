"""Calculator checks for the dublin_trees family on the real files (skip when 2.data is absent)."""
import json
import math
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from mqa.core import DATA, Question, Retrieval, Sources, manifest  # noqa: E402

pytestmark = pytest.mark.skipif(not (DATA / "SourceManifest.csv").exists(), reason="2.data absent")


def _sids(*names):
    from mqa.families._dublin_trees_data import family_sid
    sids = tuple(family_sid(n) for n in names)
    if None in sids:
        pytest.skip("dublin tree files not in manifest")
    return sids


def _ask(text, *names):
    from mqa.families import dublin_trees
    q = Question("t", "c", "d", text, "", _sids(*names))
    assert dublin_trees.match(q)
    R = Retrieval()
    dublin_trees.retrieve(q, Sources(q.source_ids), R)
    return R.render()


def _raw(name):
    from mqa.families._dublin_trees_data import family_sid
    return json.loads((DATA / manifest()[family_sid(name)]["File"]).read_text(encoding="utf-8"))


def test_rules_parsed_from_analysis():
    from mqa.families._dublin_trees_data import family_sid, rules
    r = rules(family_sid("Analysis.md"))
    assert r["poor"].startswith("Poor") and len(r["tall"]) == 3 and r["spl"] == "Suitable Planting Location"
    assert list(r["bands"].values()) == [0, 5, 10, 15, 20, 25]
    assert r["dlr_excl"] == ["Stump", "Vacant tree pit", "Unknown - Dead"] and r["budget"] == 550


def test_pt_count_and_pair_match_independent_recount():
    from itertools import combinations
    d = _raw("DCC.json")
    pt = [x for x in d if (x["Condition"] or "").startswith("Poor") and x["Height"] in
          ("15 to 20m", "20 to 25m", "Over 25m") and x["Species"] != "Suitable Planting Location"]
    out = _ask("Which two streets cover the most Poor-and-tall records within 550 credits?",
               "DCC.json", "InspectionCosts.csv", "Analysis.md")
    assert f"{len(pt)} DCC records qualify" in out
    costs = {"bushy park": 440, "griffith avenue": 280, "herbert park": 250, "fairview park": 110,
             "ringsend park": 170, "st annes park": 80}  # mirrors InspectionCosts.csv for an independent check
    cov = {s: sum((x["Street"] or "").strip().upper() == s.upper() for x in pt) for s in costs}
    best = max(cov[a] + cov[b] for a, b in combinations(costs, 2) if costs[a] + costs[b] <= 550)
    assert f"= {best} Poor-and-tall records" in out


def test_street_case_normalisation_split():
    d = _raw("DCC.json")
    lit = [x["Street"] for x in d if x["Street"] and x["Street"].strip().upper() == "FAIRVIEW PARK"]
    out = _ask("How many records for Fairview Park when we ignore letter case?", "DCC.json", "Analysis.md")
    assert f"FAIRVIEW PARK: {len(lit)} records" in out


def test_lower_edge_and_crown():
    d = _raw("DCC.json")
    edge = {"00 to 05m": 0, "05 to 10m": 5, "10 to 15m": 10, "15 to 20m": 15, "20 to 25m": 20, "Over 25m": 25}
    h = [edge[x["Height"]] for x in d if x["Height"]]
    out = _ask("Among DCC records with a height band, what mean do we get from the bands' lower edges?",
               "DCC.json", "Analysis.md")
    assert f"Lower-edge mean = {sum(h) / len(h):.2f} m" in out
    out = _ask("Assume a circular crown in the DCC 6-9 m Spread band. What area range follows?", "DCC.json",
               "Analysis.md")
    assert f"{math.pi * 9:.2f} to {math.pi * 20.25:.2f} m²" in out


def test_dlr_place_means_include_zeros_and_positive_filter():
    l = _raw("DLR.json")
    v = [x["Act_height"] for x in l if x["Location"] == "Foxrock-Carrickmines"]
    p = [a for a in v if a > 0]
    out = _ask("For Foxrock-Carrickmines compare the raw Act_height mean with strictly positive values.",
               "DLR.json", "Analysis.md")
    assert f"({sum(v) / len(v):.4f})" in out and f"({sum(p) / len(p):.4f})" in out
    assert f"removed {len(v) - len(p)} values" in out


def test_trim_aware_blank_vs_null():
    l = _raw("DLR.json")
    blank = sum(x["Site_name"] is None or not x["Site_name"].strip(" ") for x in l)
    out = _ask("Can a trim-aware check find missing Site_name text even though SQL reports no nulls?",
               "DLR.json", "DLR_metadata.json", "Analysis.md")
    assert f"(trim-aware check) = {blank}" in out


def test_unknown_question_falls_back_without_crashing():
    out = _ask("Tell me something about these files.", "DCC.json", "DLR.json", "Analysis.md")
    assert "DCC.json:" in out and "DLR.json:" in out


def test_match_does_not_claim_other_analysis_files():
    from mqa.families import dublin_trees
    other = [sid for sid, r in manifest().items() if r["Original_File"] == "Analysis.md"
             and "tree-dcc" not in r["Source_URL"]]
    if other:
        assert not dublin_trees.match(Question("t", "c", "d", "", "", (other[0],)))


def test_audit_fixes_genus_labels_null_building_numbers_and_whole_quotes():
    import re
    d = _raw("DCC.json")
    sp = {x["Species"] for x in d if x["Species"]}
    bare = [s for s in sp if re.search(r"\bsp$", s)]  # "sp" with no full stop must count as genus-only
    out = _ask("How many distinct non-null Species labels are in DCC? Would that necessarily be a count of "
               "biological species?", "DCC.json", "Analysis.md")
    n = int(re.search(r"(\d+) of the labels are genus-only", out).group(1))
    assert bare and n >= len(bare) + sum(s.endswith("sp.") for s in sp)
    rows = [x for x in d if x["ID"] == "0.00E+00"]
    bn = {x["BuildingNumber"] for x in rows} - {None}
    out = _ask("How many rows have the exact ID 0.00E+00? Should we treat the rows as one confirmed tree?",
               "DCC.json", "Analysis.md")
    assert f"{len(bn)} distinct non-null BuildingNumber values" in out
    ev = out.split("EVIDENCE TAGS")[1]
    assert "Preserve literal IDs, JSON nulls and source categories." in ev  # guide quote not cut
