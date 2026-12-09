# Audit brief: find and fix every lost point in ONE source family

Follow this brief step by step, in order. Do not skip steps. Do not do anything the brief does not ask for.

Repo root: `/Users/eugenius/Work/GenAI-for-Good-Challenge` (all paths below are relative to it).
Your family name is given in your task message. Below, `<family>` means that name.

## 0. Context in five lines

- Competition: Zindi "GenAI for Good: Cities Edition". 600 Test questions about municipal data files. We are 30th at 0.9329; first place is 0.9716. You are hunting the missing points.
- Each answer is checked by an LLM judge against a hidden, human-checked reference answer, split into required elements (each figure, name, date, verdict, and the one specific reason or caveat).
- Element score = 0.8 × correctness + 0.2 × correctness × evidence. Correctness and evidence are each 1, 0.5 or 0.
- So: a required element NOT WRITTEN in the answer sentence scores 0. A wrong unit, scope, period or rounding scores 0. An extra claim that is unsupported or contradicts the reference costs correctness. Evidence only counts when the element is correct.
- Our answers are composed by Python code (one module per family). You fix the code, never the answer text directly.

## 1. HARD RULES (breaking any of these disqualifies the team)

1. NEVER write a question ID, case ID or Test ID in code.
2. NEVER write an answer value read from the data (a number, name, date, list, count) as a literal in code. Every value must be computed or read from the source files when the code runs.
3. Route by question wording (regex/keywords on `q.question` / `q.context`) and parse parameters (IDs, years, thresholds, prices, radii) from the question text.
4. Templates must stay general: they must still work for another record, year or threshold of the same dataset.
5. NO execution on this machine. Do NOT run `python`, `pytest`, `pip`, `.venv/bin/python`, `run_pipeline.py`, or any shell data processing. Use ONLY the Read, Grep, Glob, Edit and Write tools. (Bash is allowed only for `ls`, `wc -l` and `git diff` on your own files.)
6. Edit ONLY: `5.scripts/mqa/families/<family>.py`, `5.scripts/mqa/families/_<family>_*.py` (existing or new helpers), `5.scripts/tests/test_<family>.py`, and new files `dev/audit/<family>.*`. NEVER edit `core.py`, `agent.py`, `run_pipeline.py`, another family's files, anything under `2.data/`, or the packet `dev/audit/<family>.md`.
7. Do not commit, push, or use git to change files.
8. Keep every Python file under 500 lines. If a file would pass 500 lines, move helpers into a new `_<family>_<part>.py` module.

## 2. Files you work with

| What | Path |
| --- | --- |
| Audit packet: every question of your family with question, Context, source paths, OUR SUBMITTED ANSWER + EVIDENCE (the version that scored 0.9329), and the retrieval text the answer was built from | `dev/audit/<family>.md` |
| Family code | `5.scripts/mqa/families/<family>.py` and `5.scripts/mqa/families/_<family>_*.py` |
| Shared API (read-only): `Question`, `Sources`, `Retrieval` (`R.fact`, `R.note`, `R.ev`, `R.answer`), `fmt`, `rnd`, `has`, `norm` | `5.scripts/mqa/core.py` |
| Tests | `5.scripts/tests/test_<family>.py` |
| Source files | `2.data/sources/...` (exact paths are listed at the top of the packet) |
| Older expected-answer notes by the code's author (a hint only, NOT independent, may be wrong) | `1.docs/expected/<family>.md` |
| Partial work by an earlier auditor who was stopped (may not exist for your family; unverified, may be incomplete or wrong) | `dev/audit/partial/<family>*.patch`, `dev/audit/partial/_<family>_*` |

## 3. What a reference answer looks like (from the 9 Train questions)

- Q: area of Liverpool zone 1912/A1 in hectares, 2 dp, British National Grid. REF: "Zone 1912/A1 has an area of 3.48 hectares, calculated from its published geometry in British National Grid metres." EVIDENCE: `zones-2026-06-23.geojson, properties.reference=1912/A1`
- Q: can we publish a zero share ... someone treated [z] entries as zeros? REF: "No. The workbook uses [z] to mean not applicable, not a measured zero. It does not support a metropolitan/non-metropolitan operating-revenue split for that year, so neither group can be assigned a zero share on that basis." EVIDENCE: `bus04ii.ods, BUS04aii row 3 and cells C26:D26; Notes, note 4`
- Q: average distance per bus journey ... which year's National Travel Survey stage length underlies it? REF: "The displayed totals imply about 6.07 kilometres per passenger journey. The estimate uses the 2024 National Travel Survey average stage length; it is not based on directly observed lengths for every bus trip." EVIDENCE: three bullets, two cells and one note.
- Q: which is closer to its 2019 total, London or rest of England? REF: "For the year ending March 2025, London's bus journeys were 82.85% of its year-ending-March 2019 total. England outside London was at 87.60%, so it was closer to its 2019 total." EVIDENCE: four cells, one per bullet.

Pattern: direct answer first (Yes/No only for yes/no questions), every requested figure with unit and the Context's rounding, then the ONE specific caveat taken from the source's own guide/notes. Evidence = exact original location (file + sheet and cell / record key / page / XML element / IFC entity).

## 4. Procedure

