# dublin_certificates: expected answers (review checklist, not read by the pipeline)

## Case febc7017 (historic-monthly.csv, legacy-metadata.json, Analysis.md)

**06ac27b3-c6e6-4a34-a4bb-8bb0fca5fb19**
Yes. Although the catalogue says monthly readings start in November 2009 (Date Range 2009-11-07 to 2013-02-21), the CSV has a full 2008 column: 12 of 12 months populated, summing to 5,292,351, which matches the Totals row. The sources do not explain the mismatch.
Evidence: historic-monthly.csv column 2008 rows January-December and row Totals; legacy-metadata.json result.notes / Date Range.
Confidence: high.

**08632a10-8d56-4220-90d1-dafbf2c1c615**
Adding the twelve 2010 months gives 5,785,469, which agrees exactly with the Totals row (5,785,469).
Evidence: historic-monthly.csv column 2010 lines 2-13 and Totals line 14.
Confidence: high.

**0946babd-9f63-4e6c-94d4-d0fc7e8f6a36**
No. The 2009 peak was October (594,067); the 2010 peak was July (532,181).
Evidence: historic-monthly.csv columns 2009 and 2010, rows October and July.
Confidence: high.

**5368dab4-9404-4eca-84bc-0d772128861a**
No. The 2010 total (5,785,469) has no unit, energy carrier (gas or electricity) or meter/block label in the CSV, and the catalogue says the dataset mixes gas and electricity readings split by block. Before converting we would need the unit, the carrier and meter scope, and an emission factor for that carrier and year, none of which the sources supply.
Evidence: historic-monthly.csv header row and Totals 2010; legacy-metadata.json result.notes; Analysis.md paragraph 4.
Confidence: medium (wording of the "needed" list may differ from the reference).

**e19d4f2f-f0bc-40c2-a14d-536a6180af31**
2011 has 4 populated months (January-April, sum 1,760,368); May to December are blank and the Totals cell is empty. So its sum cannot be reported as a full-year reduction against 2010 (5,785,469); only the same months compare: January-April 2010 = 1,888,208, which makes 2011 6.77% lower.
Evidence: historic-monthly.csv column 2011 lines 2-13 and Totals; column 2010 January-April.
Confidence: high.

**e55936f2-2a19-4bb9-8b3b-98dd0e9406dd**
January-April 2010 = 1,888,208; January-April 2011 = 1,760,368; change -127,840, i.e. -6.77% relative to 2010.
Evidence: historic-monthly.csv columns 2010 and 2011, rows January-April (lines 2-5).
Confidence: high.

## Case 3d06119d (GeoJSON)

**1f485499-dc32-4bff-af25-19fbe1592e36**
No. certificates-2022.geojson has 22 features and certificates-2025.geojson 42 features, but every geometry is null (0 usable geometries in each) and neither declares a CRS, so the buildings cannot be mapped from these files.
Evidence: each geojson, features[*].geometry; Analysis.md paragraph 4 ("Do not infer missing ... geometries").
Confidence: high.

## Case 4defb7fa (certificates-2023.csv, certificates-2025.csv)

**3ce08d55-47de-48fe-824f-1262dc817b52**
No. The column is only labelled "kgCO2 indicator": a kg figure, not tonnes, with no stated denominator, period or definition in the file or metadata. Multiplying by the 40,862 m² floor area would assume an undocumented per-m²-per-year basis; a published definition of the indicator (unit basis, period, method/emission factors) is missing.
Evidence: certificates-2025.csv Building=Civic Offices, kgCO2 indicator and Total m²; Analysis.md paragraph 4.
Confidence: medium (whether the reference mentions the hypothetical 4,123.38 t product is unknown).

**6676a336-d798-47ae-bf5b-9df552cb4831**
Swan Leisure (ID 448, rating C3) is the only 2025 row with an empty Previous Rating. A blank cell only shows a missing value; it establishes neither a first certificate nor a new building (absence from the 2023 file only means it was not listed there).
Evidence: certificates-2025.csv Building=Swan Leisure (line 24), Previous Rating.
Confidence: high.

**c179c7e1-a7fd-4925-a2ef-73b5065b96c4**
46173 = 1899-12-30 + 46173 days = 31 May 2026 (an explicit analysis assumption in Analysis.md, not a publisher dictionary). The 2025 file/certificate year is a snapshot label, not the expiry date.
Evidence: certificates-2025.csv column Valid Until; Analysis.md paragraph 3.
Confidence: high.

