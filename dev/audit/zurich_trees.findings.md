# zurich_trees audit findings

| ID | Verdict | Confidence now | Notes / change |
| --- | --- | --- | --- |
| 05ac854c | OK | 85% | Totals, difference, No verdict (inventory is the older derived file) all present. |
| 4aae90b2 | OK | 88% | Scope grounded in metadata sentences. |
| 5a7896d5 | EVIDENCE | 85% | Answer fine; swissTLM3D Datenstand 2021 had no evidence line. Added quote_meta in h_dates. |
| e6b7d302 | OK | 88% | Register first, reasons and counts present. |
| 3347be93 | RISK | 75% | Counts 10,234 / 6,321 not independently recomputable (NEEDS RUN); extra 2,779 claim is data-derived, left. |
| 35914c48 | OK | 88% | objectid 1 values, baumnummer as key. |
| 4561842e | OK | 90% | |
| 842e0d30 | OK | 85% | 70,908 needs run to confirm (checks line). |
| 69b883f7 | OK | 85% | WD-13735, ring self-intersection, do not drop. |
| a2173b58 | OK | 90% | |
| ae2a9995 | OK | 92% | 139.83174094 - 41.64196197 = 98.18978, rounds to 98.19. |
| e6e3b713 | OK | 85% | |
| af51e25c | OK | 90% | |
| e55bfe8f | OK | 88% | |
| eaa5b884 | WORDING | 78% | Added explicit 0.10 m next to 10 cm; the measured 0.10-0.14 m range is kept (risk it reads as a contradiction). |
| f317182a | WORDING | 90% | Fixed "a 8 m" to "an 8 m". |
| 19c14448 | OK | 90% | |
| 1d1103b2 | OK | 90% | 12 records; margin to boundary large (70.99 vs 117.77). |
| 538aff5b | OK | 92% | 4 of 12 = 33.33%. |
| dab8e25e | OK | 92% | |
| 10441392 | OK | 88% | |
| b3951964 | OK | 90% | |
| c63a9596 | RISK | 80% after fix | Removed speculative "52.85% are round decades, so many approximate" claim; now states years since planting (2026 minus pflanzjahr) for the 2,032 known years and 13 stay null. |
| e92d0290 | OK | 92% | |
| 0296d851 | OK | 88% | |
| 5fe569fc | OK | 88% | |
| be0c72a6 | OK | 90% | |
| fed2222d | OK | 88% | |
| 0b24a2ac | OK | 90% | |
| 52e3a554 | OK | 90% | |
| 6a3f0926 | OK | 88% | |
| d2df0ea3 | OK | 92% | |

## Open questions
1. 3347be93 / 842e0d30: key-set counts (70,908 / 10,234 / 6,321) unverified by me. Settled by: checks.py "CHECK keys" and "CHECK dup" lines.
2. eaa5b884: whether the reference expects only 0.10 m. Settled by: judgement; no run helps.

## Changes made
1. `_zurich_trees_attr.py`, `h_cohort`: age answer drops the round-decade claim, adds years since planting wording. Affects c63a9596 only.
2. `_zurich_trees_attr.py`, `h_crown_diam`: "an 8 m" article. Affects f317182a.
3. `_zurich_trees_attr.py`, `h_dates`: adds swissTLM3D Datenstand quote and evidence. Affects 5a7896d5 (and its facts only for other h_dates routes).
4. `_zurich_trees_geo.py`, `h_position`: adds "(0.10 m)". Affects eaa5b884.

## Needs a run
- `python dev/audit/zurich_trees.checks.py`: confirms key counts, crown validity and areas, Irchel counts, quartier and null counts. Existing tests in test_zurich_trees.py should be rerun (no test asserts the removed decade text, not verified).
