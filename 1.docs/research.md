# Research notes

Dated observations that informed the design. Facts from Zindi pages were read on 21 November 2026.

## Leaderboard on 21 November 2026

Public leaderboard, scored on a hidden subset of the 600 Test questions. The benchmark scores 0.

| Rank | Team or user | Public score | Submissions |
| --- | --- | --- | --- |
| 1 | TOPS | 0.9696 | 2 |
| 2 | Egy | 0.9689 | 3 |
| 3 | Sreniart | 0.9646 | 10 |
| 4 | AdamsTra | 0.9431 | 12 |
| 5 | Molunge | 0.9367 | 6 |
| 10 | tae tak | 0.9181 | 6 |
| 20 | ahmad_rmq | 0.8372 | 5 |
| 30 | SohaibAShah | 0.6802 | 9 |
| 50 | mdhamidhosen | 0.2879 | 2 |

What this tells us:

1. First place needs about 0.97, which means nearly every answer element correct and supported. A generic retrieval-augmented pipeline with a 2B model does not reach that; scores near 0.3 at rank 45 to 50 are what that approach gives.
2. The top teams reached their scores in 2 or 3 submissions, so they validate offline against the sources, not against the leaderboard. With one submission a day we must do the same.
3. A score of 0.97 with a model of at most 3B parameters is only plausible when deterministic tools compute the facts and the model only words the answer. The staff ruling of 13 November allows exactly that (see `info.md`).

## What the questions look like

600 Test questions in 161 cases and 29 source families. Nine Train questions in three more families.

1. Almost every question is unique. Typical needs: an exact lookup, a filtered aggregate, a spatial measure in a stated CRS, a question-defined hypothetical formula (a tariff, a budget, a screening rule), a comparison between two file formats of one dataset, or a judgement on whether the sources support a claim.
2. Many questions carry a trap that the reference answer names: `[z]` is not zero, a display format hides decimals, a point record is not a building, a header date is not a flight date, an average of ratios is not a ratio of totals, a sample is not a census.
3. The Context column changes the right number: stored versus displayed values, rounding mode, CRS, period labels, which sheet. Conventions differ between cases of one family.
4. Guides named `Analysis.md`, `SourceGuide.*`, `ReadingGuide.*` and metadata files define the methods the reference answers used.

## Scoring arithmetic that shapes priorities

1. Scores average within a case, then across cases in a domain, then across the three domains equally. A one-question case weighs as much as a ten-question case. The five one-question rail-station cases together weigh more than the 36-question report family's four cases.
2. Evidence is worth 20% of an element and only when the element is correct. Correctness comes first, but with scores this high the evidence fifth decides the ranking among the top teams.
3. An unsupported or contradictory statement costs correctness. Short answers that state only what the facts support are safer than long ones.

## Model survey, 21 November 2026

The rule allows one generative model in the 3B class. Candidates checked on Hugging Face:

| Model | Total parameters | Licence | Note |
| --- | --- | --- | --- |
| Qwen/Qwen3.5-2B | 2,274,069,824 | Apache 2.0 | chosen; revision `15852e8c16360a2fea060d615a32b45270f8a8fc`; supports thinking mode; runs in vLLM and MLX |
| microsoft/Aion-1.0-Instruct-2.3B | 2,288,831,488 | MIT | released 18 November 2026, custom code, untested |
| LiquidAI/LFM3-1.7B | about 1.7B | not checked | untested |
| Qwen/Qwen3.5-4B | about 4B | Apache 2.0 | over the limit |

The parameter count for Qwen3.5-2B is the `safetensors.total` field of the Hugging Face model API and includes the vision encoder. The pipeline sends text only.

## Why the model does not write analysis code

A 2B model scores about 55 on MMLU-Pro without thinking. It paraphrases given facts well but is unreliable at multi-step data analysis, at counting, and at composing spatial operations. So the pipeline gives it finished facts, and its only code-writing job is short arithmetic for formulas that a question defines. See `solution.md`.
