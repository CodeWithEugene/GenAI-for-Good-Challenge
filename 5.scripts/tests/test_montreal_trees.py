"""Calculator checks for the montreal_trees family on the real files (skip when 2.data is absent)."""
import csv
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from mqa.core import DATA, Question, Retrieval, Sources  # noqa: E402

pytestmark = pytest.mark.skipif(not (DATA / "SourceManifest.csv").exists(), reason="2.data absent")


def _sids(*names):
    from mqa.families._montreal_trees_data import family_sids
    fam = family_sids()
    if any(n not in fam for n in names):
        pytest.skip("montreal tree files not in manifest")
    return tuple(fam[n] for n in names)


def _ask(text, *names):
    from mqa.families import montreal_trees
    q = Question("t", "c", "d", text, "", _sids(*names))
    assert montreal_trees.match(q)
    R = Retrieval()
    montreal_trees.retrieve(q, Sources(q.source_ids), R)
    return R.render()


def _raw_rows(name, enc):
    from mqa.core import manifest
    with open(DATA / manifest()[_sids(name)[0]]["File"], encoding=enc, newline="") as f:
        return list(csv.DictReader(f))


def test_family_covers_all_files_and_not_others():
    from mqa.families import montreal_trees
    assert len(_sids("current.csv", "history.csv", "outremont.csv", "north.csv", "coverage.csv", "catalogue.json",
                     "dictionary.pdf")) == 7
    assert not montreal_trees.match(Question("t", "c", "d", "", "", ()))


def test_dhp_profile_matches_csv_module_recount():
    from mqa.families._montreal_trees_data import load_csv
    from mqa.families._montreal_trees_records import dhp_profile
    rows = _raw_rows("north.csv", "utf-8")
    blank = sum(1 for r in rows if not r["DHP"].strip())
    zero = sum(1 for r in rows if r["DHP"].strip() and float(r["DHP"].replace(",", ".")) == 0)
    p = dhp_profile(load_csv(_sids("north.csv")[0]))
    assert (p["rows"], p["blank"], p["zero"]) == (len(rows), blank, zero)


def test_outremont_encoding_and_decimal_comma():
    from mqa.families._montreal_trees_data import encoding_info, load_csv, num
    sid = _sids("outremont.csv")[0]
    enc, off = encoding_info(sid)
    assert enc == "cp1252" and off is not None
    df = load_csv(sid)
    assert num(df["DHP"].head(1)).iloc[0] == float(df["DHP"].iloc[0].replace(",", "."))
    assert df["EMP_NO"].iloc[0].startswith("0")  # identifiers kept as strings


def test_key_uniqueness_recount():
    from mqa.families._montreal_trees_data import load_csv
    from mqa.families._montreal_trees_keys import key_stats
    rows = _raw_rows("north.csv", "utf-8")
    keys = {(r["Arrond"], r["Invent"], r["No_empl"]) for r in rows}
    k = key_stats(load_csv(_sids("north.csv")[0]), ["Arrond", "Invent", "No_empl"])
    assert (k["rows"], k["distinct"]) == (len(rows), len(keys))


def test_dictionary_and_coverage_codes_compared():
    out = _ask("Do the PDF and the coverage CSV agree on the code for L'Île-Bizard / Sainte-Geneviève?",
               "coverage.csv", "dictionary.pdf")
    assert "disagree" in out.lower() or "agree" in out.lower()
    assert "dictionary.pdf" in out and "coverage.csv" in out


def test_missing_borough_not_zero():
    out = _ask("I cannot find an Anjou row in the consolidated inventory. Is zero trees defensible?",
               "coverage.csv", "current.csv")
    assert "0 rows with ARROND = 10" in out and "not a borough with zero trees" in out


def test_composed_answer_verdict_follows_data():
    from mqa.families import montreal_trees
    from mqa.families._montreal_trees_data import load_csv
    from mqa.families._montreal_trees_records import dhp_profile
    q = Question("t", "c", "d", "There are no blank DHP values. Can I say every row has a positive diameter?", "",
                 _sids("outremont.csv"))
    R = Retrieval()
    montreal_trees.retrieve(q, Sources(q.source_ids), R)
    p = dhp_profile(load_csv(_sids("outremont.csv")[0]))
    assert R.draft().startswith("No." if p["zero"] + p["neg"] else "Yes.")


def test_unknown_question_falls_back():
    out = _ask("Tell me something about this file.", "north.csv")
    assert "north.csv" in out and "data rows" in out
