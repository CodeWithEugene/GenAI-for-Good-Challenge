# rnb_lille audit findings

Method: read packet, BRIEF, SourceGuide, Collection.json, all three code modules, expected notes. Counts re-checked by Grep (19 empty addresses lists, 100 rnb_id, 2 Point geometries). Areas, distances and projected values could not be recomputed without running code; they were checked for logic and consistency (the sums and products in the answers are arithmetically consistent, e.g. ratios sum 0.998268, x 4002.485 = 6.93).

| ID | Verdict | Confidence now | Notes / change |
| --- | --- | --- | --- |
| 0bdc7a8d | OK | 93% | 5 BAN, 3 bdnb, 3 no ban_id listed. Evidence claim reworded (was a Python dict repr). |
| 108e75f2 | OK | 93% | Yes + both address IDs + building. |
| 8037ac50 | OK | 92% | 19 / 17 (19 confirmed by Grep). |
| bfdf71bf | RISK | 80% | Correct IDs and No-merge verdict; extra marker/gap sentence is true but not asked. Left as is (also needed by cefa5fad). |
| 1c7bc3e3 | OK | 88% | Value sits on a half-cent boundary; 3-decimal value added as hedge. |
| 47cc824c | OK | 90% | Denominator 98 stated. |
| 6590af32 | OK | 86% | 37.49 (37.485 unrounded). |
| e3e2463b | OK | 90% | 17,085.10 m² = 1.70851 ha. |
| 12899bc7 | WORDING | 85% | Correct pair/total; nested parentheses "(4,002.49 m² (4,002.485 m² at three decimals))". Not changed (shared m2 helper). |
| 770b31bf | OK | 92% | 17 visits, 41 links, EUR 3,680.00. |
| 8532ae9f | OK | 82% | Chain is unrounded until the end; a reference that rounds intermediate steps would differ by about 0.5 kWh. |
| f9e5f375 | OK | 93% | 104 distinct of 105 rows, EUR 249.60, saving EUR 2.40. |
| 30da4003 | OK | 90% | 3 markers, inclusive limit. |
| afeeafa0 | OK | 92% | |
| be1abd2b | OK | 88% | |
| cefa5fad | OK | 88% | Overlap 0.00 m2 stated with gap. |
| 033363ff | OK | 93% | 3 x 2 = 6 rows, 1 building. |
| 380d7c9a | OK | 93% | lon/lat full precision, shape field. |
| aece4244 | OK | 90% | |
| fc83f7cb | OK | 92% | |
| 1b8082c9 | OK | 92% | Evidence claim reworded (was a Python dict repr). |
| 289b4695 | OK | 90% | 10 IDs. |
| 30262197 | OK | 92% | |
| 3e02362a | OK | 94% | |
| 05464cf6 | OK | 93% | |
| 2ce7e6d7 | OK | 94% | |
| e65bfa59 | OK | 93% | |
| f6c2f79b | OK | 88% | |
| 17ec9b34 | OK | 94% | |
| 4278567c | OK | 94% | |
| 5d428a4f | OK | 94% | |
| 76b2cf40 | OK | 88% | Selection-method quote keeps source typos ("20pages of5objects"); verbatim, left. |

## Open questions
1. 8532ae9f: whether the reference rounds intermediate values (usable area, capacity). Settled by: nothing runnable; the Context says round derived figures, ambiguous.
2. 6590af32 / 1c7bc3e3 / aece4244: areas ending in exactly .485 / .455. Settled by: `dev/audit` run of the family tests confirming the printed 3-decimal values.

## Changes made
1. `5.scripts/mqa/families/_rnb_lille_links.py`, `h_addr_building`: evidence claim now reads "8 address links: 5 from BAN, 3 from bdnb; 3 without ban_id" instead of a Python dict repr. Affects 0bdc7a8d only.
2. `5.scripts/mqa/families/rnb_lille.py`, `h_status`: evidence claim now uses `tally` ("true for all 100") instead of a dict repr. Affects 1b8082c9 only.

## Needs a run
- Existing `5.scripts/tests/test_rnb_lille.py` (if present) to confirm the two evidence-text edits still pass; no checks script needed.