**f6242c9d-7cd8-4d83-b10a-0774d0976844**
Central Library went from C2 (2023) to D2 (2025); electricity intensity rose from 158.34 to 259.07 kWh/m²/yr, +100.73 kWh/m²/yr (+63.62%). The rating alone cannot give the energy amount: that needs floor area (2,013 m²) times the intensities (heating+electricity proxy 555,608.13 to 878,493.33 kWh/yr).
Evidence: certificates-2023.csv and certificates-2025.csv, Building=Central Library (line 12).
Confidence: high.

## Case c41f5406 (2022, 2023, 2025 CSVs)

**6a0c9fc4-2aab-4589-914a-8797c2a32c4f**
Common cohort (22 buildings): simple mean electricity intensity 165.42 (2023) to 173.41 (2025) kWh/m²/yr, +4.83%; floor-area-weighted mean 193.30 to 191.04 kWh/m²/yr, -1.17%. They tell opposite stories, so "the average went up" depends on the simple mean.
Evidence: certificates-2023.csv and certificates-2025.csv columns Total m² and Electricity; Analysis.md paragraph 2.
Confidence: high.

**81ab7dfe-339e-41de-b284-13003750fb76**
All rows: 37,573,009.07 (2023, 22 rows) to 46,053,632.59 kWh/yr (2025, 42 rows), +22.57%. Common cohort: 37,573,009.07 to 35,653,481.57 kWh/yr, -5.11%. The rise comes from 20 extra 2025 rows (10,400,151.03 kWh/yr); like for like, the proxy fell.
Evidence: certificates-2023.csv, certificates-2025.csv, Total m² x Heating + Electricity.
Confidence: high.

**8720ea1f-8abd-498a-b47b-a82daad8ab58**
Civic Offices: 40,862 m² x 201.44 = 8,231,241.28 kWh/yr, so a 10% cut = 823,124.13 kWh/yr, the largest. It is not the highest-intensity building: Markievicz Leisure Centre has 484.43 kWh/m²/yr (10% = 68,837.50 kWh/yr).
Evidence: certificates-2025.csv Building=Civic Offices and Building=Markievicz Leisure Centre.
Confidence: high.

**b7a5258c-89bc-4de3-8e19-5537a73b5ee9**
Coolock Swimming Pool: 1,092.73 kWh/m²/yr x 782 m² = 854,514.86 kWh/yr; Civic Offices: 83.13 x 40,862 = 3,396,858.06 kWh/yr. Civic Offices has the larger annualised heating proxy despite the much lower intensity.
Evidence: certificates-2025.csv Building=Coolock Swimming Pool (line 33) and Civic Offices (line 2).
Confidence: high.

**e1ade73c-f653-4521-9d30-ae5749ab6a93**
Civic Offices heating+electricity proxy: 12,406,111.82 kWh/yr (2022) to 11,628,099.34 kWh/yr (2025), -6.27%. That does not demonstrate a retrofit saving: it is a change in certificate-listed intensities on an unchanged floor area, with no record of works, intervention or normalisation.
Evidence: certificates-2022.csv and certificates-2025.csv Building=Civic Offices; Analysis.md paragraph 2.
Confidence: high.

## Case 73089352

**be4f604e-7c6a-44d9-ab57-cfe0c00a2139**
2022: 22 buildings, 2023: 22, 2025: 42; 22 appear in all three. The 20 extra 2025 entries cannot be called newly built: the files hold no construction dates, 19 of the 20 carry a Previous Rating, and the dataset covers "all Council buildings regularly visited by the public".
Evidence: the three CSVs' Building columns; certificate-metadata.json result.notes.
Confidence: high.

## Case 0aca42d2

**fed8e8e3-8121-471d-8eb7-3cdfbf2c979f**
Civic Offices is ID 935 in 2022, 852 in 2023 and 935 in 2025. ID is not a stable building key (Civic Offices is the only building whose ID changes), so an ID join drops or mismatches its 2023 row. No snapshot assigns these IDs to a fire station, so the "fire station" comes from a faulty join. Join on the exact Building name, as Analysis.md defines.
Evidence: the three CSVs, Building=Civic Offices (line 2), column ID; Analysis.md paragraph 1.
Confidence: medium (the question's "fire station" premise cannot be reproduced from the IDs; the reference may describe the mismatch differently).
