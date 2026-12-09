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
REVISE_TOKENS = 1_200
SAMPLES = int(__import__("os").environ.get("MQA_SAMPLES", "0"))  # extra sampled answer candidates
SAMPLE_TOKENS = 700
SAMPLE_TEMPERATURE = 0.7
REVISE = __import__("os").environ.get("MQA_REVISE") == "1"
REVISE_PASSES = int(__import__("os").environ.get("MQA_REVISE_PASSES", "1"))

REVISE_SYSTEM = """You check a DRAFT answer against trusted FACTS computed from the source files.

Rewrite the DRAFT so that it:
- keeps every correct statement it already makes;
- adds any number, count, identifier, name or date from the FACTS that directly answers a part of the QUESTION but is missing from the DRAFT (for comparisons: both values and the difference);
- removes any statement that contradicts the FACTS or claims that given information is missing;
- stays plain English, at most 5 sentences, with no tags.

Reply in exactly this format:
ANSWER: <revised answer>
EVIDENCE: <tag>, <tag>"""

CALC_SYSTEM = """You are a careful municipal data analyst. You receive a QUESTION, its CONTEXT (the conventions that apply) and RETRIEVED material computed from the source files by trusted tools.

Decide whether answering needs arithmetic that is NOT already stated in the FACTS, for example applying a rate, price, budget, cap or formula that the question defines, or combining several stated numbers.

If it does, reply with one Python code block that computes it and prints every result with a clear label and unit. Rules for the program:
- Copy input numbers exactly from FACTS or the QUESTION, at full precision. Never invent a number.
- Keep intermediate values unrounded. Round only when printing, with the decimals CONTEXT asks for, using fmt(value, decimals).
- fmt(value, decimals) is predefined and rounds half up. math is imported. No other imports, no file access.
- Keep it short: plain assignments and print calls.

If every number the answer needs is already in the FACTS, reply with exactly: NO_CALC"""

