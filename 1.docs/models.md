# Models, approaches and results

This page tracks every model and approach the team has tried, what each submission scored on Zindi, and what we learnt. Add a row when you submit, and add your approach if your submission is not described yet.

Last updated 8 December 2026. The full decision log and run measurements for Eugene's pipeline are in `1.docs/winning-strategy.md` and `1.docs/solution.md`. The pipeline code is in `5.scripts`, the raw run logs are in `4.submissions/runs` and the expected answer checklists are in `1.docs/expected`.

## Reproducing the best score

v07 (0.919) is rebuilt byte for byte from the committed run 16 log. This was checked on 8 December 2026 and the SHA-256 of both files is `652fc3eb4226d8d3…`.

```bash
MQA_DATA_DIR=2.data python3 5.scripts/run_pipeline.py submit --tasks 4.submissions/runs/tasks_test.jsonl --results 4.submissions/runs/run16.jsonl --out v07_rebuilt.md --max-bytes 2000000
```

```bash
cmp v07_rebuilt.md 4.submissions/submission_20261123_v07_full.md
```

Rerunning the whole pipeline from the sources (retrieval, then the model stage on the molab GPU) is described in `1.docs/operations/marimo-gpu-workflow.md` and the README's "Running it" section.

## The rules that shape every model choice

- One generative model with no more than 3 billion parameters. Quantisation does not lower the count.
- No more than 15 model calls and 12,000 generated tokens per question, thinking and retries included.
- OCR, parsing, retrieval, spatial analysis and calculations are allowed when no second generative model is involved.
- Test material is inference only. Nothing may be trained or tuned on it.

## Models

| Model | Parameters | Licence | Used for | Where it runs |
| --- | --- | --- | --- | --- |
| `Qwen/Qwen3.5-2B` at revision `15852e8c16360a2fea060d615a32b45270f8a8fc` | 2,274,069,824 | Apache 2.0 | The only generative model in every submission from Eugene's pipeline | molab GPU notebook with vLLM 0.34.0, bf16, seed 0 |
| `mlx-community/Qwen3.5-2B-4bit` | Same model, 4 bit | Apache 2.0 | Prompt and toolkit work on a Mac only. Its output does not match the bf16 run, so never submit from it | Apple silicon with `mlx-lm` |
| Keystats submissions | Not recorded yet | | Please fill in | |
| Darth_Glennium submissions | Not recorded yet | | Please fill in | |

How to get the weights and the secrets you need is in `3.models/README.md`.

## Approaches

### Round 1. The model writes every answer

Deterministic toolkits, one per source family (30 in all), read the native files and compute facts, caveats and evidence locators. Qwen3.5-2B then reads those facts and writes a short answer with evidence tags. Runs 1 to 11 tuned this loop.

- Prompts tell the model to copy the facts, never contradict them, and always give the figures behind a yes or no.
- An optional calc call lets the model write a small program for formulas defined in the question, run in a sandbox.
- A revise call may add figures the draft left out but may not remove any.
- Several sampled answers are scored by code and the best one kept. The scorer rewards figures found in the inputs and penalises invented figures and refusals without cause.

### Round 2. The toolkits write the answer and the model is the fallback

The first leaderboard score showed that the 2B model was dropping or garbling figures the toolkits had already computed correctly. From run 14 on, each toolkit composes the final answer itself from its computed facts (`R.answer()`), so numbers reach the submission exactly as computed. The model only answers questions no toolkit recognises. That was 8 of 600 Test questions in run 14 and 2 of 600 in run 16.

Round 2 also changed the submission writer so it cites every evidence line a toolkit registered, with the original filename in the locator, instead of a short pick of lines.

## Submission results

All ten team submissions on Zindi as of 8 December 2026. Dates come from the Zindi submissions page. Higher is better and first place stood near 0.97 on 21 November.

