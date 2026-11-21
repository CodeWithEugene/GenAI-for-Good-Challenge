"""The generative part: one model, at most MAX_CALLS calls and MAX_TOKENS generated tokens per question.

Per question:
  1. calc call   - the model writes a short Python program for any question-defined arithmetic
                   (rates, budgets, sums, ratios) over the retrieved facts, or says NO_CALC.
  2. repair call - only if that program failed; at most MAX_REPAIRS times.
  3. answer call - the model writes the answer and picks evidence tags.
Everything else (retrieval, parsing, spatial work, running the program) is deterministic.

This file imports only the standard library so it can run beside the model on the GPU host.
"""
from __future__ import annotations

import ast
import contextlib
import io
import math
import re
import statistics

MAX_CALLS = 15        # competition limit per question
MAX_TOKENS = 12_000   # competition limit per question, thinking included
MAX_REPAIRS = 2
CALC_TOKENS = 2_500
ANSWER_TOKENS = 3_000
FALLBACK_TOKENS = 1_500

CALC_SYSTEM = """You are a careful municipal data analyst. You receive a QUESTION, its CONTEXT (the conventions that apply) and RETRIEVED material computed from the source files by trusted tools.

Decide whether answering needs arithmetic that is NOT already stated in the FACTS, for example applying a rate, price, budget, cap or formula that the question defines, or combining several stated numbers.

If it does, reply with one Python code block that computes it and prints every result with a clear label and unit. Rules for the program:
- Copy input numbers exactly from FACTS or the QUESTION, at full precision. Never invent a number.
- Keep intermediate values unrounded. Round only when printing, with the decimals CONTEXT asks for, using fmt(value, decimals).
- fmt(value, decimals) is predefined and rounds half up. math is imported. No other imports, no file access.
- Keep it short: plain assignments and print calls.

If every number the answer needs is already in the FACTS, reply with exactly: NO_CALC"""

ANSWER_SYSTEM = """You are a careful municipal data analyst writing the final answer to a QUESTION for city staff. Use only the RETRIEVED material (FACTS, SOURCE NOTES, CALCULATION output) and the CONTEXT conventions. Never use outside knowledge and never invent a number, name or date.

Write the answer so that:
- every part of the question is answered directly, in the order asked; start with yes or no when the question is a yes/no question;
- each number is copied exactly as given (already rounded per CONTEXT) with its unit, period and scope;
- when the question asks whether something can be concluded, labelled, assumed or used, say what the sources do and do not support and give the specific reason from SOURCE NOTES or FACTS;
- when the sources cannot answer, say so plainly and name what is missing;
- it is plain English prose, 1 to 4 sentences, with no headings, no bullet points and no tags.

Then list the evidence tags (the codes in square brackets) that support what you wrote, most important first, at most 5.

Reply in exactly this format:
ANSWER: <your answer>
EVIDENCE: <tag>, <tag>"""


def user_block(task: dict, calc_out: str = "") -> str:
    parts = [f"QUESTION\n{task['question']}", f"CONTEXT\n{task['context']}", f"RETRIEVED\n{task['retrieved']}"]
    if calc_out:
        parts.append(f"CALCULATION output (from the program run on the facts)\n{calc_out}")
    return "\n\n".join(parts)


def fmt(x, nd: int = 2) -> str:
    from decimal import ROUND_HALF_UP, Decimal
    d = Decimal(repr(float(x))).quantize(Decimal(1).scaleb(-nd), rounding=ROUND_HALF_UP)
    return f"{d:,.{nd}f}"


_SAFE_BUILTINS = {n: __builtins__[n] if isinstance(__builtins__, dict) else getattr(__builtins__, n) for n in (
    "abs", "all", "any", "bool", "dict", "divmod", "enumerate", "float", "int", "len", "list", "max", "min",
    "pow", "print", "range", "repr", "reversed", "round", "set", "sorted", "str", "sum", "tuple", "zip", "format",
    "map", "filter", "isinstance", "True", "False", "None")}


def extract_code(text: str) -> str | None:
    m = re.search(r"```(?:python|py)?\s*\n(.*?)```", text, re.S)
    if m:
        return m.group(1).strip()
    return None


def run_calc(code: str) -> tuple[bool, str]:
    """Run model-written arithmetic. No imports, no attribute tricks, no I/O. Returns (ok, output)."""
    try:
        tree = ast.parse(code)
    except SyntaxError as e:
        return False, f"SyntaxError: {e}"
    for node in ast.walk(tree):
        if isinstance(node, (ast.Import, ast.ImportFrom)):
            names = [a.name for a in node.names] if isinstance(node, ast.Import) else [node.module]
            if set(names) - {"math", "statistics", "itertools"}:
                return False, "Error: imports are not allowed (math is already available)"
        if isinstance(node, ast.Attribute) and node.attr.startswith("_"):
            return False, "Error: private attributes are not allowed"
        if isinstance(node, ast.Name) and node.id in {"open", "eval", "exec", "__import__", "input", "compile"}:
            return False, f"Error: {node.id} is not allowed"
    import itertools
    env = {"__builtins__": {**_SAFE_BUILTINS, "__import__": lambda n, *a, **k: {"math": math, "statistics": statistics, "itertools": itertools}[n]},
           "math": math, "statistics": statistics, "itertools": itertools, "fmt": fmt}
    buf = io.StringIO()
    try:
        with contextlib.redirect_stdout(buf):
            exec(compile(tree, "<calc>", "exec"), env)  # noqa: S102 - restricted namespace, see checks above
    except Exception as e:  # noqa: BLE001
        return False, f"{type(e).__name__}: {e}"
    out = buf.getvalue().strip()
    return (True, out[:3000]) if out else (False, "Error: the program printed nothing")