ANSWER_SYSTEM = """You write the final answer to a QUESTION for city staff. Trusted tools have already read the source files and computed everything: the FACTS are correct and complete. Your job is only to turn the relevant FACTS into a short, direct answer.

Rules:
1. Answer every part of the question, in the order asked, by restating the FACTS that answer it. Always include the specific numbers, counts, identifiers, field values, names and dates from those FACTS, also when the answer is Yes or No: give the figures behind the verdict. Copy them exactly as written (they are already rounded correctly), with units.
2. Never contradict a FACT. Never say information is missing, unavailable or impossible to calculate when a FACT gives it.
3. Start with "Yes" or "No" only if the question itself is a yes/no question, and then follow what the FACTS say.
4. When the question compares values or periods, give each value and the difference (and the percentage when the FACTS give one).
5. When the question asks whether something can be concluded, labelled, assumed, merged, used or trusted, give the limitation stated in the FACTS or SOURCE NOTES in one sentence.
6. Say that the sources cannot answer only when the FACTS themselves say so.
7. Plain English, 1 to 5 sentences, no headings, no lists, no tags in the answer text. Do not add caveats the question did not ask for.

Then list the evidence tags (codes in square brackets) of the FACTS and SOURCE NOTES you used, most important first, at most 5.

Example
QUESTION: How many trees were planted in Ward 3 in 2021, and is that more than in 2020?
FACTS:
- Ward 3 plantings: 2021 = 412 [C14]; 2020 = 388 [C13]; change = +24 (6.19%).
SOURCE NOTES:
- Counts are planting records, not surviving trees [N1].
Reply:
ANSWER: Ward 3 recorded 412 tree plantings in 2021, which is 24 more (6.19%) than the 388 recorded in 2020.
EVIDENCE: C14, C13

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


def _numset(text: str) -> set:
    return set(re.findall(r"\d[\d,]*(?:\.\d+)?", text))


def strip_think(text: str) -> str:
    """Drop reasoning. Text after the last </think> is the reply; an unclosed <think> means no reply."""
    if "</think>" in text:
        return text.rsplit("</think>", 1)[1].strip()
    return "" if "<think>" in text else text.strip()


def parse_answer(text: str, valid_tags: list[str]) -> tuple[str, list[str]]:
    text = strip_think(text)
    m = re.search(r"ANSWER:\s*(.*?)(?:\s*EVIDENCE:\s*(.*))?$", text, re.S)
    if m:
        answer, ev = m.group(1), m.group(2) or ""
    elif len(text) <= 1200:  # a short reply without the marker is still an answer
        answer, ev = text, ""
    else:  # long unmarked text is unfinished reasoning, not an answer
        return "", []
    answer, _, ev2 = answer.partition("EVIDENCE:")                   # evidence written inside the answer
    ev = ev or ev2
    answer = re.sub(r"\s*\[[A-Za-z0-9_.!:-]+\]", "", answer)       # drop inline tags
    if "{" in answer:  # a leaked python repr such as {'solid dot': 2, 'x': 8} -> "solid dot 2, x 8"

        def _flat(match):
            items = re.findall(r"'([^']+)'\s*(?::\s*([^,}]+))?", match.group(0))
            return " " + ", ".join((_k + " " + _v.strip().strip("'") if _v and _v.strip() else _k) for _k, _v in items) + " "

        answer = re.sub(r"\{[^{}]*\}", _flat, answer)
        answer = re.sub(r"\s{2,}", " ", answer)
        answer = re.sub(r"\s+([.,;:])", r"\1", answer).strip()
    answer = re.sub(r"^#+\s*", "", answer, flags=re.M)             # no markdown headings in an answer
    answer = re.sub(r"\s+", " ", answer).strip()
    tags = [t for t in re.findall(r"[A-Za-z0-9_.!:-]+", ev) if t in valid_tags]
    return answer, list(dict.fromkeys(tags))[:5]


_REFUSAL = re.compile(r"cannot be (answered|calculated|determined|estimated)|not (provided|available|stated|given)|"
                      r"impossible|insufficient|do(es)? not (include|provide|contain|give|show)|lacks? ", re.I)


def score_answer(answer: str, task: dict, calc_out: str = "") -> float:
    """Deterministic quality score for choosing among candidate answers (no model involved).

    Rewards figures taken from the retrieved facts, penalises figures found nowhere in the inputs
    (likely invented), unwarranted refusals and empty or stub answers.
    """
    if not answer:
        return -1e9
    source = task["retrieved"] + "\n" + task["question"] + "\n" + task["context"] + "\n" + calc_out
    src_nums = {n.replace(",", "") for n in _numset(source)}
    ans_nums = {n.replace(",", "") for n in _numset(answer)}
    invented = len(ans_nums - src_nums)
    covered = len(ans_nums & src_nums)
    refusal = bool(_REFUSAL.search(answer)) and not _REFUSAL.search(task["retrieved"][:4000])
    short = len(answer) < 60
    return 2.0 * min(covered, 8) - 4.0 * invented - 6.0 * refusal - 3.0 * short + min(len(answer), 600) / 300


_AUX = {"is", "are", "was", "were", "can", "could", "does", "do", "did", "should", "would", "will", "has", "have",
        "had", "may", "might", "must", "shall", "isn't", "aren't", "doesn't", "don't", "didn't", "can't", "won't"}


def is_yes_no(question: str) -> bool:
    """True if any sentence of the question is a yes/no question (starts with an auxiliary verb)."""
    for sent in re.split(r"[.?!,;:—\n]", question):
        words = re.findall(r"[A-Za-z']+", sent.lower())
        if words and words[0] in _AUX:
            return True
        if len(words) > 1 and words[0] in {"so", "and", "but", "then", "also", "or"} and words[1] in _AUX:
            return True
    return False


def drop_stray_verdict(answer: str, question: str) -> str:
    """Remove a leading Yes/No that answers nothing when the question asks no yes/no question."""
    if is_yes_no(question):
        return answer
    m = re.match(r"^(yes|no)\b[,.;:!]?\s+", answer, re.I)
    if not m:
        return answer
    rest = answer[m.end():]
    return rest[:1].upper() + rest[1:] if rest else answer


def run(tasks: list[dict], generate) -> list[dict]:
    """tasks: {id, question, context, retrieved, tags}. generate(list_of_messages, max_tokens, think) ->
    list of (text, n_generated_tokens). Returns one result per task with a call and token ledger."""
    res = {t["id"]: {"id": t["id"], "calls": 0, "tokens": 0, "calc_code": "", "calc_out": "", "log": []} for t in tasks}
    # answers composed by the toolkits need no model call
    for t in tasks:
        if t.get("draft"):
            res[t["id"]].update(answer=t["draft"], evidence_tags=[], source="toolkit")
    all_tasks, tasks = tasks, [t for t in tasks if not t.get("draft")]

    def wave(items, system, build_user, max_tokens, think, stage, **sampling):
        items = [t for t in items if res[t["id"]]["calls"] < MAX_CALLS and res[t["id"]]["tokens"] + max_tokens <= MAX_TOKENS]
        outs = generate([[{"role": "system", "content": system}, {"role": "user", "content": build_user(t)}] for t in items],
                        max_tokens, think, **sampling)
        for t, (text, n) in zip(items, outs):
            r = res[t["id"]]
            r["calls"] += 1
            r["tokens"] += n
            r["log"].append({"stage": stage, "tokens": n, "text": text})
        # a reply that hit its token cap is unfinished: drop it so the next stage treats it as missing
        return items, [o[0] if o[1] < max_tokens else "" for o in outs]

    # 1. calc
    pending = []
    items, outs = wave(tasks, CALC_SYSTEM, user_block, CALC_TOKENS, False, "calc")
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
    build = lambda t: user_block(t, res[t["id"]]["calc_out"])  # noqa: E731
    cands = {t["id"]: [] for t in tasks}
    items, outs = wave(tasks, ANSWER_SYSTEM, build, ANSWER_TOKENS, True, "answer")
    for t, text in zip(items, outs):
        cands[t["id"]].append(parse_answer(text, t["tags"]))
    for k in range(SAMPLES):  # sampled alternatives, each one counted as a call
        items, outs = wave(tasks, ANSWER_SYSTEM, build, SAMPLE_TOKENS, False, f"sample{k + 1}",
                           temperature=SAMPLE_TEMPERATURE, seed=k + 1)
        for t, text in zip(items, outs):
            cands[t["id"]].append(parse_answer(text, t["tags"]))
    for t in tasks:
        cs = [c for c in cands[t["id"]] if c[0]]
        if cs:
            scored = [(score_answer(a, t, res[t["id"]]["calc_out"]), -i, a, g) for i, (a, g) in enumerate(cs)]
            best = max(scored)
            res[t["id"]].update(answer=best[2], evidence_tags=best[3], chosen=-best[1], n_candidates=len(cs))
    # 3b. optional revise: add figures the draft left out
    for _pass in range(REVISE_PASSES if REVISE else 0):
        todo = [t for t in tasks if res[t["id"]].get("answer")]
        items, outs = wave(todo, REVISE_SYSTEM,
                           lambda t: user_block(t, res[t["id"]]["calc_out"]) + f"\n\nDRAFT\n{res[t['id']]['answer']}",
                           REVISE_TOKENS, False, f"revise{_pass + 1}")
        for t, text in zip(items, outs):
            answer, tags = parse_answer(text, t["tags"])
            draft = res[t["id"]]["answer"]
            # a revision may only add: it must keep every number of the draft and not be shorter
            if answer and _numset(draft) <= _numset(answer) and len(answer) >= 0.9 * len(draft):
                res[t["id"]].update(answer=answer, evidence_tags=tags or res[t["id"]]["evidence_tags"], revised=True)
    # 4. fallback: thinking ran out of budget or the reply was unusable, so answer once without thinking
    retry = [t for t in tasks if not res[t["id"]].get("answer")]
    items, outs = wave(retry, ANSWER_SYSTEM, lambda t: user_block(t, res[t["id"]]["calc_out"]), FALLBACK_TOKENS, False, "answer_nothink")
    for t, text in zip(items, outs):
        answer, tags = parse_answer(text, t["tags"])
        res[t["id"]].update(answer=answer, evidence_tags=tags)
    for t in tasks:
        r = res[t["id"]]
        if r.get("answer"):
            r["answer"] = drop_stray_verdict(r["answer"], t["question"])
    tasks = all_tasks
    for r in res.values():
        assert r["calls"] <= MAX_CALLS and r["tokens"] <= MAX_TOKENS, r["id"]
        r.setdefault("answer", "")
        r.setdefault("evidence_tags", [])
    return [res[t["id"]] for t in tasks]
