# trees_gml audit findings

Independent greps on the GML (counts, nulls, box, zero record, standortnr, 2020-2025, strname) matched the code for every question that grep can reach. Verdict "OK" below means the figures are verified or recomputed by hand and wording/evidence are sound.

| ID | Verdict | Confidence now | Notes / change |
| --- | --- | --- | --- |
| 00805c1a | EVIDENCE | 90% | Tilia 264 park + 174 street = 438 of 1233 verified by grep. Evidence claims said only "gattung counts"; now state "Tilia: 264 of 838 park records". |
| 0df244bf | EVIDENCE | 92% | Figures verified (264/838, 174/395). Evidence claims now state the counts. |
| 2e6b0310 | RISK | 80% | 94 / 36 labels need a run. "plus 1 hybrid" double-counted the Platanus x hispanica 'Tremonia' label that is also a cultivar; reworded to "1 label carries the hybrid mark". |
| 4440035f | EVIDENCE | 92% | Pooled 438/1233 and average logic correct; evidence claims now state the counts. |
| 4b3ce667 | OK | 93% | Grep: only street point 391270.01759996, 5820500.38479967 is outside; north edge, 0.38 m. |
| 92a82540 | OK | 94% | 838 park + 394 street remain, 1 removed; verified with awk on gml:pos. |
| b32503dd | OK | 88% | Coverage text rests on SourceGuide and the publisher abstract. |
| df8a0d48 | OK | 92% | 838 and 395 features in GML (numberReturned 838); GeoJSON and GPKG identity relies on code (test exists). |
| 1ae0ebbd | OK | 88% | Lens area 189.39 hand-checked to about 0.03; coordinates in GML. Both diameters 22 m need the run to be fully certain. |
| 7ebfcde9 | OK | 96% | kronedurch 7.0, pi*3.5^2 = 38.48 verified. |
| d91eaaf6 | OK | 88% | Union 570.88 = 2*380.13 - 189.39 (before rounding). |
| f27784c0 | OK | 92% | XSD and guide grounded. |
| 4e909e0b | OK | 96% | stammumfg = 100 (grep), 100/pi = 31.83 cm. |
| b087f245 | OK | 94% | Same record; 1.00 m circumference, about 0.32 m diameter. |
| d27370df | OK | 85% | Both present = 805 + 395 = 1200 verified. A crude awk pairing of pflanzjahr/standalter found 0 disagreements. |
| fe8da8d5 | OK | 93% | Grep: park 18, street 39 in 2020-2025; denominators 805 + 395. 57/1200 = 4.75%. |
| 0193ab0c | OK | 85% | Rule logic correct (inclusive 50%, n >= 10); street shares need a run. |
| 38845aa6 | OK | 93% | Licence name and URL match the SourceGuide. |
| 41f0526b | OK | 95% | Grep: Spandauer Straße = 55 of 395. Tie check is in code. |
| 90267fa9 | OK | 93% | gattung_deutsch 830 of 838 and 385 of 395 present, so 8 + 10 nulls; Prunus per code. |
| 3f951fa1 | OK | 96% | Land Berlin in 838 + 395 by grep. |
| 4283d79d | OK | 94% | 13:02:07.609+01:00 = 12:02:07.609Z; 0.046 s from the GML header and the packet. |
| d649ef35 | OK | 88% | Logic sound (fid vs gisid); GPKG not greppable, in checks script. |
| e84cd432 | OK | 95% | Grep: 9 park records with standortnr exactly 7 (the first record is "7.1", so it is correctly excluded). |
| 43f6db7e | OK | 93% | 18 German nulls (8 + 10), 0 Latin nulls by grep. |
| 585a7a0d | OK | 96% | Only record 00008100_00229f65 with kronedurch 0.0 and baumhoehe 0.0 (the other low crown is 0.38). |
| ae027518 | OK | 92% | pflanzjahr 805 of 838 present so 33 null; standalter 809 present so 29 null; 4 with year null but age 0 per code. |
| e6c6b765 | OK | 90% | 4 records, per code. |
| 2d756935 | OK | 86% | 8 within 20 m; the nearest outside point is 20.53 m, so there is no boundary ambiguity. |
| a964c39a | OK | 90% | Distance 6.7185 hand-checked; gap 1.97 m. |
| c13d0d1b | OK | 88% | 837 park (the zero-crown tree removed; the 0.38 m crown is positive) x 395 street. |
| cf900a74 | OK | 88% | CRS and 6 dp lon/lat from pyproj; hand estimate agrees (13.408, 52.521). |

## Open questions
1. 2e6b0310: 94 art_bot and 36 gattung distinct counts and the 25 / 10 / 1 breakdown cannot be checked with grep. Settled by: checks.py lines `CHECK 2e6b`.
2. 0193ab0c: the street shares (Am Zwirngraben 7/16) are not independently checked. Settled by: `CHECK 0193`.
3. d27370df: confirm 0 disagreements with the proper parser. Settled by: `CHECK d273`.
4. d649ef35 / df8a0d48: GeoPackage fid overlap and counts. Settled by: `CHECK d649`, `CHECK gpkg`.

## Changes made
1. `5.scripts/mqa/families/_trees_gml_calc.py`, `genus_stats`: evidence claims now state the focus genus's per-layer count ("Tilia: 264 of 838 park records by gattung") instead of "park-layer gattung counts". Affects 00805c1a, 0df244bf, 4440035f (evidence only; answer text unchanged).
2. `5.scripts/mqa/families/_trees_gml_calc.py`, `labels`: hybrid-mark clause reworded ("; 1 label carries the hybrid mark ' x '") so it is not read as additional to the cultivar count. Affects 2e6b0310.
3. `5.scripts/tests/test_trees_gml.py`: added `test_genus_evidence_states_the_counted_values`.

## Needs a run
- `python dev/audit/trees_gml.checks.py`: resolves the open questions above.
- `pytest 5.scripts/tests/test_trees_gml.py`: includes the new genus evidence test and the existing hybrid-mark test, which still holds with the reworded sentence ("hybrid mark" remains in the draft).
