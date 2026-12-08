# uci_load_diagrams: expected answers (review checklist, not read by the pipeline)

`EightClients_CompletePeriod.csv`: semicolon delimiter, decimal comma, 140,256 rows (lines 2-140257), timestamp + MT_003, MT_057, MT_125, MT_162, MT_200, MT_279, MT_347, MT_370. Values are kW per 15 min; kWh = value / 4 (PublisherMetadata.json, data.additional_info.summary, line 2). "Rows labelled D" = D 00:00:00 to D 23:45:00, no shifting. 2012-01-16 = lines 36481-36576.

## Case portfolio-and-planning-scenarios

### 12a9ebdb-ea69-446c-897e-41aefba64d56
MT_162 on 2012-01-16: 28 labels 00:00-06:45 = 1,575.29 kWh x €0.12 = €189.03; 68 labels 07:00-23:45 = 7,816.81 kWh x €0.25 = €1,954.20; total €2,143.24 (daily energy 9,392.10 kWh).
Evidence: CSV column MT_162, timestamps 2012-01-16 00:00:00 to 23:45:00; metadata summary (divide by 4).
Confidence: high.

### 178eba84-14c0-4ac7-9f1b-6e38e6fb578d
Highest simultaneous total of MT_125 + MT_162 + MT_200 on 2012-01-16 is 1,605.64 kW at 2012-01-16 18:45:00. Separate maxima (MT_125 67.95 kW at 13:45, MT_162 622.48 kW at 09:30, MT_200 992.29 kW at 12:45) sum to 1,682.72 kW, 77.08 kW (4.80%) higher, because the peaks occur at different labels.
Evidence: CSV columns MT_125, MT_162, MT_200, 2012-01-16 rows.
Confidence: high.

### 62cce95b-4bf8-4c8d-bce4-4310a6faabd2
No. A 1600 kW cap is exceeded at one label: 2012-01-16 18:45:00, combined 1,605.64 kW, excess 5.64 kW (energy 1.41 kWh).
Evidence: CSV columns MT_125, MT_162, MT_200, 2012-01-16 rows.
Confidence: high.

### 7d5799b2-65da-41ce-87fc-b23eebe85767
Capping the combined MT_125 + MT_162 + MT_200 power at 1250 kW on 2012-01-16 removes 2,888.41 kWh (sum of excess kW 11,553.65 / 4) over 61 of 96 labels (08:30 to 23:30); peak excess 355.64 kW at 18:45.
Evidence: CSV columns MT_125, MT_162, MT_200, 2012-01-16 rows; metadata summary (divide by 4).
Confidence: high.

## Case coverage-and-date-labels

### 1b5c617d-c179-4340-b0b6-fc2d616c3c39
The CSV holds 8 client series (MT_003, MT_057, MT_125, MT_162, MT_200, MT_279, MT_347, MT_370); the original ElectricityLoadDiagrams20112014 dataset describes 370 clients.
Evidence: CSV header line 1; metadata data.abstract / data.num_instances = 370.
Confidence: high.

### 54bf8891-5067-4f8a-931c-b2e0af56d50e
35,136 rows carry a 2012 timestamp. That is 366 x 96: 2012 is a leap year; there are no duplicate timestamps, so the excess over 35,040 is not duplication.
Evidence: CSV timestamp column, rows starting 2012-.
Confidence: high.

### cd9a942f-200a-401b-b758-1199c1f0159f
No. 1,460 of 1,462 date labels have 96 rows, but the endpoints do not: 2011-01-01 has 95 (the file starts at 00:15:00) and 2015-01-01 has 1 (00:00:00). Clock-change days also have 96 rows but do not represent 96 elapsed quarter-hours.
Evidence: CSV timestamp column grouped by date; lines 2 and 140257; metadata summary line 4.
Confidence: high.

### f622b025-c963-4750-bd59-080f3e41a6bd
No. First timestamp 2011-01-01 00:15:00, last 2015-01-01 00:00:00; the one 2015 row is the end-of-interval label closing the last quarter-hour of 2014, not 2015 consumption.
Evidence: CSV lines 2 and 140257.
Confidence: medium (the end-of-interval reading is inferred from the 00:15 start, not stated by the publisher).

## Case zeros-and-observation-limits

### 1e95c9f4-c419-4e37-8ad5-2169b2d6b674
No. The publisher says clients created after 2011 have consumption set to zero, so the 2011-2012 zeros mean the client was not yet in the series, not zero demand. First positive value: 2013-01-01 00:15:00 (8,086.49 kW).
Evidence: CSV MT_370 line 70178; metadata summary line 3.
Confidence: high.

### f187afa6-914f-4bb7-9ec8-c59858e18ba0
No. The file has only a timestamp and anonymous MT_ client columns; the metadata lists no variables or demographics and calls them only "points/clients", so offices and wards cannot be identified without an external key.
Evidence: CSV header line 1; metadata data.variables, data.demographics, data.abstract.
Confidence: high.

### f5de2d14-45f9-4aab-92f6-aa963cbe2c0f
MT_347's last positive value is 2014-12-18 12:45:00 (7.36 kW), followed by 1,293 zero rows (~13.5 days). That is not a confirmed closure: the sources give no closure dates, and MT_347 earlier had a 43,044-row zero run (2012-12-07 00:30 to 2014-02-28 09:15) after which readings resumed.
Evidence: CSV MT_347 line 138964; metadata summary (no status fields).
Confidence: high.

