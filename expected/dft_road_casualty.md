# dft_road_casualty: expected answers (review checklist, not read by the pipeline)

Files: 2025 STATS19 collision (101,525 rows), vehicle (183,948) and casualty (127,883) CSVs; historical revisions CSV (824 rows); data guide `.xlsx` (sheet `2024_code_list`, 1,826 rows; note casualty_type 23 has two labels, rows 1778-1779, and casualty_type 33 used in the data is not listed for casualties); severity-adjustment and historical guidance `.txt` (one line = one DOCX paragraph); Publisher.html; Analysis.md; SourceGuide.md. Area = police_force in the collision table; casualties joined on collision_index (+ vehicle_reference for vehicle linkage).

## Case eadef066 (Metropolitan Police bus and coach)

### 12ab2471-7560-47ae-a8f6-0dd4976c9e2a
No route can be ranked: the files have no bus-route identifier and no passenger-journey (exposure) data, so "most dangerous per passenger journey" cannot be computed; the source guide says the data is not an exposure-normalised risk ranking or a source of route identities. What is missing is route IDs per bus vehicle and passenger journeys per route; the files only give 1,343 Met collisions with 1,361 bus/coach (vehicle_type 11) records.
Evidence: vehicle CSV header; SourceGuide.md paragraph 3; data guide 2024_code_list row 1432.
Confidence: high.

### 2b40448a-dccc-422d-bf6b-6f8a04e1318a
308 is the collision-level count: pedestrians in any Met collision involving a bus/coach = 308; pedestrians linked to the bus/coach vehicle record itself (collision_index + vehicle_reference) = 286; difference 22.
Evidence: casualty CSV casualty_class joined to vehicle CSV vehicle_type=11 and collision police_force=1; Analysis.md paragraph 1.
Confidence: high.

### 371cf691-d5eb-4a90-b8fa-07efe34c4f3a
Of 1,169 casualties linked to Met bus/coach vehicle records, 829 were passengers (casualty_class 2) = 70.92%.
Evidence: casualty CSV casualty_class, vehicle_reference join; vehicle CSV vehicle_type=11; collision police_force=1.
Confidence: high.

### e8578025-244a-4532-ab70-0562fbc76905
1,343 Metropolitan Police collisions involved a bus or coach (vehicle_type 11), comprising 1,361 bus/coach vehicle records (18 collisions had more than one).
Evidence: vehicle CSV vehicle_type=11; collision CSV police_force=1; guide row 1432.
Confidence: high (minibuses, vehicle_type 10, excluded).

## Case dcb5c59d (micromobility)

### 19015b3f-d8b7-462e-b7c8-c78a8ce91cdb
The casualty (collision 2025010606376, casualty 1) is aged 0 but is a passenger (casualty_class 2, seated bus passenger, casualty_type 11), not a driver; the associated vehicle 1 is a bus whose driver age is 60. No zero-year-old driver: do not change the record.
Evidence: casualty CSV collision_index=2025010606376, casualty_reference=1; vehicle CSV same collision, vehicle_reference=1.
Confidence: high.

### 52e3ea7a-fc8e-4731-94a8-b68248fc6257
190 Met casualty records have escooter_flag = 1, across 184 collisions (vs 247 flagged vehicle records). They need not match because casualty and vehicle records are different units: the vehicle flag marks the vehicle, the casualty flag a casualty using an e-scooter (uninjured riders are not casualties, one vehicle can have several casualties); the casualty flag was introduced in 2025, the vehicle flag in 2023.
Evidence: casualty CSV escooter_flag=1 with police_force=1; guide rows 1678 and 1815; Analysis.md paragraph 1.
Confidence: high.

### ae2da702-68ba-4da6-a42c-fa7bdf21b447
247 Met vehicle records have escooter_flag = 1, belonging to 246 distinct collisions.
Evidence: vehicle CSV escooter_flag=1 joined to collision police_force=1; guide row 1678.
Confidence: high.

### ae4f7601-aa23-42c6-b6d2-0aa0d3c58504
casualty_type 23 selects 481 GB casualty rows. The codebook is not enough: it lists two labels for code 23 (Electric motorcycle rider or passenger, 2011 specification; Personal Powered Transporter, 2024 specification), and specification-dependent entries must not be collapsed; none of the 481 has the e-scooter flag, while the 1,162 flagged e-scooter casualties are coded casualty_type 33.
Evidence: casualty CSV casualty_type=23; guide rows 1778-1779; Analysis.md paragraph 1; Publisher.html revisions note.
Confidence: high.

## Case c293078e (severity in two police areas)

### 20560b39-7aed-4bee-a217-b49e57ffb3a7
Thames Valley: recorded serious 677, severity-adjusted serious 734.04 (sum of casualty_adjusted_severity_serious over non-fatal casualties), difference +57.04. Describe it as a modelled estimate of serious casualties as if all forces used injury-based reporting, not a recorded count.
Evidence: casualty CSV with police_force=43; severity guidance paragraphs 3 and 8; Analysis.md paragraph 4.
Confidence: high.

### 23b0c7c2-3fd8-46a8-970e-af685f9921e2
No: for Hampshire adjustment decreases the total, recorded serious 949, adjusted 905.89, signed change -43.11.
Evidence: casualty CSV with police_force=44.
Confidence: high.

