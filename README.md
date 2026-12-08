# GenAI for Good Challenge

This repository supports the GenAI for Good Challenge, Cities Edition, Phase 1 Technical Assessment. The challenge is led by IEEE Humanitarian Technologies with UNDP and is hosted on Zindi.

The technical task is to build a reliable question answering system over mixed municipal source material. Answers must be clear, accurate, and supported by evidence that points back to original pages, cells, records, spatial features, or model elements.

This guide reflects the Zindi competition page, the Zindi data page, the official IEEE rules, the three city use case briefs, and the downloaded challenge files as reviewed on 7 November 2026.

## Challenge status

| Item | Detail |
| --- | --- |
| Opening date | 5 November 2026 |
| Closing date | 13 December 2026 |
| Official entry window | 5 November 2026 at 00.00 EST through 13 December 2026 at 23.59 EST |
| Leaderboard reveal | 14 December 2026 |
| External dataset proposal deadline | 30 November 2026 |
| Submission limit | One per day and twenty overall |
| Team size | Two to four people |
| Zindi points | 5,000 available |
| Direct cash reward for this technical assessment | None |

Before the competition closes, each team should select two submissions for final evaluation. If no selection is made, Zindi selects the two best public leaderboard submissions automatically.

## The three city use cases

### Modernizing Transit Route Reviews in Pristina

The proposed assistant combines route, traffic, planning, GPS, IoT, complaint, service request, and municipal decision data. It should answer questions in Albanian, Serbian, or English, cite its sources, and flag possible mismatches between routes and demand.

The system must not recommend or implement route changes. Municipal planners remain responsible for decisions. The initial scope excludes GIS layers, unstructured planning documents, and passenger counts unless later confirmed by the city.

References to Kosovo are understood in the context of United Nations Security Council Resolution 1244 from 1999.

### Unlocking Energy Efficiency Investments in Rivne

The proposed assistant guides residents, homeowner associations, small businesses, building managers, advisers, and city staff from a building profile to possible efficiency measures. Expected outputs include indicative costs, likely effects, simple payback estimates, financing information, and an exportable report.

The system must distinguish verified records, user supplied facts, assumptions, and calculations. It must expose dates, missing data, uncertainty, and limitations. Its results are preliminary and do not replace a professional energy audit. Industrial and production process audits are outside the optional small business track.

### Safeguarding Green Infrastructure in Skopje

The proposed assistant extracts structured facts from permits, removal approvals, landscaping plans, scans, documents, spreadsheets, photographs, and spatial records. It should compare findings with the Green Cadastre, propose georeferenced updates, and show uncertainty with source evidence.

Authorised staff must approve every official update. The system must not make autonomous permitting or enforcement decisions. CAD support requires testing before inclusion, and no public application is planned for the first version.

All three use cases may evolve during later phases as city collaboration and pilot planning progress.

## Phase 1 application

Phase 1 has two required parts.

1. A narrative proposal submitted through the IEEE funding portal.
2. The technical assessment hosted on Zindi.

A team may submit one overall application for one city use case. The Zindi top 100 forms the technical verification pool. The broader selection process may advance up to twenty semifinalists.

## Technical task

Build a generative AI question answering system that can work with reports, technical guidance, spreadsheets, asset registers, maps, spatial data, scans, plans, and related municipal records.

Questions can require direct lookup, comparison, calculations, geometry, spatial analysis, exception handling, or a finding that the available information is insufficient. Every answer must be read together with its Context field, which defines the relevant snapshot, assumptions, and calculation conventions.

## Evaluation

An LLM judge compares submissions with independently checked reference answers and source evidence. Equivalent wording is accepted.

Each required answer element receives two assessments.

- Correctness receives 1 for correct, 0.5 for partly correct, or 0 for incorrect or missing.
- Evidence support receives 1 for complete support, 0.5 for incomplete support, or 0 for missing, irrelevant, or incorrect evidence.

Evidence credit is multiplied by correctness credit. A citation cannot earn points for an incorrect conclusion.

The element formula is

`0.8 × correctness + 0.2 × correctness × evidence support`

Question scores are averaged within a case. Case scores are averaged within each domain. The final score gives equal weight to transport, buildings and energy, and urban greenery.

The public leaderboard uses a hidden subset of Test questions. After closing, organisers score the withheld questions for each team’s two selected submissions. The better full Test score determines the final ranking, subject to eligibility, reproducibility, and rule compliance. Final rankings can differ from the public leaderboard.

## Model and compute limits

- Use one generative model with no more than 3 billion parameters.
- Use no more than 15 model calls per question.
- Generate no more than 12,000 tokens per question.
- Count thinking, retries, and self checks within those limits.
- Quantisation does not reduce the parameter count for eligibility.
- Retrieval, OCR, embeddings, reranking, spatial analysis, and calculations are allowed when they do not invoke another generative model.
- Automated machine learning tools are not allowed.
- Use publicly available open source packages only.
- Do not rely on paid services or free trials that require a credit card.
- Custom packages in the submitted notebook are not accepted.

