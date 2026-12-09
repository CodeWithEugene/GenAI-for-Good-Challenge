# helsinki_graph audit findings

No question could be independently recomputed (the 163 MB SQLite cannot be read with the allowed tools); verdicts rest on the guides, the code logic and arithmetic re-done by hand from the packet's retrieval text (e.g. 2476/2980 = 83.09%, 821.80 x 519.53 m = 42.70 ha, 539.31 m distance, 34.7/148.7 = 23.3%).

| ID | Verdict | Confidence now | Notes / change |
| --- | --- | --- | --- |
| 2a8b8787 | OK | 90% | Elevation vs height, 24.13 m = 27.52 - 3.39. Guide-note claim no longer cut mid-word. |
| 500b8f3b | OK | 92% | lon/lat 6 dp, SRID 7203 explained. |
| bf4885d2 | OK | 88% | Shared, 3 records. Could also name the other two buildings (not asked). |
| d04f0ac0 | OK | 93% | 2002-05-23 vs 2016 processing dates. |
| ded0a7ba | OK | 80% | Six-storey from Kerroksia; reference might report both values neutrally. |
| 3fb0bfdb | OK | 90% | 2,980 and 2,919. |
| 48fc0042 | OK | 93% | 2,476 of 2,980 = 83.09%. |
| 509b3d77 | OK | 93% | 3,011 / 2,476 / 2,484. |
| 6a453029 | OK | 90% | 13.59 m, 2,972 values, 8 missing. |
| eb209d73 | OK | 85% | Containment tested on x/y only; see checks (xy vs xy+z). |
| 714cbc1b | OK | 92% | access=yes, no legal protection. |
| d786546b | OK | 90% | 1,264 records; the 5,161 trees sentence is extra but computed. |
| eedab589 | WORDING | 92% | "no access, fee and opening_hours tag" now "no access, fee or opening_hours tag". |
| efd50e33 | OK | 92% | 42.70 ha and 7.29 ha from raw bbox. |
| 76114296 | OK | 93% | 539.3 m, not a walking distance. |
| 932968c4 | WORDING | 90% | Two caveats were fused by "and" into one ambiguous clause; now two sentences. |
| c86fc038 | OK | 92% | |
| 6644b254 | EVIDENCE | 88% | 17.85 kWp from unrounded 148.7158 m2 (rounding only at end); evidence claim now also states plan area and tilt. |
| 84a433c1 | EVIDENCE | 90% | Evidence claim did not state the tilt; now does. |
| 9a369e5e | OK | 92% | 148.7 m2 (148.8 from rounded fields). |
| a106b266 | EVIDENCE | 85% | Plan area 114.0 m2 was not in any evidence claim; now stated. 23.3% is relative to sloping area (30.5% relative to plan area would be the other reading). |
| 19aaa756 | OK | 85% | Hameentie 159 way records; node and relation counts. |
| 459ba5de | OK | 95% | 5,277 / 15,298 / 91. |
| b7a8ef8c | OK | 92% | 2,231. |

## Open questions
1. eb209d73: containment may be judged in 3D by the reference. Settled by: checks.py line `CHECK eb20` (xy vs xy+z counts; both expected 1).
2. 6644b254 / 84a433c1 / a106b266: confirm 3D areas, plan areas and tilts and that LoD filter gives exactly 2 roof surfaces. Settled by: `CHECK fa50` lines.
3. 3fb0bfdb: confirm 2,919 and that normalising by source_gml_id equals stripping the `__...` suffix. Settled by: `CHECK 3fb0` lines.
4. 19aaa756: top repeated name is a genuine single street. Settled by: `CHECK 19aa`.

## Changes made
1. `5.scripts/mqa/families/helsinki_graph.py`, new `_clip` used in `Ctx._doc_note` and `Ctx.pnote`: guide-sentence evidence claims are cut at a word boundary (plus " ...") instead of mid-word. Affects the evidence text of every question using guide notes; answers unchanged.
2. `5.scripts/mqa/families/_helsinki_graph_bldg.py`, `roof`: the evidence claim per roof surface now states 3D area, plan area and tilt (so plan area 114.0 and tilt 39.95 are evidenced). Affects the four roof questions.
3. `5.scripts/mqa/families/_helsinki_graph_inv.py`, `_access_answer`: "no access, fee or opening_hours tag" (was "and"). Affects the park/public-access question.
4. `5.scripts/mqa/families/_helsinki_graph_inv.py`, `brief`: caveats are emitted as separate sentences instead of one "A and B" clause. Affects the bicycle brief question.

## Needs a run
- `python dev/audit/helsinki_graph.checks.py` (all CHECK lines above), then the existing `5.scripts/tests/test_helsinki_graph.py` to confirm the edits did not break anything. No new calculator was added, so no new test.