### 8d0b8fd5-3660-413c-92f7-bf422c3d7907
Use 734.04 + 58 fatal casualties = 792.04. The zero adjustment values on the 58 fatal rows do not mean no fatalities: fatal casualties are excluded from adjustment and have no probability.
Evidence: casualty CSV police_force=43, casualty_severity and casualty_adjusted_severity_serious; severity guidance paragraph 3.
Confidence: high.

### a3497c6c-d9e2-42d2-a73f-3c5585b6da8b
Injury-based reporting share: Thames Valley 41.78% (1,548 of 3,705), Hampshire 37.92% (1,632 of 4,304). Hampshire has the lower IBRS share, so its adjusted estimate has the greater reporting-system uncertainty.
Evidence: casualty CSV casualty_injury_based by police_force; severity guidance paragraph 10.
Confidence: high.

## Case dc2a527e (revisions and historical comparability)

### 3bca02ef-98cd-49e4-bc6a-96234942dc84
Collision 199850A310813 is a 1998 collision (Devon and Cornwall) revised on 28/09/2022: local_authority_district 594 (Penwith) -> 599 (Isles of Scilly), location_easting_osgr 190800 -> 90800, local_authority_ons_district E07000023 (Penwith) -> E06000053 (Isles of Scilly). It is a correction, not a new 2022 collision.
Evidence: revisions CSV accident_index=199850A310813 (3 rows); guide row 1826.
Confidence: high.

### 9b9f36d6-51bc-4a56-bc64-d3510a82df7f
824 change rows and 127 distinct accident_index values as stored. Neither should be added to the 2025 total: they are corrections to earlier years' records (accident years 1994-2024), not new collisions.
Evidence: revisions CSV; Publisher.html changes and revisions.
Confidence: medium (667 rows store accident_index in scientific notation, e.g. 2.0175E+12; rebuilt from year + ref_no there are 608 distinct collisions. The reference may use either 127 or 608).

### adf804e8-7dd4-420c-9853-c4e2e5cda127
(1) Vehicle codes change between specifications: cars are vehicle_type 9 since the 2005 specification but 109 before, so filtering on 9 alone breaks old-versus-new comparisons. (2) Six-digit coordinates are not all accurate to 1 m: 2005-specification coordinates were recorded to 5 figures (10 m) with a trailing zero added, and true 6-figure coordinates only came from 2018.
Evidence: Understanding-historical-road-safety-data.txt paragraphs 5, 9, 11, 12; guide rows 1430, 1451.
Confidence: high.

### c8c2bd93-289e-4b8e-a207-670343edb75c
No. Describe it as 101,525 reported personal-injury road collisions on public roads in Great Britain in 2025, reported to the police and recorded via STATS19; it excludes Northern Ireland and damage-only collisions.
Evidence: collision CSV (all rows); Publisher.html About this data; SourceGuide.md paragraph 3.
Confidence: high.

## Case 37be534c (calendar and clock)

### 4bbadf49-1d40-4132-b402-b7fabe7e0a80
172 Met collisions are dated Sunday between 00:00 and 02:00. Keep them on Sunday: the method uses calendar date, not a renamed Saturday-night shift.
Evidence: collision CSV police_force=1, date, time, day_of_week; Analysis.md paragraph 3.
Confidence: high.

### 8da04745-8126-44dc-9f65-b1ffbe501415
52 Met collisions are dated 30/03/2025. No: times are HH:MM local clock values with no time-zone field, and a time-zone policy must be set before any UTC conversion; do not apply a blanket one-hour shift.
Evidence: collision CSV date=30/03/2025, police_force=1; guide row 80; Analysis.md paragraph 3.
Confidence: high.

### 95e3380b-89e4-4558-ba91-095524bb6688
Dates are day/month/year: 03/04/2025 = 3 April 2025 (64 Met collisions), 04/03/2025 = 4 March 2025 (65).
Evidence: collision CSV date field with police_force=1; guide row 72; Analysis.md paragraph 3.
Confidence: high.

### e6b6f2b8-ab2e-44e1-b565-65613353a331
None: all 101,525 GB collisions have a day_of_week code that matches the calendar weekday of the date (0 disagree).
Evidence: collision CSV date and day_of_week; guide rows 73-79.
Confidence: high.

## Case c243b433 (West Midlands child casualties)

### 5f4214ba-e320-470b-80e9-f53564d45ba3
727 West Midlands casualties were under 16 (ages 0-15); 125 have age missing (-1) and 10 are recorded as age 0 (kept as valid ages and included in 727).
Evidence: casualty CSV age_of_casualty joined to collision police_force=20; guide row 1699; Analysis.md paragraph 2.
Confidence: high.

### 6bcde794-45f9-4050-8bb0-b3a950921e42
11.99% of all 6,061 West Midlands casualties (727/6,061); 12.25% of the 5,936 with known age.
Evidence: as above.
Confidence: high.

### ae16906e-b1f8-4666-8db5-820c2b9da738
225 under-16 casualties fall in the Monday-Friday 08:00-09:00 / 15:00-16:00 windows, in 208 distinct collisions.
Evidence: casualty CSV age, collision CSV date/time, police_force=20; Analysis.md paragraph 2.
Confidence: high.

### b31d5ecd-0b4d-415b-8944-357f660cc6b3
155 of the 225 were pedestrians = 68.89%. Not accurate: the window is an analytical screen, not a verified school-journey or term-time population, there is no casualty journey-purpose field, and 70 were not pedestrians.
Evidence: casualty CSV casualty_class; Analysis.md paragraph 2.
Confidence: high.
