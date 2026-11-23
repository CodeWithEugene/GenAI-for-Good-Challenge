"""Local driver.

    python 5.scripts/run_pipeline.py tasks --split Test --out tasks.jsonl      deterministic retrieval
    python 5.scripts/run_gpu.py --tasks tasks.jsonl --out results.jsonl ...    the model (GPU)
    python 5.scripts/run_pipeline.py submit --tasks tasks.jsonl --results results.jsonl --out 4.submissions/x.md
"""
import argparse
import json
import os
import re
import sys
import traceback

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mqa import families  # noqa: E402
from mqa.core import load_questions, manifest  # noqa: E402

MAX_BYTES = 1_000_000  # a 415 KB file scored on 22 November, so the reported 256 KiB limit does not apply


def cmd_tasks(args):
    qs = load_questions(args.split)
    if args.only:
        qs = [q for q in qs if q.id.startswith(tuple(args.only.split(",")))]
    n_err = 0
    with open(args.out, "w", encoding="utf-8") as f:
        for q in qs:
            try:
                R = families.retrieve(q)
                rendered, err = R.render(), ""
            except Exception:  # noqa: BLE001 - one bad question must not stop the batch
                R, rendered, err = None, "(retrieval failed; no facts available)", traceback.format_exc()
                n_err += 1
            f.write(json.dumps({
                "id": q.id, "case_id": q.case_id, "domain": q.domain, "question": q.question, "context": q.context,
                "family": R.family if R else "error", "retrieved": rendered,
                "tags": [e[0] for e in R.evidence] if R else [],
                "draft": R.draft() if R else "",
                "evidence": {e[0]: list(e[1:]) for e in R.evidence} if R else {}, "error": err,
            }, ensure_ascii=False) + "\n")
    print(f"{len(qs)} tasks written to {args.out}; {n_err} retrieval errors")


def _nums(text):
    """Numbers as normalised strings: '1,964.06' -> '1964.06'; years and small integers included."""
    return {m.replace(",", "").rstrip("0").rstrip(".") if "." in m else m.replace(",", "")
            for m in re.findall(r"\d[\d,]*(?:\.\d+)?", text)}


def pick_evidence(answer, retrieved, all_tags, model_tags, cap=5):
    """Tags whose retrieved lines share numbers with the answer, in retrieval order, then the model's picks.

    The 2B model often cites neighbouring cells; a tag whose own fact line carries a number the answer
    states is a better locator for that claim.
    """
    ans = _nums(answer)
    scored = []
    for tag in all_tags:
        near, line_nums = set(), set()
        for ln in retrieved.splitlines():
            if f"[{tag}]" not in ln:
                continue
            line_nums |= _nums(ln)
            if ln.startswith(f"[{tag}]"):  # the tag's own evidence line: its claim states the value
                near |= _nums(ln.split(":", 1)[-1])
            for seg in re.findall(r"([^\[\];]{0,90})\[" + re.escape(tag) + r"\]", ln):
                near |= _nums(seg)
        score = 2 * len(ans & near) + len(ans & line_nums)
        if score:
            scored.append((-score, all_tags.index(tag), tag))
    chosen = [t for _, _, t in sorted(scored)]
    for t in model_tags:
        if t not in chosen:
            chosen.append(t)
    return chosen[:cap] or all_tags[:2]


def _tags(t, r):
    """A toolkit-composed answer cites everything its toolkit registered: the number-overlap pick dropped
    the guide and dictionary lines that support the reason behind a verdict."""
    if r.get("source") == "toolkit":
        return t["tags"]
    return pick_evidence(r["answer"], t["retrieved"], t["tags"], r["evidence_tags"])


def _ev_line(ev, claim_cap=240):
    sid, loc, claim = ev
    claim = claim if len(claim) <= claim_cap else claim[:claim_cap - 1].rstrip() + "…"
    name = manifest().get(sid, {}).get("Original_File", "")
    if name and name.lower() not in loc.lower():  # reference evidence names the original file
        loc = f"{name}, {loc}"
    return f"- {sid} | {loc} | {claim}"


