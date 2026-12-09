"""Audit run for molab: compile, tests, family checks scripts, full Test retrieval, diff against the 0.9329 drafts.

Run from the repo root with the retrieval venv: python dev/audit/run_audit.py [stage ...]
Stages: compile tests checks tasks diff (default: all). Writes outputs/audit/*.txt and outputs/tasks_test.jsonl.
"""
import glob
import json
import os
import subprocess
import sys

OUT = "outputs/audit"
os.makedirs(OUT, exist_ok=True)
BASE = "dev/audit/base_tasks_test.jsonl"  # retrieval behind the 0.9329 submission (teammate run, 8 Dec)


def run(name, cmd, t=3000):
    r = subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=t)
    text = r.stdout + ("\nSTDERR:\n" + r.stderr if r.stderr.strip() else "") + f"\nEXIT={r.returncode}\n"
    open(f"{OUT}/{name}.txt", "w").write(text)
    return r.returncode, text


def stage_compile():
    code, text = run("compile", f"{sys.executable} -m compileall -q 5.scripts dev/audit")
    print("compile EXIT", code, text[-1500:] if code else "")


def stage_tests():
    code, text = run("tests", f"{sys.executable} -m pytest -q --no-header -p no:cacheprovider 5.scripts/tests 2>&1 | tail -60", 3000)
    print("tests:", text.strip().splitlines()[-2] if text.strip() else "?")


def stage_checks():
    for p in sorted(glob.glob("dev/audit/*.checks.py")):
        fam = os.path.basename(p).split(".")[0]
        code, text = run(f"checks_{fam}", f"{sys.executable} {p}", 1500)
        print(f"checks {fam}: EXIT={code}, {len(text)} chars")


def stage_tasks():
    code, text = run("tasks", f"{sys.executable} 5.scripts/run_pipeline.py tasks --split Test --out outputs/tasks_test.jsonl", 3000)
    print(text.strip().splitlines()[-2] if code == 0 else text[-2000:])


def stage_diff():
    old = {t["id"]: t for t in map(json.loads, open(BASE, encoding="utf-8"))}
    new = {t["id"]: t for t in map(json.loads, open("outputs/tasks_test.jsonl", encoding="utf-8"))}
    lines, n_ans, n_ev, lost, err = [], 0, 0, [], []
    for i, t in new.items():
        o = old.get(i, {})
        if t["error"]:
            err.append(i)
        if o.get("draft") and not t["draft"]:
            lost.append(i)
        ev_o = sorted(map(tuple, (o.get("evidence") or {}).values()))
        ev_n = sorted(map(tuple, t["evidence"].values()))
        if t["draft"] != o.get("draft"):
            n_ans += 1
            lines.append(f"\n### {i[:8]} {t['family']} ANSWER CHANGED\nOLD: {o.get('draft')}\nNEW: {t['draft']}")
        if ev_n != ev_o:
            n_ev += 1
            lines.append(f"\n### {i[:8]} {t['family']} EVIDENCE CHANGED\n- " + "\n- ".join(" | ".join(map(str, e)) for e in ev_n if e not in ev_o)
                         + "\nREMOVED:\n- " + "\n- ".join(" | ".join(map(str, e)) for e in ev_o if e not in ev_n))
    head = (f"answers changed {n_ans}, evidence changed {n_ev}, errors {len(err)} {[e[:8] for e in err]}, "
            f"drafts lost {len(lost)} {[e[:8] for e in lost]}, no draft {[i[:8] for i, t in new.items() if not t['draft']]}")
    open(f"{OUT}/diff.txt", "w").write(head + "\n" + "\n".join(lines))
    print(head)


if __name__ == "__main__":
    stages = sys.argv[1:] or ["compile", "tests", "checks", "tasks", "diff"]
    for s in stages:
        globals()[f"stage_{s}"]()
