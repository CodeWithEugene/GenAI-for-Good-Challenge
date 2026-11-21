# uci_enb2012: expected answers (review checklist, not read by the pipeline)

Workbook `ENB2012_data.xlsx`, sheet Φύλλο1, header row 1, data A2:J769 (768 rows). Row numbers are physical worksheet rows.

## Case uci-efficiency-glazing-contrasts

### 094b1a00-0341-464e-8bc8-0d46eca99ab5
At X1 = 0.98, X6 = 2: X7 = 0 has one row (row 2, Y1 = 15.55); X7 = 0.10 has five rows (rows 50, 98, 146, 194, 242; X8 = 1 to 5) with mean Y1 = 24.38 (24.376), a difference of 8.83 (+56.76%). It is not a matched comparison: the X7 = 0 row has glazing distribution X8 = 0, while the X7 = 0.10 rows have X8 = 1 to 5 (X8 = 0 occurs only with X7 = 0), so the contrast mixes glazing area with distribution setting.
Evidence: Φύλλο1 row 2 (A2:J2); rows 50, 98, 146, 194, 242 (columns A:J).
Confidence: high.

### 24e7193a-c829-4015-bb02-c38a492ab016
For X1 = 0.74, X6 = 2, X7 = 0.40, the smallest Y2 is 16.08 at X8 = 3 (row 650, Y1 = 13.97); no tie (others: X8 = 1 16.94, 2 16.43, 4 16.61, 5 16.69).
Evidence: Φύλλο1 rows 554, 602, 650, 698, 746.
Confidence: high.

### 4bae11fa-4bef-4534-a5a5-710394f85ef1
With X1 = 0.74, X6 = 2, X8 = 1: Y1 = 10.36 at X7 = 0.10 (row 74) and 14.52 at X7 = 0.40 (row 554), an increase of 4.16, i.e. +40.15% relative to the X7 = 0.10 value.
Evidence: Φύλλο1 row 74 and row 554, column I.
Confidence: high.

## Case uci-efficiency-source-concordance-and-provenance

### 1dcc2703-7442-4618-9ae2-35d2a178236c
All 768 feature tuples match one-to-one (no duplicates, none unmatched). One response cell differs by more than 1e-10: Y1 at worksheet row 32 (I32 = 6.366 vs CSV 6.37); no Y2 cell differs. So the CSV is not an exact replacement.
Evidence: Φύλλο1 A2:J769; data.csv all 768 records; Φύλλο1 cell I32.
Confidence: high.

### c249ed1f-b670-43f2-8f39-99509c9e9d5c
Cell I32 (Y1, row 32: X1 0.71, X2 710.5, X3 269.5, X4 220.5, X5 3.5, X6 4, X7 0, X8 0) stores 6.366; the CSV record with the same eight features (line 32) has Y1 = 6.370. They differ by 0.004 (workbook lower); the CSV value is the workbook value rounded to two decimals. Keep both rather than overwriting.
Evidence: Φύλλο1 cell I32; data.csv line 32, Y1; SourceGuide paragraph 1.
Confidence: high.

### cea935a4-3a8d-44ad-b69e-ab35ab12b091
No. Metadata.json gives units = null for every variable; Y1 is only "Heating Load" and Y2 "Cooling Load", and the SourceGuide says not to add a physical energy/area unit. "Annual kWh per square metre" is not established by the supplied catalogue.
Evidence: Metadata.json data.variables[*].units; SourceGuide paragraph 2.
Confidence: high.

## Case uci-efficiency-summaries-and-denominators

### 3f9efa94-f7dc-4535-a916-a471b9e420dd
The sum of all 768 Y1 values is 17,131.93 (an arithmetic total only), but it is not a city's annual heating consumption: the rows are Ecotect simulation alternatives of 12 building shapes (x 4 orientations x 16 glazing settings), not real addressed buildings or bills, and no unit or annual period is defined.
Evidence: Φύλλο1 I2:I769; Metadata.json additional_info.summary and variables Y1 units; SourceGuide paragraph 2.
Confidence: medium (reference may not quote the sum; the reasoning is the point).

### ab07606c-d3df-459f-923c-68d87fce8ad4
Mean Y1 = 13.34 for X5 = 3.5 (n = 384) and 31.28 for X5 = 7 (n = 384). The two height groups also contain entirely different building shapes (X1 to X4 differ), so the contrast is not height alone.
Evidence: Φύλλο1 column E/I, rows 2 to 769.
Confidence: high.

### bdc783c6-9203-4428-ba01-614ebe7c1070
Y1 > Y2 in 100 of 768 configurations = 13.02% (one row, 55, has Y1 = Y2 = 29.87; 667 have Y1 < Y2).
Evidence: Φύλλο1 I2:J769.
Confidence: high.

## Case uci-efficiency-codes-and-design-grid

### 4d96b5e9-bd18-4732-b3f0-3df0f60a1324
X6 takes codes 2, 3, 4 and 5 (192 rows each). The catalogue defines X6 only as "Orientation" (Integer, no units) with no compass legend, so it does not say which code is north.
Evidence: Φύλλο1 F2:F769; Metadata.json variables[name=X6]; SourceGuide paragraph 2.
Confidence: high.

### 5681338e-d065-411c-bd8d-819de2da3453
Holding X1 to X5, X7 and X8 fixed gives 192 matched groups of 4 rows each, and every group contains all four orientation codes 2, 3, 4, 5.
Evidence: Φύλλο1 A2:J769.
Confidence: high.