## Data rules

Test questions, Test sources, public copies, derivatives, and answers generated from them are inference only. They must not be used for training, fine tuning, distillation, self training, pseudo labelling, or another form of learned adaptation.

The following Test time processing is allowed when it does not train or adapt a model.

- OCR
- Parsing
- Indexing
- Retrieval
- Spatial analysis
- Deterministic calculations
- Answer generation within the published model limits

Only the supplied datasets and approved datasets in `AllowedDatasets.csv` may be used. A new external dataset requires organiser approval before use. Proposals were requested by 30 November 2026 with the dataset link, version, licence, and intended use.

Every source and licence used by a solution must be declared during code review.

The official rules review also states that data used for model fine tuning must be publicly available under Apache 2.0. The Zindi data register assigns permissions per dataset. Apply the stricter condition and ask the organisers when the two sources leave any ambiguity.

## Downloaded data

All seven files published on the Zindi data page go into `2.data`. Follow `2.data/README.md` to download, extract and check them.

| File | Bytes | Purpose |
| --- | --- | --- |
| `Train.csv` | 9,950 | Development questions with checked answers and evidence |
| `Test.csv` | 394,559 | Questions, contexts, and source references without answers |
| `SampleSubmission.md` | 72,013 | Required Markdown submission structure |
| `StarterNotebook.ipynb` | 43,415 | Data walkthrough, baseline, metric, and submission validation |
| `SourceManifest.csv` | 124,764 | Source paths, provenance, licences, attribution, hashes, and sizes |
| `AllowedDatasets.csv` | 32,414 | Approved datasets and permitted use |
| `SRC_535ab8cab643__3dbag_page_a.json` | 458,716,627 | Source archive published under a misleading JSON filename |

The large file is a valid ZIP archive despite its `.json` suffix. Extract it into `2.data/sources`.

Verification completed successfully.

- The manifest has 188 records.
- The extracted directory has 188 files.
- All recorded paths exist.
- All byte counts match.
- All 188 SHA256 hashes match.
- Extracted source content totals 1,203,976,964 bytes.

## Dataset profile

### Development set

`Train.csv` has nine rows and the following columns.

`ID`, `Case_ID`, `Domain`, `Question`, `Context`, `Source_IDs`, `Answer`, `Evidence`

It contains three examples for each domain.

- Three transport questions
- Three buildings and energy questions
- Three urban greenery questions

### Test set

`Test.csv` has 600 rows and the following columns.

`ID`, `Case_ID`, `Domain`, `Question`, `Context`, `Source_IDs`

Its domain distribution is

- 261 buildings and energy questions
- 191 urban greenery questions
- 148 transport questions

### Source manifest

`SourceManifest.csv` records 188 source files.

- 22 belong to the Train source set.
- 166 belong to the Test source set.
- Each record includes a source identifier, extracted path, original filename, publisher, licence, attribution, derivation, SHA256 value, byte count, and rights notes.

There is no single licence for all challenge sources. Each source keeps its own licence and attribution requirements.

### Allowed datasets

`AllowedDatasets.csv` records 34 approved dataset families.

- Three permit training and development under their stated licences.
- Thirty one are inference only.

Always use the register in the downloaded file as the current local authority and check the Zindi data page for later updates.

## Submission structure

The submission must be Markdown and include every Test ID exactly once. The supplied template has 600 answer sections.

Each section follows this pattern.

```md
## TEST_ID

Write the answer in natural English.

### Evidence
- SOURCE_ID | locator | supported claim
```

Evidence should identify the original page, cell, record, feature, geometry, or model element that supports the claim. Invalid structure is rejected. A structurally valid blank answer scores zero.

## Recommended workflow

1. Read `AllowedDatasets.csv` and `SourceManifest.csv` before using any source.
2. Keep Train and Test source families separated throughout the pipeline.
3. Build deterministic parsing, OCR, retrieval, and spatial processing where possible.
4. Keep calculations, units, assumptions, and tolerances explicit in code.
5. Use the permitted generative model only for bounded answer production.
6. Attach evidence to each answer element rather than adding generic citations.
7. Validate every Test ID and the exact Markdown structure before submission.
8. Record model version, settings, dependencies, seeds, source versions, call counts, and token counts.

## Reproducibility and code review

The provisional top 100 can be asked to provide executable code, model details, and data provenance. A code request after final evaluation has a 48 hour response window. Zindi can also request code during the competition with a 24 hour response window.

Code must run end to end and reproduce the selected submission. Organisers may run it on fresh cases under the same model and compute limits. Lower accuracy on fresh cases alone is not grounds for disqualification, but failure to run or failure to comply can be.

