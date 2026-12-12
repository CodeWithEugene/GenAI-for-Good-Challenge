# Strategy and decision log

The goal is first place. On 21 November 2026 first place was 0.9696 (see `research.md`). This file records each decision, why it was made, and what was measured. Newest entries go at the bottom of the log.

## Strategy

1. **Compute the facts in code, let the model only write.** The score rewards exact numbers with the right unit and scope, and the reason behind a yes or no. A 2B model can paraphrase supplied facts but not reliably derive them. Each source family gets a deterministic toolkit; the model writes 1 to 4 sentences from its output.
2. **Cover every case.** Cases weigh equally within a domain, so the five one-question rail-station cases matter as much as large families. All 30 families have their own toolkit; none relies on the generic fallback.
3. **Carry the caveat.** Many questions test whether the answer notices what the data does not support. Toolkits quote the relevant guide or metadata sentence as a note with a locator, so the answer can state the reason and cite it.
4. **Evidence is 20% of each correct element.** Locators name the original file and location (cell, page, record key, feature, IFC entity), not the challenge Source ID alone.
5. **Validate offline.** With one submission a day, the leaderboard is not a development loop. Each toolkit reproduces Train reference numbers where its family has Train questions, has unit tests on the real files, and has a per-question expected-answer checklist written independently for review.

## Decisions

| Date | Decision | Why |
| --- | --- | --- |
| 2026-11-21 | Qwen3.5-2B as the only generative model | Newest Apache 2.0 model in the 3B class (2.27B parameters); thinking mode available; runs in vLLM 0.34 |
| 2026-11-21 | Deterministic per-family toolkits | Staff ruling of 13 November allows reusable readers, calculators and retrieval tools built after inspecting Test material; forbids hard-coded answers and ID lookups |
| 2026-11-21 | The model writes arithmetic as code, executed in a sandbox | Small models make arithmetic slips; the sandbox prints exact results that the answer step copies |
| 2026-11-21 | Thinking mode for the calc and answer calls, no-thinking fallback | Thinking helps multi-part answers; greedy thinking can exhaust the budget, so a short no-thinking retry guarantees an answer |
| 2026-11-21 | Per-question ledger with hard asserts | The 15-call and 12,000-token limits are checked in code for every question |
| 2026-11-21 | Toolkits built in parallel by subagents from one brief (`dev/BRIEF.md`) | 30 families; each subagent read its family's guides, wrote the toolkit, tests and an expected-answer checklist |
| 2026-11-21 | All execution moved to the molab notebook | The user asked that nothing run on their Mac. Code reaches the notebook through the private repo's `wip-marimo` branch with a read-only deploy key; data through a private `marimo-data` branch, checked against the original SHA-256 |
| 2026-11-21 | Submission file capped at 250,000 bytes | Community reports of scoring failures near 256 KiB |
| 2026-11-21 | Several answer candidates, chosen by code | Sampling 3 extra answers and keeping the one whose figures are all found in the inputs, with no unwarranted refusal, fixed most fact contradictions without a second model |
| 2026-11-21 | Two files per round: full and safe | The 256 KiB limit is unconfirmed and failed scoring is free, so the full-evidence file is tried first |
| 2026-11-21 | Round 2: toolkits compose the final answer (`R.answer()`); the model answers only questions without a composed answer | The first leaderboard score (0.7156) was far below what retrieval supported: the expected figures were nearly always in the retrieval, and the 2B model dropped or garbled them. A composed answer copies the computed facts verbatim, in the shape the question asks |
| 2026-11-22 | New deploy keys after each sandbox recycle | molab recycled the sandbox twice; only small files survive, so SSH keys, venvs, data and the model are rebuilt from the notebook's setup cells |
| 2026-11-23 | The writer cites every evidence line the toolkit registered, untruncated, with the original filename in the locator | The number-overlap pick (built for model answers under the 250 KB cap) dropped 462 of 1,876 registered lines in 317 answers, mostly the guide and dictionary lines behind a verdict, and cut 297 claims at 70 characters. Evidence is 20% of each correct element |