### fdad4079-fa70-40d3-96af-74e2a70a3483
No. "No missing values" means no blank cells; the publisher fills zeros for clients created after 2011 and for the spring clock-change hour, so many zeros are placeholders, not observed zero load, and nothing flags which is which.
Evidence: metadata summary lines 1, 3, 4; CSV zero counts per column.
Confidence: high.

## Case comparisons-and-constrained-choice

### 2c2bb10d-2a8e-490a-b2f0-585e9705eb39
MT_162 on 2012-03-25: mean of all 96 values 164.34 kW; mean of the 88 non-zero values 179.28 kW (14.94 kW higher). They differ: the 8 zeros (01:00-02:45) include the spring clock-change placeholder hour, so the non-zero mean describes only recorded intervals, while the all-values mean includes the zeros.
Evidence: CSV MT_162, 2012-03-25 rows (lines 43105-43200); metadata summary line 4 (March rule).
Confidence: high.

### 4e8a831e-db7e-4c5f-ba2a-38c43fff3c52
No. 7,531.02 kWh (Mon 2012-06-18) vs 6,812.83 kWh (Tue 2013-06-18), -9.54%, is two single days; the file has no intervention, weather or occupancy data, the weekdays differ, and daily energy varies widely within each June (2013: 1,898.20 to 7,363.73 kWh).
Evidence: CSV MT_162 rows for both dates.
Confidence: high.

### 75a152e3-5bb3-4cb1-af98-e702161c6cfb
MT_162: 7,531.02 kWh on 2012-06-18 and 6,812.83 kWh on 2013-06-18, a change of -718.19 kWh = -9.54% from the 2012 value.
Evidence: CSV MT_162, lines 51265-51360 and 86305-86400.
Confidence: high.

### bb5eeaf3-55f9-4b62-b936-75e6a5038536
Baselines on 2012-01-16: MT_125 854.14, MT_162 9,392.10, MT_200 18,683.09 kWh, so savings 68.33, 939.21, 1,120.99 kWh. Under €9,000 the best subset is MT_200 alone (1,120.99 kWh for €6,000), beating MT_125 + MT_162 (1,007.54 kWh for €9,000).
Evidence: CSV columns MT_125, MT_162, MT_200, 2012-01-16 rows.
Confidence: high.

## Case import-and-physical-quantities

### 43979b89-70e6-433d-bca3-201f6a7144c9
MT_162's highest reported load on 2012-01-16 is 622.48 kW at the label 2012-01-16 09:30:00.
Evidence: CSV MT_162, 2012-01-16 rows.
Confidence: high.

### 828abd00-8f62-4644-9e4c-eae906cee74c
9,392.10 kWh: the 96 kW values sum to 37,568.40, divided by 4 per the publisher's convention.
Evidence: CSV MT_162, 2012-01-16 rows; metadata summary line 2.
Confidence: high.

### cc0f0c5f-c5de-4013-9484-06776912fa48
Mean reported power is 391.34 kW. The colleague's 9,392.10 / 96 = 97.83 kWh is the average energy per quarter-hour, not power; mean power = daily kWh / 24 h = 391.34 kW.
Evidence: CSV MT_162, 2012-01-16 rows; metadata summary line 2.
Confidence: high.

### d8839dcf-cf61-4820-9ad6-b87c0b1d816e
No. The CSV uses a decimal comma (semicolon delimiter), so it is 158.006... kW = 158.01 kW, MT_162 at 2011-01-01 00:15:00; the field is average power in kW over the 15 minutes (39.50 kWh of energy).
Evidence: CSV MT_162 line 2; metadata data.variable_info and summary line 2.
Confidence: high.

## Case clock-changes-and-source-conflicts

### 4dbd5921-8a62-4012-ba55-4cf64d8acba2
Not both. At 2012-03-25 01:15:00 MT_162 = 0 (agrees) but MT_003 = 1.74 kW (does not); MT_279 (104.17 kW) is also non-zero, so the "zero for all points" statement is not literally true in this file.
Evidence: CSV line 43110, columns MT_003 and MT_162; metadata summary line 4, sentence 3.
Confidence: high.

### 9485d254-000a-4ec5-8325-e8f7e217cadc
8 zero rows; not all in 01:00-<02:00: four at 01:00-01:45 and four more at 02:00, 02:15, 02:30 and 02:45.
Evidence: CSV MT_162, 2012-03-25 rows (lines 43105-43200).
Confidence: high.

### a56ab945-6a82-4c3a-af50-da8b31cee26a
The publisher says that on the October change day (25 hours) the 1:00-2:00 values aggregate the consumption of two hours, still in one set of 96 rows. Duplicating rows would only copy the aggregate; the two separate hour profiles cannot be recovered.
Evidence: metadata summary line 4, sentences 2 and 4.
Confidence: high.

### ae4e61f8-cbce-49f3-a3ea-c2670203d989
No. Both days have 96 rows, but the publisher says 25 March 2012 had 23 hours (1:00-2:00 rows zero-filled) and 28 October 2012 had 25 hours (1:00-2:00 rows aggregate two hours), so rows do not map one-to-one onto elapsed quarter-hours.
Evidence: CSV timestamp rows for both dates; metadata summary line 4.
Confidence: high.
