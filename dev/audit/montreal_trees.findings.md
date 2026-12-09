# montreal_trees audit findings

No code was run (hard rule); counts could not be independently recomputed from the large CSVs with Read alone, so figures marked "NEEDS RUN" rely on the checks script. Line counts (wc -l) match the packet row counts for all four CSVs (no multi-line cells). Wording was checked against dictionary.pdf, catalogue.json and coverage.csv, which I read in full.

| ID | Verdict | Confidence now | Notes / change |
| --- | --- | --- | --- |
| 283d15fb | OK | 93% | R/H counts match the expected notes; wc confirms 336,295 rows. |
| 73266d38 | OK | 92% | 140 blank / 383 zero kept separate. NEEDS RUN recount. |
| 74b88ae4 | OK | 93% | Yes, 336,295 distinct pairs, 0 duplicates, scoped to the snapshot. |
| d9a580f4 | OK | 88% | Lachine = ARROND 24 assumed from coverage codes; checks.py prints the ARROND/ARROND_NOM pairs. |
| 20547dbd | OK | 90% | No; outremont.csv exists (7,683 rows), catalogue resource and 2020 coverage date given. |
| 5266a198 | OK | 92% | 22 (coverage) vs 24 (PDF p.1, same as Lachine). |
| 5d9abeb5 | EVIDENCE | 85% | The "park trees not shown in some boroughs" claim had no evidence line showing it. Added one (result.notes, last sentence). |
| e85a4ad9 | OK | 92% | Zero is not defensible; Anjou count unknown. |
| 25902f49 | OK | 94% | MTM zone 8 NAD83 vs WGS 84 fields. |
| 6f153d11 | EVIDENCE | 88% | The "every R row has a street name, every H row a park name" claim had no evidence. Added one. |
| cd09af7f | OK | 93% | DHP = diameter at 1.4 m. |
| fa8d0b7d | OK | 85% | No; extra counts (83,120 same day, 229 earlier) are computed and match the older notes; NEEDS RUN recount. |
| 0a6abad0 | EVIDENCE | 87% | The 327,453-of-375,064 match count had no evidence line. Added one. |
| 7dd4a2f7 | EVIDENCE | 87% | Borough-scope claim (LaSalle, Saint-Laurent vs Lachine) had a vague evidence claim and nothing for Lachine in current.csv. Evidence claim now names the boroughs; added a current.csv ARROND_NOM line. |
| 91aa028e | OK | 92% | 811,555 rows, 375,064 pairs, not a tree count. |
| ab426c4d | OK | 92% | 876 zero, no mortality field. |
| 238b8e38 | RISK | 80% | The answer said "roughly N names" after collapsing to genus + species; N comes from a heuristic text normalisation the reference may not share. Removed the figure; placeholder labels (the key element) and the 155 label count stay. |
| 458438b2 | OK | 90% | 11,158 rows, 11,009 keys, 149 excess. |
| 4997f6a7 | RISK | 75% | 60 rows look shifted by an unquoted decimal comma; a DHP such as "0,5" parses as 0 and would inflate the zero count of 150. Settled by the checks.py shifted-rows line. Not edited. |
| 7278acdc | OK | 90% | X/Y blank, no lat/long, catalogue says positioning unavailable, no bus stops. |
| 0109ed59 | OK | 92% | 0 blank, 3 zero, so 7,680 positive. |
| 42b16149 | OK | 85% | cp1252, byte 408, 11,00 = 11.00, strings kept. The reference may say latin-1; cp1252 is a superset and exact. |
| 73c301d2 | EVIDENCE | 90% | The 1,552 "PARC" Rue values claim had no evidence line. Added one. |
| c937a180 | OK | 90% | 0 lat/long pairs, 7,679 projected pairs; reprojection advice given. |

## Open questions
1. 4997f6a7: the zero count (150) may include shifted decimal-comma rows whose true DHP is 0.x. Settled by: checks.py line "CHECK north shifted rows ..." (the second number is how many zeros are inflated). If it is not 0, decide whether the answer should say so.
2. d9a580f4 / 7dd4a2f7: the answer names ARROND 24 in current.csv as Lachine. Settled by: checks.py line "CHECK current ARROND->ARROND_NOM pairs".
3. 238b8e38: the 155 distinct label count and the three placeholder counts. Settled by: checks.py line "CHECK north distinct Essence_Latin ...".
4. All counts (DHP blank/zero, history rows, pairs, key duplicates) are from the code, not recounted by me. Settled by: the matching checks.py lines (CSV-module recount).

## Changes made
1. `_montreal_trees_keys.py`, `h_species`: removed the heuristic "(roughly N names)" from the answer sentence; affects 238b8e38 only.
2. `_montreal_trees_docs.py`, `h_scope`: added an evidence line for the catalogue note that park trees are not shown in some boroughs; affects 5d9abeb5 only.
3. `_montreal_trees_docs.py`, `h_removal`: evidence claim now names the boroughs listed for history; added a current.csv ARROND_NOM evidence line for the extra borough; affects 7dd4a2f7 only.
4. `_montreal_trees_docs.py`, `h_join`: added an evidence line for the history-to-current match count; affects 0a6abad0 only (h_join also fires only on "join" wording).
5. `_montreal_trees_records.py`, `h_inv_split`: added evidence lines for the PARC street-name count (73c301d2) and the R-street/H-park cross-check (6f153d11).
No shared regex or helper logic changed, so no other question is affected. No test added (no calculator changed, only evidence and one answer clause).

## Needs a run
- `python dev/audit/montreal_trees.checks.py`: every `CHECK` line recounts a packet figure with the csv module. Key decisions: shifted-rows line (4997f6a7), ARROND/ARROND_NOM pairs (d9a580f4, 7dd4a2f7), Essence_Latin labels (238b8e38).
- `pytest 5.scripts/tests/test_montreal_trees.py`: confirms no syntax or evidence-tag errors from the edits (the evidence tags are auto-numbered; the added `c.ev` calls need no tag).