## Measurements

| Date | Run | What | Result |
| --- | --- | --- | --- |
| 2026-11-21 | tests | 163 toolkit and agent tests in the notebook | 162 passed, 1 failed (tombstone key colour OCR) |
| 2026-11-21 | retrieval | 600 Test and 9 Train questions | 600 routed to family toolkits, 0 to the generic fallback; 10 ifc_esplanaad errors fixed (openpyxl read-only mode), then 0 errors |
| 2026-11-21 | run1 | thinking mode, greedy, calc + answer | unusable: every call hit its token cap; greedy thinking loops and never writes the answer line |
| 2026-11-21 | run2 | no thinking, first prompt | proxy 0.455; 0 empty answers; the model contradicted facts ("cannot be answered") on 5 of 9 Train questions |
| 2026-11-21 | run3 | prompt: copy facts, never contradict, yes/no only when asked, worked example | proxy 0.479 |
| 2026-11-21 | run4 | prompt: always give the figures behind a verdict | proxy 0.492 |
| 2026-11-21 | run5 | thinking for the answer call with Qwen sampling (T 0.6, top-p 0.95, top-k 20, presence 1.5) | proxy 0.059: thinking still ran to the 3,000-token cap; dropped |
| 2026-11-21 | run6 | no thinking; capped replies dropped; comparison rule | proxy 0.510; 7 of 9 Train answers correct in substance |
| 2026-11-21 | run7 | run6 + revise call that adds omitted figures | proxy 0.551, but some revisions shrank answers to a bare number |
| 2026-11-21 | run8 | run7 with an add-only guard (revision must keep every draft number and not be shorter) | proxy 0.552; at most 5 calls and 4,503 tokens per question; submission v01 |
| 2026-11-21 | run9 | run8 + 3 sampled answer candidates (T 0.7, top-p 0.9, seeds 1-3) chosen by a deterministic scorer; stray Yes/No removed on non-yes/no questions | proxy 0.631; at most 8 calls and 3,356 tokens per question; submission v02 |
| 2026-11-21 | run10 | run9 with 6 sampled candidates | proxy 0.665; at most 11 calls |
| 2026-11-21 | run11 | run9 with 8 sampled candidates | proxy 0.683; at most 13 calls and 3,863 tokens per question; submission v04 |
| 2026-11-21 | leaderboard | first public score, submission BHGoWcLE | 0.715587384 |
| 2026-11-21 | Round 2 drafts | `run_pipeline.py show` for all 27 Test families in the notebook | 592 of 600 Test questions get a toolkit-composed answer (tombstone 8 of 15, worldcover 27 of 28, every other family all); 0 retrieval failures; every family's tests pass |
| 2026-11-22 | run14 | commit 3201eeb: toolkit-composed answers for 592 Test questions; model (8 samples + revise) for the other 8 and the 9 Train questions | proxy 0.911 (run11: 0.683); weakest families tombstone 0.63, ifc_esplanaad 0.71, worldcover 0.81; at most 11 calls and 3,547 tokens per question; submission v05 |
| 2026-11-22 | leaderboard | submission wPBx3EYp, v05_full (415,536 bytes) | 0.903628472 (was 0.7156); the 415 KB file scored, so the 256 KiB limit does not apply and safe files are no longer needed |
| 2026-11-22 | tests, tasks | commit efd58de (v06 fix round) after a third sandbox recycle | 173 tests pass; 0 retrieval errors; 598 of 600 Test questions composed (run14: 592); only tombstone 117d1775 and 997501b5 go to the model |
| 2026-11-22 | run15 | efd58de, same model settings as run14 | proxy 0.912; e356b57c fixed (58.46%, was 29.78%), 4400acff, bc3e5a83 and dc0d0f68 now complete; two answers had lost content in the 9103bbc wording round (rnb_lille 8532ae9f roof caveat, uci_enb2012 a917ea1a "0 violations") |
| 2026-11-22 | run16 | run15 + both restored (patched in the notebook, not yet committed) | proxy 0.913; at most 11 calls and 3,473 tokens per question; submission v06 |

