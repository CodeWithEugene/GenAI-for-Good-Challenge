import os
import sys

import pytest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from mqa.core import DATA, manifest  # noqa: E402

pytestmark = pytest.mark.skipif(not (DATA / "SourceManifest.csv").exists(), reason="2.data absent")


def _path(name):
    sid = next(s for s, r in manifest().items() if r["Original_File"] == name)
    return str(DATA / manifest()[sid]["File"])


def test_colour_classes():
    from mqa.families import _tombstone_ocr as T
    assert T.colour_class((211, 189, 165)) == "brown"    # tan wash
    assert T.colour_class((218, 206, 168)) == "yellow"
    assert T.colour_class((218, 183, 177)) == "red"      # pink wash
    assert T.colour_class((227, 221, 207)) == "paper"
    assert T.colour_class((40, 40, 40)) == "ink"


def test_vote_folds_ocr_digit_confusions():
    from mqa.families import _tombstone_ocr as T
    assert T.vote(["SS Hydrants", "55 Hydrants", "33 Hydrants"], r"(\S+)\s+Hyd")[:2] == ("55", 2)
    assert T.vote(["q independent", "4 independent", "7 x"], r"(\S+)\s+indep", leading=True)[:2] == ("4", 2)


def test_fire_department_note_is_read():
    from mqa.families import _tombstone_ocr as T
    tx = T.block_texts(_path("tombstone-1.jpg"), "notes", script=True)
    carts = T.vote(tx, r"^\W*(\S{1,2})\s+.{0,30}?[HFA]l?[o0]se\s*[CG]", leading=True)
    hose = T.vote(tx, r"[CG]\w{0,3}[rt]\w{0,2}s\W+(\S{4,5})\s")
    assert carts[0] == "4" and hose[0] == "2000"
    from mqa.families import tombstone as TB
    val, text, _ = TB.hydrants(_path("tombstone-1.jpg"), tx)
    assert val in ("55", None) and "55" in text  # never a confident wrong count; 55 at least among readings


def test_key_colour_code_and_index():
    from mqa.core import Retrieval, Sources
    from mqa.families import tombstone as TB
    ids = tuple(s for s, r in manifest().items() if r["Original_File"] in (TB.S1, TB.S2, TB.AN, TB.SG))
    S = Sources(ids)
    key, _ = TB.key_colours(S, Retrieval())
    assert key["YELLOW"][0] == "FRAME"
    assert key.get("GREEN", ("SPECIALS",))[0] == "SPECIALS" and key.get("BROWN", ("ADOBE",))[0] == "ADOBE"
    assert TB.index_lookup(S.path(TB.S1), "Pioneer Livery")[0][0] == "2"
    assert TB.is_street(S, "Fremont") and not TB.is_street(S, "Pioneer Livery")  # a ditto 'Livery,' is no street


def test_storey_words():
    from mqa.families import _tombstone_cells as C
    assert [C._storeys(v) for v in ("1", "2", "1½")] == ["one storey", "two storeys", "one and a half storeys"]
    assert C.storey_read("unused.jpg", "Fire Eng. Ho.") is None  # no lettering window defined: no read, no claim
