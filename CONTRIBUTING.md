# Contributing

Contributions should improve the accuracy, reproducibility, safety, or usability of this challenge solution while preserving every competition rule.

## Before contributing

- Read [README.md](README.md) and the current official challenge rules.
- Confirm that you are authorised to collaborate with this team.
- Do not share private team code with another competing account or team.
- Confirm that every proposed dataset appears in `2.data/AllowedDatasets.csv` or has written organiser approval.
- Understand whether each source family permits training and development or inference only use.

## Licence agreement

By contributing original code or documentation, you agree that it is provided under Apache License 2.0. You also confirm that you have the right to make the contribution.

Do not copy third party material into the project unless its licence permits the intended use and redistribution. Preserve attribution, notices, and source provenance.

## Data boundaries

Train and Test materials must remain separated.

Test questions, Test sources, public copies, derivatives, and generated answers must never enter training, fine tuning, distillation, self training, pseudo labelling, or learned adaptation.

Permitted Test time operations include OCR, parsing, indexing, retrieval, spatial analysis, deterministic calculations, and bounded answer generation. These operations must not adapt a model on Test content.

Never alter downloaded source files in place. Put derived artefacts in a clearly named generated directory and record how they were produced.

## Secrets and private information

- Keep Zindi credentials and API keys in `.env` or another ignored local secret store.
- Never commit `.env`, passwords, tokens, cookies, or authenticated download links.
- Do not place personal data in logs, notebooks, test fixtures, or submissions unless the official task explicitly requires it and the source licence permits it.
- Redact secrets from screenshots and issue reports.

## Implementation requirements

- Use one permitted generative model with no more than 3 billion parameters.
- Enforce no more than 15 model calls per question.
- Enforce no more than 12,000 generated tokens per question, including thinking, retries, and self checks.
- Do not rely on additional generative models through OCR, reranking, retrieval, or tool calls.
- Do not use automated machine learning.
- Use publicly available open source packages.
- Avoid paid services and trials that require a credit card.
- Keep rules, calculations, unit conversion, validation, and exact lookups in deterministic code.
- Record model versions, prompts, settings, seeds, dependency versions, data versions, call counts, and token counts.

## Evidence requirements

Every generated answer should be traceable to evidence.

Evidence entries should contain

- The exact `Source_ID`
- A stable locator such as a page, sheet and cell, record identifier, feature identifier, geometry, or model element
- The specific claim supported by that evidence

Generic filenames or unsupported citations are not enough. Evidence should be precise enough for an independent reviewer to reproduce the finding.

## Development workflow

1. Create a focused branch.
2. Make the smallest coherent change.
3. Add or update tests and validation checks.
4. Run the affected pipeline on development examples.
5. Confirm that no Test material entered a learned process.
6. Review generated output for units, scope, evidence, and unsupported claims.
7. Update documentation when behaviour or dependencies change.

## Pull request checklist

- The change has one clear purpose.
- The code runs from a clean environment.
- New dependencies are necessary, permissively licensed, and versioned.
- No credentials or authenticated links are included.
- Dataset provenance and permitted use are documented.
- Train and Test separation is preserved.
- Model call and token budgets are enforced.
- Random seeds are set where supported.
- Evidence locators are reproducible.
- Submission formatting still includes every Test ID exactly once.
- Relevant tests and validators pass.
- Documentation reflects the final behaviour.

## Issue reports

For ordinary bugs, include the expected behaviour, observed behaviour, reproduction steps, environment, and a minimal non sensitive example.

For security issues or accidental data exposure, follow [SECURITY.md](SECURITY.md) and do not open a public issue.

## Conduct

All contributors must follow [CODE-OF-CONDUCT.md](CODE-OF-CONDUCT.md).