| Zindi ID | Date | Submitter | Public score | File | Approach |
| --- | --- | --- | --- | --- | --- |
| RsTX7aFM | 23 Nov 2026 | eugenius | **0.91921875** | `4.submissions/submission_20261123_v07_full.md` | Round 2, run 16 answers with complete evidence (1,875 evidence lines) |
| wPBx3EYp | 22 Nov 2026 | eugenius | 0.903628472 | `4.submissions/submission_20261122_v05_full.md` | Round 2, run 14, toolkit answers for 592 of 600 questions |
| 2ngyExhz | 6 Dec 2026 | Keystats | 0.890908564 | Not in the repo yet | Please fill in |
| BHGoWcLE | 21 Nov 2026 | eugenius | 0.715587384 | `4.submissions/submission_20261121_v01.md` | Round 1, run 8, the model writes every answer with an add only revise call |
| z65AoB7d | 12 Nov 2026 | Keystats | 0.230923032 | Not in the repo yet | Please fill in ("first try") |
| BpwKLoh2 | 18 Nov 2026 | Keystats | 0.210372299 | Not in the repo yet | Please fill in |
| LPiEDJu2 | 4 Dec 2026 | Keystats | 0.162442129 | Not in the repo yet | Please fill in |
| AwNuxQrL | 10 Nov 2026 | Darth_Glennium | 0.108794367 | Not in the repo yet | Please fill in |
| KLdu69cx | 9 Nov 2026 | Darth_Glennium | 0 | Not in the repo yet | Please fill in |
| c1HnzCGP | 18 Nov 2026 | Keystats | Scoring error on Zindi | Not in the repo yet | Please fill in ("baseline") |

Zindi showed that no final selection had been saved. If nobody picks, Zindi uses the best public scores. The team should agree on the two picks before the competition closes on 13 December 2026.

### Offline runs behind Eugene's submissions

The proxy is the share of numbers from an independent expected answer checklist that appear in our answer, halved for a refusal without cause. It only compares runs with each other and is not the judge's score.

| Run | Change | Proxy | Became |
| --- | --- | --- | --- |
| run1 | Thinking mode, greedy | Unusable, every call hit its token cap | |
| run2 | No thinking, first prompt | 0.455 | |
| run4 | Prompt asks for the figures behind every verdict | 0.492 | |
| run5 | Thinking with Qwen's sampling settings | 0.059 | Dropped |
| run6 | No thinking, capped replies dropped | 0.510 | |
| run8 | Add only revise call | 0.552 | v01, scored 0.7156 |
| run9 | 3 sampled candidates picked by code | 0.631 | v02, not submitted |
| run11 | 8 sampled candidates | 0.683 | v04, not submitted |
| run14 | Toolkits compose the answer | 0.911 | v05, scored 0.9036 |
| run16 | Tombstone OCR and wording fixes | 0.913 | v06 and v07, v07 scored 0.9192 |

The other files in `4.submissions` (v02, v03, v04, v06 and the `_safe` variants) were never uploaded.

## Lessons learnt

1. **Let code do the facts and keep the model away from numbers.** The jump from 0.716 to 0.904 came from letting the toolkits write the answer, not from a better prompt. A 2B model paraphrases well but drops and garbles figures it was handed.
2. **Thinking mode hurts at this size.** With greedy decoding it loops until the token cap and never writes the answer. Turning it off was worth more than any prompt change.
3. **Sampling and a code scorer help a weak writer.** Picking the best of 3 to 8 sampled answers raised the proxy from 0.55 to 0.68 without a second model. It stopped mattering once the toolkits wrote the answers.
4. **Evidence is a fifth of every correct element, so cite everything.** v07 has the same answers as v06 and only adds the evidence lines the writer had been dropping. That added about 0.016 over v05.
5. **The file size limit people reported was wrong.** Community posts warned of failures near 256 KiB. Our 415 KB and 515 KB files scored fine. Failed scoring does not use up a submission, so try the full file first.
6. **The leaderboard is not a test loop.** With one submission a day, judge changes offline with unit tests on the real files, Train answers and the expected answer checklist, and submit only clear improvements.
7. **Wording rounds can lose content.** One clean up round silently dropped a roof caveat and a "0 violations" finding. Diff the answers between runs before submitting.
8. **molab sandboxes get recycled.** Only small files survive, so keys, environments, data and the model are rebuilt from the notebook's setup cells each time.
9. **Every case counts equally.** One question cases such as the rail station ones weigh as much as large families, so no family should fall back to the generic reader.

## Where the remaining points are

The weakest families in run 14 were tombstone (OCR of hand lettered fire insurance maps, proxy 0.63), ifc_esplanaad (0.71) and worldcover (0.81). Those are the best targets for the last days.
