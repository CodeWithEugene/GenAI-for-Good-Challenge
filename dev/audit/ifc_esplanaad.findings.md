# ifc_esplanaad audit findings

Independently re-checked from the IFC text: 1.korrus and 2.korrus label sums (861.40 over 48 valid of 50; 840.40 over 59 valid of 60), Category counts (260/13/5/4/3), 285 spaces, 80 distinct flat labels + 40 '-', 285 heated True, 284 'Undefined' security zones, flat label '1' = 4 spaces, schema IFC2X3, units (mm, m²), site placement Z 14300, storey elevations, Phase 'Eelprojekt', header timestamp, Katus 2 IfcRoof, no NetFloorArea anywhere. Geometry values (footprints, bbox, distance) need a run.

| ID | Verdict | Confidence now | Notes / change |
| --- | --- | --- | --- |
| 94fee40c | OK | 93% | Sum 840.40 and 23-2 '18-5' verified from the IFC. |
| b9fe0353 | OK | 90% | Footprint 18.50 needs run (checks.py). |
| bfd1e592 | OK | 90% | 861.40 verified; '0.000' treated as invalid per decimal-comma rule, adds nothing. |
| 4b82882b | EVIDENCE | 88% | Evidence now lists each flat-1 space with its label and category (36.10 and 78.40 were unevidenced). |
| 85253c5b | EVIDENCE | 92% | Same per-space evidence added. |
| 01258147 | OK | 90% | 63.8409 x 12 = 766.09, margin 33.91 (unrounded, per Context). |
| 104a966e | OK | 88% | 351.78% from unrounded areas; rounded inputs would give 351.79 (Context says round at end). |
| 79c5834d | OK | 88% | Distance 0.12 needs run. |
| c6ae47a0 | OK | 92% | |
| 6e23617a | OK | 88% | Workbook cell B14 text needs run to confirm. |
| 9a2e8722 | OK | 88% | Workbook row 11 mapping needs run to confirm. |
| bd0240c9 | OK | 90% | |
| f8dc0d2c | OK | 92% | 1026 IfcElementQuantity exist but only 'Component Quantities' on building elements, none on spaces, no NetFloorArea. |
| 29bf25fc | WORDING | 88% | Quoted guide sentence began "Neither is..." with no antecedent; now the full sentence. |
| 67693a5a | EVIDENCE+WORDING | 90% | Export date had no evidence line (added header FILE_NAME locator); guide quote now full sentence. |
| fab66d3f | EVIDENCE | 90% | Evidence claim did not state the 'Undefined' value or the 284 of 285; added a 125_Turvatsoon evidence line. |
| 17c8a8c6 | OK | 93% | |
| 190c08e7 | OK | 95% | |
| ffcb628e | EVIDENCE | 93% | Evidence claim now lists the five category counts. |
| 2fba2039 | EVIDENCE | 90% | Added 1.korrus Elevation evidence line (storey list claim was vague). |
| b6131c7d | OK | 95% | |
| dbfb57b5 | OK | 90% | Z values need run. |
| e825044e | EVIDENCE | 92% | Storey evidence claim now states how many storeys have aggregated spaces. |
| ff512123 | OK | 95% | |

## Open questions
1. 104a966e / 01258147: reference may compute from rounded areas (351.79%, 766.08). Settled by: checks.py line "CHECK 119 overstate%". Context says round at the end, so kept.
2. 6e23617a / 9a2e8722 / f8dc0d2c: workbook cell contents (B14, row 11 C/D, row 12 C-F) cannot be read here. Settled by: "CHECK wb row" lines.

## Changes made
1. `_ifc_esplanaad_answers.py`, `_guide_sentence`: returns the full guide sentence ("The workbook describes ... Neither is a current operational certificate."), not the dangling "Neither ..." clause. Affects 29bf25fc, 67693a5a.
2. `ifc_esplanaad.py`, `_phase`: evidence line for the header export timestamp. Affects 67693a5a.
3. `ifc_esplanaad.py`, `_security`: evidence line stating 125_Turvatsoon value and count. Affects fab66d3f.
4. `_ifc_esplanaad_topics.py`, `storey_list`: richer storey evidence claim; per-storey Elevation evidence when one storey with spaces is named. Affects 2fba2039, e825044e, b6131c7d (claim text only).
5. `_ifc_esplanaad_topics.py`, `flat_labels`: per-space evidence (label, flat, category) for a given flat label. Affects 4b82882b, 85253c5b.
6. `_ifc_esplanaad_topics.py`, `category_counts`: evidence claim lists counts. Affects ffcb628e, and 29bf25fc/67693a5a overview fallbacks.

No answer wording or figure changed other than item 1. No calculator changed, so no new test.

## Needs a run
- `python dev/audit/ifc_esplanaad.checks.py`: geometry lines confirm 63.84/288.42/18.50/25.25/5.83/0.12 and Z 14.30-17.30; storey lines confirm 861.40 and 840.40; wb rows confirm requirement names and mapping; last lines show the new guide quote and evidence.
- `pytest 5.scripts/tests/test_ifc_esplanaad.py` after the edits.
