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


def test_stray_verdict_removed_only_for_non_yes_no_questions():
    assert agent.drop_stray_verdict("No, the share is 22.73%.", "What share of cells changed?") == "The share is 22.73%."
    assert agent.drop_stray_verdict("No, it is not.", "Is that enough? Give the count.") == "No, it is not."
    assert agent.drop_stray_verdict("Yes, 5 cells.", "For the zone, does it contain any cells?") == "Yes, 5 cells."


def test_score_prefers_supported_figures_over_refusals_and_inventions():
    t = {"question": "How many?", "context": "", "retrieved": "- count = 412 [E1]; change +24"}
    good = agent.score_answer("There were 412 records, 24 more than before.", t)
    refusal = agent.score_answer("The count cannot be determined from the sources provided here.", t)
    invented = agent.score_answer("There were 415 records, 24 more than before.", t)
    assert good > invented and good > refusal


def test_toolkit_answer_skips_the_model():
    seen = []

    def generate(convs, max_tokens, think, **kw):
        seen.extend(convs)
        return [("ANSWER: model text\nEVIDENCE: E1", 5) for _ in convs]

    tasks = [{"id": "a", "question": "How many?", "context": "", "retrieved": "- 4 [E1]", "tags": ["E1"], "draft": "There are 4."},
             {"id": "b", "question": "How many?", "context": "", "retrieved": "- 4 [E1]", "tags": ["E1"]}]
    ra, rb = agent.run(tasks, generate)
    assert ra["answer"] == "There are 4." and ra["calls"] == 0
    assert rb["answer"] == "model text" and rb["calls"] >= 2
    assert all("There are 4." not in c[1]["content"] or "b" for c in seen)
