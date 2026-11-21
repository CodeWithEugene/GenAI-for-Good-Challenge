"""Agent loop: arithmetic sandbox, answer parsing and the call and token ledger."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from mqa import agent  # noqa: E402


def test_calc_runs_arithmetic_and_rounds_half_up():
    ok, out = agent.run_calc("x = 0.125\nprint('v', fmt(x, 2), fmt(2.675, 2))")
    assert ok and out == "v 0.13 2.68"


def test_calc_refuses_imports_files_and_dunders():
    for code in ("import os", "open('x')", "().__class__", "print()"):
        assert not agent.run_calc(code)[0], code


def test_parse_answer_keeps_only_known_tags_and_strips_inline_tags():
    a, tags = agent.parse_answer("<think>hm</think>ANSWER: Rose by 5 GWh [AA9].\nEVIDENCE: AA9, nope, Z9", ["AA9", "Z9"])
    assert a == "Rose by 5 GWh." and tags == ["AA9", "Z9"]


def test_run_stays_inside_budget_and_repairs_once():
    calls = []

    def generate(convs, max_tokens, think, **kw):
        out = []
        for c in convs:
            user = c[1]["content"]
            calls.append(user)
            if c[0]["content"] == agent.CALC_SYSTEM:
                out.append(("```python\nprint('total', fmt(2*3, 2))\n```" if "failed" in user else "```python\nprint(1/0)\n```", 20))
            else:
                assert "total 6.00" in user
                out.append(("ANSWER: Six.\nEVIDENCE: E1", 10))
        return out

    r = agent.run([{"id": "q", "question": "?", "context": "", "retrieved": "- two times three [E1]", "tags": ["E1"]}], generate)[0]
    assert r["answer"] == "Six." and r["evidence_tags"] == ["E1"]
    assert r["calls"] == 3 and r["tokens"] == 50 and r["calls"] <= agent.MAX_CALLS