### 78c765f9-ce5a-4215-9be0-178278627d02
No: only 16 of the 24 possible (X7, X8) pairs occur. X7 = 0 occurs only with X8 = 0 (48 rows), and X7 = 0.10, 0.25, 0.40 each occur with X8 = 1 to 5 (48 rows each). Distribution code 0 occurs only when glazing area X7 = 0.
Evidence: Φύλλο1 G2:H769.
Confidence: high.

## Case uci-efficiency-orientation-screening

### 53989afc-5210-405f-98ae-3e289be5c5d2
For X1 = 0.98, X7 = 0.40, X8 = 1 (rows 530 to 533): largest Y1 = 32.53 (X6 = 5, row 533), smallest 32.26 (tie X6 = 2 and 3, rows 530, 531); spread = 0.27.
Evidence: Φύλλο1 rows 530 to 533, column I.
Confidence: high.

### 5d8c502c-b3a1-44f8-b688-79c0a144fa72
S = (Y1 + Y2)/2 is lowest for X6 = 4 (row 532: Y1 32.49, Y2 32.83), S = 32.66; no tie (X6 = 2 32.82, X6 = 3 32.80, X6 = 5 32.79). The score is hypothetical.
Evidence: Φύλλο1 rows 530 to 533, columns I:J.
Confidence: high.

### 70c7007e-b1f6-4bc1-8f1b-d194678c3797
For X1 = 0.74, X7 = 0, X8 = 0 (rows 26 to 29): lowest Y1 = 6.01 at X6 = 4 (row 28); lowest Y2 = 10.90 at X6 = 2 (row 26). Codes only; the catalogue has no compass legend.
Evidence: Φύλλο1 rows 26 to 29, columns F, I, J.
Confidence: high.

## Case uci-efficiency-multiobjective-decisions

### 6c3d4728-148b-44cc-b895-0fb0468bddec
Row 26 (Y1 6.07, Y2 10.90) and row 28 (Y1 6.01, Y2 10.94) tie at alpha = 0.40 (common score 8.97). For alpha < 0.40 row 26 is preferred (lower Y2 dominates); for alpha > 0.40 row 28 is preferred (lower Y1).
Evidence: Φύλλο1 A26:J26 and A28:J28.
Confidence: high.

### 7d20894b-e4bc-45eb-8b95-4b6bb4d262f4
Only rows 26 and 28 have Y2 <= 11; the smallest Y1 among them is row 28 with Y1 = 6.01 and Y2 = 10.94.
Evidence: Φύλλο1 rows 26 and 28, columns I:J.
Confidence: high.

### f41b77bf-0b32-4e6b-af44-046948e232d3
Two rows are Pareto-optimal: row 28 (Y1 6.01, Y2 10.94) and row 26 (Y1 6.07, Y2 10.90); every other row is dominated.
Evidence: Φύλλο1 I26:J26 and I28:J28.
Confidence: high.

## Case uci-efficiency-geometry-field-reconciliation

### 9c6c053b-075a-4f49-ae45-eda77edb0423
Row 2: X4/X2 = 110.25/514.5 = 21.43%. X3 + X4 = 294 + 110.25 = 404.25, which is 110.25 below X2 = 514.5 (exactly one more X4).
Evidence: Φύλλο1 A2:J2 (B2, C2, D2).
Confidence: high.

### a917ea1a-73fa-401d-af5f-dd78aa498f2b
X2 = X3 + 2 x X4 holds in all 768 configurations: 0 violations (max deviation 0). It is a numerical identity in the table, not a documented definition (metadata gives no formula or units).
Evidence: Φύλλο1 B2:D769.
Confidence: high.

### b31a0aa5-d8f8-4795-a905-f75bf73f9615
Each of the 12 X1 values has exactly one X2 value (64 rows each), and each X2 has one X1, so X1 and X2 are one-to-one. The table cannot vary compactness with X2 fixed; a compactness-only effect cannot be isolated from surface area.
Evidence: Φύλλο1 A2:B769.
Confidence: high.

## Case uci-efficiency-workbook-coverage

### b4bd486a-4813-43d8-a17a-c07ad0ca9757
No missing cells in A2:J769 (all 7,680 hold numbers), consistent with has_missing_values = "no". Rows 770 to 1297 are entirely blank and columns K:L are empty; they are formatting extent outside the table, not missing observations.
Evidence: Φύλλο1 A1:J769 and used range A1:L1297; Metadata.json has_missing_values.
Confidence: high.

### c40b8c03-8bb6-4e5a-bc52-ae6deffd25e3
The data are on sheet Φύλλο1 (Φύλλο2 and Φύλλο3 are empty): 768 nonempty samples (rows 2 to 769) and 10 data columns (X1 to X8, Y1, Y2), not the 1,296 rows / 12 columns implied by the formatted extent A1:L1297. Matches metadata num_instances = 768.
Evidence: Φύλλο1 A1:J769; Metadata.json num_instances.
Confidence: high.

### f73f91fd-304f-443f-a1bb-34e790d015d5
Grouping by X1 to X5 gives 12 distinct templates with 64 configurations each (4 orientations x 16 glazing area/distribution pairs).
Evidence: Φύλλο1 A2:E769.
Confidence: high.