def strip_think(text: str) -> str:
    """Drop reasoning. Text after the last </think> is the reply; an unclosed <think> means no reply."""
    if "</think>" in text:
        return text.rsplit("</think>", 1)[1].strip()
    return "" if "<think>" in text else text.strip()


def parse_answer(text: str, valid_tags: list[str]) -> tuple[str, list[str]]:
    text = strip_think(text)
    m = re.search(r"ANSWER:\s*(.*?)(?:\n\s*EVIDENCE:\s*(.*))?$", text, re.S)
    if m:
        answer, ev = m.group(1), m.group(2) or ""
    elif len(text) <= 1200:  # a short reply without the marker is still an answer
        answer, ev = text, ""
    else:  # long unmarked text is unfinished reasoning, not an answer
        return "", []
    answer = re.sub(r"\s*\[[A-Za-z0-9_.!:-]+\]", "", answer)       # drop inline tags
    answer = re.sub(r"^#+\s*", "", answer, flags=re.M)             # no markdown headings in an answer
    answer = re.sub(r"\s+", " ", answer).strip()
    tags = [t for t in re.findall(r"[A-Za-z0-9_.!:-]+", ev) if t in valid_tags]
    return answer, list(dict.fromkeys(tags))[:5]


def run(tasks: list[dict], generate) -> list[dict]:
    """tasks: {id, question, context, retrieved, tags}. generate(list_of_messages, max_tokens, think) ->
    list of (text, n_generated_tokens). Returns one result per task with a call and token ledger."""
    res = {t["id"]: {"id": t["id"], "calls": 0, "tokens": 0, "calc_code": "", "calc_out": "", "log": []} for t in tasks}

    def wave(items, system, build_user, max_tokens, think, stage):
        items = [t for t in items if res[t["id"]]["calls"] < MAX_CALLS and res[t["id"]]["tokens"] + max_tokens <= MAX_TOKENS]
        outs = generate([[{"role": "system", "content": system}, {"role": "user", "content": build_user(t)}] for t in items],
                        max_tokens, think)
        for t, (text, n) in zip(items, outs):
            r = res[t["id"]]
            r["calls"] += 1
            r["tokens"] += n
            r["log"].append({"stage": stage, "tokens": n, "text": text})
        return items, [o[0] for o in outs]

    # 1. calc
    pending = []
    items, outs = wave(tasks, CALC_SYSTEM, user_block, CALC_TOKENS, True, "calc")
    for t, text in zip(items, outs):
        code = extract_code(strip_think(text))
        if code:
            ok, out = run_calc(code)
            res[t["id"]].update(calc_code=code, calc_out=out if ok else "")
            if not ok:
                pending.append((t, code, out))
    # 2. repairs
    for _ in range(MAX_REPAIRS):
        if not pending:
            break
        errs = {t["id"]: (code, err) for t, code, err in pending}
        items, outs = wave([t for t, _, _ in pending], CALC_SYSTEM,
                           lambda t: user_block(t) + f"\n\nYour previous program failed.\n```python\n{errs[t['id']][0]}\n```\n"
                                                     f"Error: {errs[t['id']][1]}\nReply with a corrected program.",
                           CALC_TOKENS, False, "repair")
        pending = []
        for t, text in zip(items, outs):
            code = extract_code(text)
            if not code:
                continue
            ok, out = run_calc(code)
            res[t["id"]].update(calc_code=code, calc_out=out if ok else "")
            if not ok:
                pending.append((t, code, out))
    # 3. answer
    items, outs = wave(tasks, ANSWER_SYSTEM, lambda t: user_block(t, res[t["id"]]["calc_out"]), ANSWER_TOKENS, True, "answer")
    for t, text in zip(items, outs):
        answer, tags = parse_answer(text, t["tags"])
        res[t["id"]].update(answer=answer, evidence_tags=tags)
    # 4. fallback: thinking ran out of budget or the reply was unusable, so answer once without thinking
    retry = [t for t in tasks if not res[t["id"]].get("answer")]
    items, outs = wave(retry, ANSWER_SYSTEM, lambda t: user_block(t, res[t["id"]]["calc_out"]), FALLBACK_TOKENS, False, "answer_nothink")
    for t, text in zip(items, outs):
        answer, tags = parse_answer(text, t["tags"])
        res[t["id"]].update(answer=answer, evidence_tags=tags)
    for r in res.values():
        assert r["calls"] <= MAX_CALLS and r["tokens"] <= MAX_TOKENS, r["id"]
        r.setdefault("answer", "")
        r.setdefault("evidence_tags", [])
    return [res[t["id"]] for t in tasks]
