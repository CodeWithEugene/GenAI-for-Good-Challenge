# ubem_stock: expected answers (24 questions, 6 cases)

CSV = urban_building_stock_datasets_21022024.csv; RM = ReadMe_21022024.xlsx, sheet ReadMe; SN = SourceNote.txt. CSV line 1 is the header.

## coverage-and-identity

**0c1794db** Total_Building_Area has only 4 distinct values (85.91, 91.66, 107.69, 130.81) across 812,636 rows, each tied to a single Building_Type (Bungalow, Terraced, Semi Detached, Detached). It is not a unique key or building ID: a join would match each value to ~200k simulation rows. Evidence: CSV column Total_Building_Area; RM A22/E22; SN simulation sentence. Confidence: high.

**332b362d** The only name mismatch: the workbook lists Heating_Usage (RM A23), the CSV has Heating_Energy (column Z) instead. Column order also differs (position 22 is Heating_Usage in the workbook but Total_Heating_Energy in the CSV; position 26 is Total_Heating_Energy vs Heating_Energy), so match by name. Evidence: CSV header line 1; RM A2:A32. Confidence: high.

**4f8a6762** 812,636 data rows (812,637 lines including the header), fewer than one million. These are simulated parameter configurations (EnergyPlus/jEPlus), not real homes surveyed. Evidence: CSV lines 1 to 812,637; SN simulation sentence. Confidence: high.

**e09a874e** Historical = 408,670 rows; 2030 = 403,966 rows (total 812,636). "2030" labels the weather file used as a simulation input, not meter readings from 2030; the sources contain no metered data. Evidence: CSV Weather_File; RM B3/E3; SN. Confidence: high.

## dictionary-and-dimensional-checks

**0e5910dd** The workbook gives Total_Building_Area the unit "kWh/year" (RM D22). That is an energy unit, not an area unit, and it contradicts the field's own description and EUI's kWh/(m2*year). So it cannot be used as a floor-area unit without clarification or an explicit m² assumption. Evidence: RM A22, D22, E22. Confidence: high.

**3f57d36f** The workbook gives Occupancy_Level the unit "Person", described as the number of people regularly occupying the building. It is a headcount (CSV values 1 to 6), not people per m², so it must not be multiplied by area. Evidence: RM A16, D16, E16. Confidence: high.

**50c85974** No. The dictionary gives Photovoltaic_Power in kWh/year ("Energy generated annually"), which is annual energy. kW is power, so the kW label is unsupported. Evidence: RM A28, D28, E28. Confidence: high.

**ee1d88fb** The CSV minimum is 0.3 and the maximum is 4.5. 30,960 rows are below 0.45 (0.3: 12,561; 0.4: 18,399) and 162,061 are above 4 (4.1 to 4.5), so 193,021 rows fall outside the documented range. Evidence: RM D12; CSV column HVAC_Efficiency (K). Confidence: high.

## hypothetical-services-and-unit-conversion

**125fe809** Line 2 Lighting_Density = 7 W/m², so 7 × 160.5 = 1,123.50 W (1.12 kW). Over 2,670 h that is 2,999,745 Wh = 2,999.75 kWh/year. Evidence: CSV line 2 Lighting_Density; RM D15. Confidence: high.

**300bf545** 0.5 L/m²/day × 160.5 m² × 365 days = 29,291.25 L. Useful energy = 29,291.25 × 1 × 4.186 × 35 / 3,600 = 1,192.07 kWh/year. Input energy = 1,192.07 / 0.8 = 1,490.09 kWh/year. Evidence: CSV line 2 Domestic_Hot_Water_Usage; RM D13. Confidence: high.

**7320ef84** 0.5 L/m²/day × 160.5 m² = 80.25 L/day, which over 365 days is 29,291.25 L/year. Evidence: CSV line 2; RM D13. Confidence: high.

**c718ec3d** WWR on line 3 = 30% gives 12.36 m²; WWR on line 4 = 50% gives 20.60 m². The increase is 8.24 m². Evidence: CSV lines 3 and 4 Window_to_Wall_Ratio; RM D21 (%). Confidence: high.