Set random seeds where supported. Document all model versions, settings, dependencies, datasets, and licences. The earlier submission wins a score tie.

## Advancement and funding

The technical assessment is the first step of Phase 1 and does not itself carry a cash prize.

The broader process is expected to work as follows.

1. The Zindi top 100 enters technical verification and panel review.
2. Up to twenty semifinalists advance from Phase 1.
3. Workshops in Phase 2 reduce the field to nine finalists, three per city.
4. Each finalist may receive a fixed USD 10,000 prototype grant.
5. One winner per city may receive up to USD 30,000 more for a pilot, subject to verification and a separate agreement.

The prototype grant is restricted to prototype work and may not cover every project cost. Teams are responsible for additional resources. Successful technical and narrative applications are expected to be notified before 28 February 2027. Conditional pilot activity may continue through 31 December 2027.

## Eligibility and collaboration

- Every member must be at least 18 or the local age of majority, whichever is older.
- Teams must have at least two and no more than four individuals.
- Corporate entities and organisations are not eligible as team members.
- A person may join only one team and may not operate multiple accounts.
- Only one teammate needs to submit on Zindi.
- New members cannot be added during the final five days.
- Members cannot leave after the team has made a submission.
- Private code sharing outside the team is prohibited.
- Code shared outside a team must be made available to every participant through the platform.
- Entrants must live in an eligible jurisdiction and must not be subject to applicable sanctions or restricted party lists.
- Sponsor employees, agents, affiliates, and immediate family members are excluded by the official rules.

## Licensing

Original solution code and documentation must be released under Apache License 2.0. Dependencies must use compatible permissive and non copyleft OSI approved licences.

Challenge data, source documents, pretrained weights, packages, and other third party material keep their original licences. Do not treat this repository licence as permission to relicense them.

See [LICENSE.md](LICENSE.md), [CONTRIBUTING.md](CONTRIBUTING.md), [SECURITY.md](SECURITY.md), and [CODE-OF-CONDUCT.md](CODE-OF-CONDUCT.md).

## Repository layout

```text
1.docs          Documentation (start with 1.docs/solution.md)
  info.md               competition facts, staff rulings, community reports
  problem.md            task, inputs, source families, metric, output format
  research.md           leaderboard, question analysis, model survey
  solution.md           pipeline design, model and budget, rule compliance
  winning-strategy.md   decision log, run measurements, submissions
  operations/marimo-gpu-workflow.md   how the molab notebook is driven
  models.md             models, approaches, every team submission and score, lessons learnt
  expected/             independent expected answer checklists per family, for offline scoring
2.data          download guide (README.md), Zindi files and sources are not in git
3.models        molab notebook, weights and secrets guide (weights themselves not in git)
4.submissions   generated submission files
  runs/                 run logs and tasks_test.jsonl that rebuild each submission
5.scripts       pipeline code
  mqa/core.py           data paths, Sources, Retrieval, rounding helpers
  mqa/families/         one retrieval toolkit per source family (30) plus generic.py
  mqa/agent.py          the model loop: calc, repairs, answer candidates, revise, fallback, ledger
  run_pipeline.py       tasks (retrieval), submit (writer and validator), show (inspect a family)
  run_gpu.py            model stage with vLLM
  tests/                unit tests on the real source files
```

## Running it

Everything runs in the molab GPU notebook (see `1.docs/operations/marimo-gpu-workflow.md`); nothing runs on the local machine.

```bash
python 5.scripts/run_pipeline.py tasks --split Test --out outputs/tasks_test.jsonl
MQA_REVISE=1 MQA_SAMPLES=3 python 5.scripts/run_gpu.py --tasks outputs/tasks_test.jsonl --out outputs/run.jsonl \
    --model Qwen/Qwen3.5-2B --revision 15852e8c16360a2fea060d615a32b45270f8a8fc --gpu-mem-gb 20 --no-think
python 5.scripts/run_pipeline.py submit --tasks outputs/tasks_test.jsonl --results outputs/run.jsonl --out 4.submissions/submission.md
python -m pytest 5.scripts/tests
```

Keep credentials in the local `.env` file. Never commit that file, authentication tokens, generated secrets, or private account information.

Everything in `2.data` except its README is ignored because it contains large files and source material with separate licences and redistribution conditions.

## Primary sources

- Zindi competition page at `zindi.world/competitions/GenAI-for-Good-Challenge`
- Zindi data page at `zindi.world/competitions/GenAI-for-Good-Challenge/data`
- IEEE official rules PDF published on `ieeeht.org`
- Pristina, Rivne, and Skopje use case briefs published on `ieeeht.org`
- The downloaded files in `2.data`

If a summary in this repository conflicts with the current official rules or a later organiser announcement, follow the official source and update this documentation.