### Step A: read (no editing yet)
1. Read `dev/audit/<family>.md` completely.
2. Read EVERY guide-type source of your family in full: any file named like `Analysis.md`, `SourceGuide.*`, `ReadingGuide.*`, `README*`, `*metadata*`, `*dictionary*`, `Notes` sheets, PDF guides. These define the methods the reference answers used.
3. Read your family's code files completely.
4. If `dev/audit/partial/` has files for your family, read them. Treat them as suggestions to verify, not as correct.

### Step B: for EACH question, in packet order, fill in this checklist (keep it in your working notes)
1. REQUIRED ELEMENTS: list every element the reference must contain. Split the question at every "and", "which", "how many", "what", "why", "can we", "is it". Each requested figure, unit, rounding, entity, date, verdict and reason is one element.
2. CONVENTIONS: write down what the Context fixes: which file/sheet/snapshot, stored vs displayed values, rounding mode and decimals, CRS, period labels, inclusive vs exclusive thresholds, ties, null vs zero, duplicates.
3. INDEPENDENT CHECK: recompute the answer yourself from the source file wherever possible (Read the file; use Grep with `-c` or `output_mode: count` for counts in large files). Do not trust our code or the packet's retrieval text. If it truly cannot be checked without running code, mark it `NEEDS RUN` and add a check to the checks script (Step D).
4. CODE CHECK: find the code path that answered this question (search the module for the regex that matches its wording). Check its filter, denominator, boundaries (off-by-one, `<` vs `<=`), unit conversions, rounding, and the verdict logic against the guide's method.
5. COMPARE with OUR SUBMITTED ANSWER. Give exactly one primary verdict:
   - `OK`: all elements present and correct, evidence exact.
   - `WRONG`: a figure, entity, verdict or reason is incorrect, or the answer uses a less natural reading of the question.
   - `MISSING`: a required element is computed but not written in the answer sentence, or not computed at all.
   - `RISK`: an extra claim the question did not ask for that could be judged unsupported; a hedge where the reference would be firm; internal inconsistency.
   - `EVIDENCE`: an element has no evidence line, or its locator is vague (no cell/record/page/element), wrong, or its claim does not state the value.
   - `WORDING`: jargon, raw field codes without meaning, Python reprs (`{...}`, `None`, `nan`), garbled or overlong text, a missing Yes/No on a yes/no question.
6. CONFIDENCE: a percentage that the CURRENT answer earns full marks.

### Step C: fix
For every non-OK question where you are at least 80% sure of the fix:
1. Make the smallest edit in the code that fixes it. Keep the existing structure and helper functions.
2. Answers stay 1 to 4 sentences: direct answer, exact figures with units, then the one caveat grounded in a source sentence. Add figures the question asks for; never add padding or claims the question did not ask for.
3. Every new figure in an answer sentence must come from a variable computed in code, formatted with `fmt(...)` and the Context's rounding.
4. Every element in the answer needs an evidence line: register it with `R.ev(source_id, locator, claim)` where locator is the exact location and claim states the value (under about 90 characters).
5. After each edit, Read the edited region back and check: valid Python syntax, matching brackets and quotes, f-string braces, variables defined on every path, indentation.
6. If a fix could change OTHER questions of the family (a shared helper or regex), check each of those questions in the packet and say so in the findings.
7. If you are below 80% sure, do NOT edit: record it under "Open questions".
8. If you add or change a calculator, add one small plain-assert test to `5.scripts/tests/test_<family>.py` that follows the file's existing style (it must skip when `2.data` is absent, as the existing tests do).

### Step D: checks script (only if you have NEEDS RUN items)
Write `dev/audit/<family>.checks.py`. It will be run later as `python dev/audit/<family>.checks.py` from the repo root, with every package and the data present. Rules: start with `import sys; sys.path.insert(0, '5.scripts')`; import from `mqa.core` and your family modules or read files directly; print short labelled lines like `CHECK <id-prefix> <what>: <value>`; keep total output under 4,000 characters; no network; it must not write any file.

### Step E: write `dev/audit/<family>.findings.md` in exactly this format

```md
# <family> audit findings

| ID | Verdict | Confidence now | Notes / change |
| --- | --- | --- | --- |
| 1a2b3c4d | OK | 95% | ... |

## Open questions
1. <ID>: <doubt>. Settled by: <checks.py line or what to look at>.

## Changes made
1. <file>, <function>: <what changed>, <why>, <which questions it affects>.

## Needs a run
- <test names and checks.py lines that must be run, and what each result decides>
```

### Step F: final message to the main session (10 lines maximum)
Line 1: counts per verdict. Lines 2-4: the 3 most valuable fixes. Then: open questions that need a run, and any change that could affect other questions. Nothing else.

## 5. Common traps seen in this dataset (check each one that applies)
- `[z]`, `[x]`, `..`, `-`, blank: not zero; say what the source says they mean.
- Displayed (formatted) value vs stored cell value: follow the Context.
- Rounding: half-up vs bankers; round only at the end unless the Context says otherwise.
- A point record is not a building; a sample is not a census; an average of ratios is not a ratio of totals; correlation is not causation; a straight-line distance is not a route.
- Snapshots: two files of the same dataset on different dates are not the same population; join on IDs, never by row position.
- Units: m² vs ha vs ft² (US survey foot = 1200/3937 m), kWh vs MWh vs GWh, minutes vs h:mm, percent vs percentage points.
- Ties and "the largest/smallest": say if there is a tie.
- Date arithmetic: "excluding the starting day", inclusive/exclusive ends, time zones.