The proxy is the share of numbers in the independent expected-answer checklist that appear in the model's answer, halved when the answer refuses without cause. It is not the judge: expected answers carry extra supporting numbers, so a correct short answer can score low. It is only used to compare runs.

## Submissions

| File | Run | Bytes | Evidence lines | SHA-256 (first 16) | Zindi score |
| --- | --- | --- | --- | --- | --- |
| `4.submissions/submission_20261121_v01.md` | run8 | 249,995 | 631 (1.05 per answer) | 2d1384be00635662 | not yet submitted |
| `4.submissions/submission_20261121_v02_full.md` | run9 | 387,745 | 1,627 (2.71 per answer) | | not yet submitted; try first, it is over the community-reported 256 KiB limit |
| `4.submissions/submission_20261121_v02_safe.md` | run9 | 249,957 | 600 (1.00 per answer) | | not yet submitted; fallback if the full file fails to score |

| `4.submissions/submission_20261121_v03_full.md` | run10 | 398,398 | 1,645 (2.74 per answer) | 92ace4aac80ca057 | not yet submitted |
| `4.submissions/submission_20261121_v03_safe.md` | run10 | 250,000 | 600; 52 answers lost their last sentence | 4ca47d4915c42c6f | not yet submitted |
| `4.submissions/submission_20261121_v04_full.md` | run11 | 400,215 | 1,652 (2.75 per answer) | | best so far; try first |
| `4.submissions/submission_20261121_v04_safe.md` | run11 | 249,955 | 600; 57 answers lost their last sentence | | fallback |
| `4.submissions/submission_20261122_v05_full.md` | run14 | 415,536 | 1,419 (2.37 per answer) | 37997fa5e615dfb6 | 0.903628472 (wPBx3EYp) |
| `4.submissions/submission_20261122_v05_safe.md` | run14 | 249,956 | 602; 238 answers lost their last sentence | d55facd174c45fda | not needed: the full file scored |
| `4.submissions/submission_20261122_v06_full.md` | run16 | 415,332 | 1,414 (2.36 per answer) | 69be5c4b0c8ce88e | not yet submitted; upload next |
| `4.submissions/submission_20261123_v07_full.md` | run16 answers, full evidence | 514,562 | 1,875 (3.12 per answer) | | not yet submitted; upload instead of v06 (same answers, complete evidence) |
| `4.submissions/submission_20261209_v08_full.md` | molab 2026-12-09, commit 6b41d49 (audited toolkits on top of the 0.9329 teammate run) | 562,297 | 2,023 (3.37 per answer) | c8f6d32e35fc6f7a | 0.922083333 (down 0.0108 from 0.9329) |
| `4.submissions/submission_20261210_v09_full.md` | v08 with 17 answers restored to the 0.9329 text (code: commit after 93b718c) | 562,048 | 2,023 | e7e3e5eceeecbf77 | not yet submitted |
| `4.submissions/submission_20261212_v10_full.md` | molab 2026-12-11, `dev/v10/all_in_one_v10.py` (commit c34c71f): teammate's 0.9435 notebook with our family fixes merged in | 593,572 | 2,022 | 8791ea8721d5a0ea | 0.931730324 (Q3NpXtPs; down 0.0118 from 0.9435) |
| `4.submissions/submission_20261212_v11_full.md` | molab 2026-12-12, `dev/v11/all_in_one_v11.py` (commit 03329ca): teammate's 0.9435 notebook with only our tombstone files | 569,791 | 1,938 | 408dd25195e5e7b1 | not yet submitted |

v10 notes (2026-12-12): all 600 answer texts are byte-identical to v09; 365 of 600 evidence blocks differ, from the teammate's evidence writer, which adds claims that spell out the answer's figures. So v10 is v09's answers with the 0.9435 evidence. The molab sandbox was reclaimed after the run, which lost the run log, but `/marimo/outputs` survived.