## cohorts-and-comparison-scope

**1724856f** EUI on line 4 = 616.90 and on line 3 = 41.45, a change of −93.28% from line 4 to line 3. It cannot be attributed only to HVAC (0.7 vs 3.9): 16 of 22 inputs differ, including the U-values, rating, DHW, lighting, equipment, setpoints, air change, WWR and heating conversion factor (1.1 vs 1.83). Evidence: CSV lines 3 and 4. Confidence: high.

**1f683eb8** The all-row mean EUI is 215.53 (812,636 rows). The equal-weight average of the group means, (213.11 + 217.91)/2, is 215.51. They differ by 0.01 because the groups have unequal row counts (2030: 403,966; Historical: 408,670). Both describe simulation rows, not real buildings. Evidence: CSV Weather_File and Energy_Use_Intensity. Confidence: high.

**675135cc** 0 rows disagree: all 812,636 rows agree. Agreement only shows internal consistency of simulated fields (Building_Energy_Rating is listed as an Input). The CSV has no address or certificate fields, and the SourceNote says these are simulations, not an address census. Evidence: CSV columns A and J; RM B2, B11; SN. Confidence: high.

**cd0ab38e** Within Historical weather, mean EUI is 266.23 for No (n = 160,446) and 186.68 for Yes (n = 248,224). Yes minus No = −79.55 (an absolute difference of 79.55). This does not isolate a causal effect: the groups differ in other inputs (wall U 1.24 vs 0.89, roof U 1.08 vs 0.73, DHW, air change, HVAC), and these are unmatched simulation rows. Evidence: CSV filtered columns; SN. Confidence: high.

## component-and-factor-reconciliation

**26d00e48** (13009.29/0.8 × 1.1 + 6813.844 × 1.83)/107.69 = 281.89, which matches the reported EUI 281.89 (difference ~0). Evidence: CSV line 2, the named columns and Energy_Use_Intensity. Confidence: high.

**6bacba06** 319.98 + 2335.5 − 1233.25 = 1,422.23, against a reported 1,483.884, a gap of 61.65 (reported higher). The gap cannot be assigned to a named missing component, because the ReadMe documents no other electricity component. (Observed pattern, not documented: in every PV row the gap is 5% of Photovoltaic_Power.) Evidence: CSV line 3; RM rows 25, 26, 28, 29. Confidence: medium, because the reference may want only the "no" without the 5% pattern.

**884b9cbd** 9,548.84 + 3,460.44 = 13,009.28, which is 0.01 below the reported Total_Heating_Energy of 13,009.29. Evidence: CSV line 2; RM E27. Confidence: high.

**f3229933** No. Total_Heating_Energy already includes heating and water (RM E27), and Heating_Energy + Water_Systems_Energy reproduces it within 0.01 in all 812,636 rows. Adding all three double-counts (about 2× the total). Use Total_Heating_Energy alone (kWh/year). Evidence: RM A27/E27; CSV columns V, W, Z. Confidence: high.

## shortlisting-and-precision

**3534cde7** An upper bound of HVAC ≤ 4 would exclude 11,081 of the 20,342 shortlisted rows (HVAC 4.1 to 4.5), leaving 9,261. It also removes the current lowest-EUI row (line 6944). That is a substantive filter, not a formatting change. Evidence: CSV shortlist filter; RM D12. Confidence: high.

**5fece190** 20,342 simulation rows (configurations) meet the shortlist. Evidence: CSV filter. Confidence: high.

**8ae7968d** No. Full-precision sorting puts line 459140 (13.672237716…) at position 36. Rounding both it and line 351531 (13.674370350…) to 13.67 creates a tie, and the line tie-break then selects line 351531. Evidence: CSV lines 351531 and 459140 Energy_Use_Intensity. Confidence: high.

**ff5faa73** CSV line 6944, reported EUI 11.154206487744563 (11.15 kWh/(m2*year)). Evidence: CSV line 6944. Confidence: high.
