# Competition facts

Everything here was read on the Zindi pages on 21 November 2026 while signed in, unless a line says otherwise. Official facts, staff rulings and community reports are kept apart. If this file disagrees with a later organiser post, the organiser post wins: update this file.

## Key dates and limits

| Item | Value | Source |
| --- | --- | --- |
| Opens | 5 November 2026 | Info page |
| Closes | 13 December 2026 | Info page |
| Leaderboard reveal | 14 December 2026 | Info page |
| Submissions | 1 per day, 22 in total | Info page says 20; staff added 2 for everyone on 9 November (discussion 35954); our Submissions page shows 0 / 22 |
| Selected for final scoring | 2 submissions, the better full-Test score counts | Info page |
| Team size | at least 2 and at most 4 people | Info page |
| Participants | 677 joined, 164 active | Info page |
| Reward | no cash for this step; 5,000 Zindi points; top 100 go to panel evaluation | Info page |

Failed scoring attempts do not count against the limits (staff, discussion 36200, 18 November).

## Model and compute rules

1. One generative model of at most 3 billion parameters. Staff accept the "3B class", up to about 3.1B or 3.2B total parameters. Total parameters count, not active or effective ones. Quantisation does not change the count (discussion 35849, 10 November).
2. At most 15 model calls and 12,000 generated tokens per question, with thinking, retries and self-checks included.
3. If the declared model is used in preprocessing, each question that uses that output is charged the full call and its tokens. A shared call used by five questions counts once for each. Keep a log of which calls each question uses (discussion 35998, 13 November).
4. Non-generative OCR, parsing, indexing, embeddings, reranking, spatial analysis and calculation are outside the budget. Decoder-based embedding or reranking models are allowed when they only output vectors or scores.
5. Open-source packages only. No AutoML. No paid services or card-gated trials. No custom packages in the submitted notebook.
6. System packages are allowed at review setup through `apt-get`, for example `tesseract-ocr` and `poppler-utils`. Document versions and commands (discussion 35911, 10 November).

## Test-data rules

1. Test questions, Test sources, their public copies, derivatives and answers generated from them must never be used for training, fine-tuning, distillation, self-training, pseudo-labelling or any learned adaptation.
2. Allowed at test time: OCR, parsing, indexing, retrieval, spatial analysis, calculation, and answer generation within the model limits.
3. Only supplied data and datasets listed in `AllowedDatasets.csv` may be used. Others need organiser approval; proposals were due 30 November 2026.

## Staff rulings that shape the solution

These come from Zindi staff member daniil_zindi in the challenge discussions.

1. **Source-family tools are allowed.** "You may inspect Test sources and questions to build reusable readers, calculators, retrieval tools and prompts. Your pipeline must derive answers from the sources. Hard-coded answers, Test ID lookups and training or model adaptation on Test material are prohibited." (discussion 35998, 13 November)
2. **Guide files may always be read**, even when a question's `Source_IDs` does not list them. `Source_IDs` points to the main sources (discussion 36088, 17 November).
3. **Evidence format.** One bullet per source location: `SOURCE_ID | locator | supported claim`. Plain-language locators are fine if they identify the source and a verifiable location such as a page, sheet and cell range, or record ID. One or more sources may be cited (discussions 35849 and 36020).
4. **Negative answers.** Cite the location that shows what is missing or out of scope, for example the note that defines a table's scope (discussion 35998).
5. **Prebuilt artifacts** (OCR output, parsed files, chunks, indexes) may be shipped if the scripts that regenerate them are included and no extra generative model was involved. Test-derived artifacts are for inference only (discussion 35849).
6. **Submission file.** One UTF-8 `.md` file following `SampleSubmission.md`, every Test ID exactly once, each with a `### Evidence` block. Non-ASCII characters are fine (discussion 35998).

## Code review

1. The provisional top 100 must send code within 48 hours of the request. Zindi may also ask at any time during the challenge, with 24 hours to respond.
2. Organisers rerun all 600 answers in an isolated Ubuntu 24.04 LTS container on one RTX 4090 with 24 GB, with a time limit based on the generated-token budget. Internet is available only for package installation during setup, so every other file must be local. A template repository with the expected entry point will be provided.
3. They check for hard-coded answers, Train and Test separation, source eligibility and the call and token limits.
4. They may run fresh cases, which "may use different records or datasets". Lower accuracy on fresh cases alone does not disqualify; failing to run does.
5. The solution must be released under a permissive licence such as Apache 2.0 or MIT.

## Community reports, not official

1. Keep the submission file under 256 KiB. One participant reported this as the fix for scoring failures (discussion 35946, 9 November). Staff said they were checking the platform limit and have not confirmed a number. Files of 249,995 bytes have scored. We cap our file at 250,000 bytes.
2. Between 17 and 18 November every new file failed to score for many teams. Staff reported the scorer fixed on 18 November.

## Things the team must sort out outside the code

1. **A second team member is required.** Teams must have at least two people. The account currently has no team.
2. **The narrative proposal** goes to the IEEE funding portal separately. This repository only covers the technical assessment.
3. Each team may apply for one city use case.