v10 result (2026-12-12): 0.9317. The 0.9435 file is the 0.9329 answers plus the same evidence writer, so the only difference between v10 and 0.9435 is the answer text: the 33 additive fixes that v08 introduced and v09 kept cost about 0.012. Combined with v08 (0.9221), every scored change to answer text since 0.9329 has lowered the public score; only evidence changes have raised it. Next base: the teammate's 0.9435 answers, with answer edits only where a reference element is provably missing. Team submissions read 2026-12-12: Sg4wSVkw Keystats 0.943139467 (~7 hours earlier), 14 scored of 22. Leaderboard: rank 28; first 0.98496, tenth 0.95936.

v08 notes (2026-12-09): 25 families audited by Sonnet subagents (`dev/audit/*.findings.md`); against the 0.9329 tasks file it changes 50 answers and 187 evidence blocks, loses no drafts and has 0 retrieval errors; 191 tests pass. Every one of the 600 questions is now answered by a family toolkit, so the Qwen3.5-2B stage made 0 calls (the 0.9329 run used it for 2 tombstone questions, now composed: 117d1775 tentative storey read, 997501b5 same block bounded by Allen, Tough-nut, Fourth and Fifth). Known gaps: 997501b5 block number (4 by eye) is not read at run time; tombstone 0f22c57c, c1c9e15a and 96b19d08 stay hedged.

Team submissions on Zindi (read 2026-12-10, 12 of 22 used): z5kVYx7G Keystats 0.943521412 (teammate "All in one" notebook: the 0.9329 toolkits plus a new evidence writer in run_pipeline.py with up to 8 bullets per answer whose claims spell out the answer's figures, plus an hsy_energy Espoo parsing fix); FnrpBbqR v08 0.922083333; XbLaXeRE 0.932864583. Leaderboard: rank 24 of 429; first 0.98496, tenth 0.95936. The +0.0107 from evidence-writer changes alone shows evidence support (20% of each element, times correctness) is the biggest lever we have measured.

v08 post-mortem (2026-12-10): v08 scored 0.9221, 0.0108 below 0.9329. Because scores average per case and then per domain, one public-subset question flipping can move the total by about 0.01. Comparing v08 with the 0.9329 file against `1.docs/expected/`: 9 audit edits deleted reference elements (238b8e38 "roughly 86 names", 4e8a831e the June daily ranges, c63a9596 "52.85% round decades", ef3377fa "about 61.8% compliant", 7fe12ae7 the stored growth fractions, d649ff0a the unrounded 11191.38... example, 8d950ba0 ftUS-first order, 81ab7dfe the "No" opening, 045f80fd the Analysis.md semantic-label clause), plus 8 neutral rewordings (2e6b0310, e9cec25c, da7eabdb, and the five records_greenery "updated in June 2025" add-ons). v09 restores all 17 in code and keeps the 33 additive fixes and all v08 evidence, so v09 minus 0.9329 isolates the additive fixes plus evidence changes. Rule learned: an audit may add content but must never delete a figure, range or verdict that an earlier scored answer gave.

Failed scoring attempts do not count against the submission limits (staff, discussion 36200), so the full file can be tried first at no cost.

v11 notes (2026-12-12): the teammate's 0.9435 notebook with only our five tombstone files swapped in (better map-cell reader). Against the 0.9329 drafts exactly 4 answers differ: bc3e5a83 adds Pioneer Livery's sheet and 6ccf53c8 adds the cross streets, both asked for and missing before; 117d1775 and 997501b5 are now composed answers instead of Qwen text (that Qwen text was never kept, so it cannot be compared). The run took 13 minutes on molab (27 model calls; every Test answer from a toolkit). Tesseract 5.5.2 on a Mac reads two tombstone labels differently from molab, so tombstone answers must be checked on molab.