def cmd_submit(args):
    tasks = {t["id"]: t for t in map(json.loads, open(args.tasks, encoding="utf-8"))}
    results = {r["id"]: r for r in map(json.loads, open(args.results, encoding="utf-8"))}
    order = [q.id for q in load_questions("Test")]
    answers, ev_lines = {}, {}
    for qid in order:
        t, r = tasks[qid], results[qid]
        answer = r["answer"].strip() or "The supplied sources do not provide enough information to answer this question."
        assert not re.search(r"^## ", answer, re.M) and "\n" not in answer
        answers[qid] = answer
        tags = _tags(t, r)
        ev_lines[qid] = [_ev_line(t["evidence"][tag]) for tag in tags] or ["- none | none | no supporting source location found"]

    # fit the byte budget: every answer in full with its best evidence line, then add further lines round-robin
    def render(keep):
        return "# Submission\n" + "".join(
            f"\n## {q}\n\n{answers[q]}\n\n### Evidence\n" + "\n".join(ev_lines[q][:keep[q]]) + "\n" for q in order)
    keep = {q: 1 for q in order}
    size = len(render(keep).encode("utf-8"))
    # too big even with one line each: shorten evidence claims, then trim the longest answers at sentence ends
    for cap in (45, 25):
        if size <= args.max_bytes:
            break
        for q in order:
            t, r = tasks[q], results[q]
            tags = _tags(t, r)
            ev_lines[q] = [_ev_line(t["evidence"][tag], cap) for tag in tags] or ev_lines[q]
        size = len(render(keep).encode("utf-8"))
    trimmed = 0
    while size > args.max_bytes:
        multi = [k for k in order if len(re.split(r"(?<=[.!?])\s+", answers[k])) > 1]
        if not multi:
            break
        q = max(multi, key=lambda k: len(answers[k]))
        sents = re.split(r"(?<=[.!?])\s+", answers[q])
        cut = " ".join(sents[:-1])
        size -= len(answers[q].encode("utf-8")) - len(cut.encode("utf-8"))
        answers[q] = cut
        trimmed += 1
    assert size <= args.max_bytes, f"cannot fit {args.max_bytes} bytes"
    if trimmed:
        print(f"note: trimmed the last sentence of the longest answers {trimmed} times to fit the byte budget")
    for depth in range(2, 13):
        for q in order:
            if len(ev_lines[q]) >= depth:
                extra = len(ev_lines[q][depth - 1].encode("utf-8")) + 1
                if size + extra <= args.max_bytes:
                    keep[q] = depth
                    size += extra
    text = render(keep)
    assert re.findall(r"^## (.+)$", text, re.M) == order, "IDs must match Test.csv order exactly"
    assert text.count("### Evidence") == len(order)
    size = len(text.encode("utf-8"))
    assert size <= args.max_bytes, f"submission is {size} bytes, over {args.max_bytes}"
    with open(args.out, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    lines = sum(keep.values())
    print(f"validation OK: {len(order)} answers, {lines} evidence lines ({lines / len(order):.2f} per answer), {size} bytes -> {args.out}")


def cmd_show(args):
    """Print the retrieval for questions whose ID starts with a prefix, or for a whole family."""
    import time
    for split in ("Train", "Test"):
        for q in load_questions(split):
            fam = families.find(q).__name__.rsplit(".", 1)[-1]
            if not (q.id.startswith(tuple(args.what.split(","))) or fam == args.what):
                continue
            t0 = time.time()
            try:
                text = families.retrieve(q).render()
            except Exception:  # noqa: BLE001
                text = "RETRIEVAL FAILED\n" + traceback.format_exc()
            print("=" * 100 + f"\n[{q.id}] family={fam} ({time.time() - t0:.1f}s, {len(text)} chars)\nQ: {q.question}\nCONTEXT: {q.context}\n")
            print(text)
            if q.answer:
                print(f"\nREFERENCE: {q.answer}\nREFERENCE EVIDENCE: {list(q.evidence)}")


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    sub = p.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("tasks"); a.add_argument("--split", default="Test"); a.add_argument("--out", required=True); a.add_argument("--only", default="")
    b = sub.add_parser("submit"); b.add_argument("--tasks", required=True); b.add_argument("--results", required=True); b.add_argument("--out", required=True); b.add_argument("--max-bytes", type=int, default=MAX_BYTES)
    c = sub.add_parser("show"); c.add_argument("what", help="ID prefix(es), comma separated, or a family name")
    args = p.parse_args()
    {"tasks": cmd_tasks, "submit": cmd_submit, "show": cmd_show}[args.cmd](args)
