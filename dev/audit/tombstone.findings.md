# tombstone audit findings

True answers below were read by eye from the two images. Nothing was run; every code change is untested.

| ID | Verdict | Confidence now | Notes / change |
| --- | --- | --- | --- |
| 70af7ec3 | OK | 90% | Green = SPECIALS (key); no park or tree layer. |
| 91da2fe8 | OK | 80% | July 1886 correct. The copyright line itself reads 1886 by eye, so the question's 1885 is a decoy; the answer does not state the copyright year (small RISK of a missing element). |
| bc3e5a83 | MISSING | 25% -> 75% after fix | Pioneer Livery (sheet 2) was dropped: `is_street` treated it as a street because the index has a ditto line `Livery,`. Fixed with an all-words test. |
| 0f22c57c | MISSING | 35% | By eye: brown = adobe, storey 1, roof mark in the key's symbols. Answer gives only the fill and hedges storey and roof. No reliable run-time storey read for this tilted building; not changed. |
| 117d1775 | WRONG | 5% -> 55% | No composed answer (model fallback). By eye: Stage 2, Theatre 1½, so No. New `storey_answer` reads each number at run time; hedged "No" answer if the read is unclear. |
| 4f9660d7 | RISK | 65% | Five cabins (A to E), yellow = frame, 1 = one storey, X = a roof mark, not "closed": all correct. The roof type the X stands for is not named unless OCR reads it. |
| 6ccf53c8 | MISSING | 40% -> 60% after fix | Question asks position relative to Fifth and Allen; answer gave only Allen. By eye: south of Allen, east of Fifth (block 5, west of Sixth). Fixed by naming the north-south streets (see changes). |
| 42ba3d19 | OK | 90% | Streets not paved, board sidewalks. |
| 82d74f9a | OK | 80% | No; uncoloured = no building mapped; Pioneer Livery indexed to sheet 2. The reference may add block 4; not asserted. |
| 968e0e92 | OK | 85% | 80 ft = 24.384 m; printed map only. |
| 997501b5 | WRONG | 5% -> 50% | No composed answer; the model fallback said "Yes... opposite sides" and gave no block. By eye: same block 4, bounded by Allen (N), Tough-nut (S), Fourth (W), Fifth (E). Same `is_street` bug hid Pioneer Livery; vertical streets are now also named from the OCR'd "4TH/5TH" labels. |
| dc0d0f68 | OK | 85% | Asterisk = only one side of street shown; sheet 3 not supplied. |
| 96b19d08 | RISK | 45% -> 55% | Hedges "35 or 55 hydrants". By eye and per the older notes: 55. New tie-break: if the two hand-lettered digits are the same glyph (correlation >= 0.7) the twin reading 55 is chosen. |
| c1c9e15a | MISSING | 25% | By eye: H.W. Co. 6" main (north) and C.W. Co. 4" main (south); answer hedges. Run-time OCR does not read the sizes. Evidence claims "None.W.Co. ... 0 inch" were garbled; now neutral wording. |
| cd37a3a8 | OK | 90% | 2,000 ft / 4 carts = 500 ft = 152.4 m. |

## Open questions
1. 117d1775: do the layout windows (`STOREY_WINDOWS`, estimated from the displayed image) catch the "2" and the "1½"? Settled by: checks.py `CHECK 117d1775 storey read`. Expect Stage 2 and Theatre 1½. If a window is off, the code falls back to the hedged No.
2. 997501b5: is "Pioneer Livery" located by OCR in region m4 (never tested, it was skipped before), and are verticals named Fourth/Fifth/Sixth? Settled by: `CHECK 997501b5 vertical streets` and `cell of Pioneer Livery`. Expect north=Allen, south=Tough-nut, west=Fourth, east=Fifth, block "4".
3. 6ccf53c8: expect west=Fifth, east=Sixth for Arizona Brewery in `CHECK 997501b5 cell of Arizona Brewery`.
4. 96b19d08: does the digit-correlation tie-break return 55? Settled by `CHECK 96b19d08 hydrants`.
5. 0f22c57c, c1c9e15a, 4f9660d7 (roof type): small-glyph reads not solved; there is no reliable run-time derivation yet, so these are left hedged rather than faked.

## Changes made
1. `5.scripts/mqa/families/tombstone.py`, `is_street`: a name is a street only if every word matches an index street name (was: any word). Pioneer Livery was misread as a street because of the index's ditto `Livery,`. Affects bc3e5a83 (now lists Pioneer Livery), 997501b5 (now located), 82d74f9a (extra location fact only; answer unchanged).
2. `tombstone.py`, same-block branch: compares the four bounding streets (not the whole dict), and answers also when the block number is unread; names the four streets as "X Street". Affects 997501b5 only.
3. `tombstone.py`, material branch: dropped the block-number clause (an unverified OCR digit, not asked for) and added "and west of <east street> Street". Affects 6ccf53c8 (now also says east of Fifth Street when the verticals are named).
4. `tombstone.py`, stor(e)y branch: for two or more named buildings calls `storey_answer`. Affects 117d1775. Evidence claim wording for the Fremont pipe labels made neutral (c1c9e15a).
5. New `5.scripts/mqa/families/_tombstone_cells.py`: `_streets` and `cell_of` moved here (keeps tombstone.py under 500 lines); `_streets` now falls back to naming the pixel-found north-south streets from OCR'd ordinal labels when the index range does not match; `storey_read` (digit as an ink component in a layout window, digits-only OCR vote, fraction if a smaller mark follows) and `storey_answer` (composes "Stage is marked 2 ... Theatre 1½ ... No", or a hedged "No" taken from the question's "different numbers").
6. `_tombstone_text.py`, `hydrants`: twin-glyph tie-break (see 96b19d08). Affects 96b19d08 and the water facts of c1c9e15a.
7. `5.scripts/tests/test_tombstone.py`: added the `is_street` assert and a storey-words test.

## Needs a run
- `python dev/audit/tombstone.checks.py` (lines `CHECK 117d1775`, `CHECK 997501b5`, `CHECK 96b19d08`), then `pytest 5.scripts/tests/test_tombstone.py`.
- Changing nothing in `REGIONS`, so the OCR disk cache stays valid.
