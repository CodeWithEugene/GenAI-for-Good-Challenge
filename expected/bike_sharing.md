# bike_sharing: expected answers (review checklist, not read by the pipeline)

Sources: day.csv (731 rows), hour.csv (17,379 rows), Readme.txt, publisher_metadata.json. No Train questions in this family, so the conventions below are not calibrated against a reference answer.

## Case incomplete-hours-and-denominators

**0e000229-2b6a-467a-9c84-5f79b7c5a2ce**: No, leap day was not dropped: hour.csv has 23 hourly rows for 2012-02-29, and hour label 4 is absent (labels 0 to 23 otherwise present). day.csv has the date with cnt 1,834, which equals the sum of the 23 hourly rows.
Evidence: hour.csv, dteday=2012-02-29 (instant 10056-10078), hr; day.csv, dteday=2012-02-29, cnt. Confidence: high.

**35422437-71cd-43c8-a266-e8395c04828e**: 30 October 2012 has 11 hourly rows, first hour label 13 and last 23; labels 0 to 12 (13 hours) are absent and are not filled in. The 11 rows hold 1,096 rentals, equal to the daily cnt (the Readme links this date to Hurricane Sandy as a search example).
Evidence: hour.csv, dteday=2012-10-30 (instant 15885-15895), hr; day.csv, dteday=2012-10-30, cnt. Confidence: high.

**7ed885b2-f4f4-43b6-a461-9d6b6dfa71d7**: The lowest daily cnt is 2012-10-29 with 22 rentals (2 casual, 20 registered), and it has 1 hourly row (hour 0). No, the 23 missing hourly rows do not prove the service was closed: the files have no service-status field, an absent row is only an unrecorded hour, and the Readme only mentions Hurricane Sandy (for 2012-10-30) as an external search example.
Evidence: day.csv, dteday=2012-10-29, casual/registered/cnt; hour.csv, dteday=2012-10-29, hr; Readme.txt, Associated tasks. Confidence: medium (the closure caveat's wording is a judgement call).

**a34b2f74-b1d5-49a2-8bfc-ede125cbc45f**: On 2 January 2011 hour label 5 is absent (23 rows). The mean temp over the 23 recorded hours is 0.363478, while inserting 0 for the absent hour and dividing by 24 gives 0.348333; the daily temp 0.363478 matches the recorded-hours mean.
Evidence: hour.csv, dteday=2011-01-02 (instant 25-47), hr and temp; day.csv, dteday=2011-01-02, temp. Confidence: high.

## Case coverage-and-keys

**1677ccc8-6951-44b7-8b13-0139d3ceea54**: The data covers 2011-01-01 to 2012-12-31, with 731 daily records (one per date). yr=0 is 2011 (365 records) and yr=1 is 2012 (366 records), as the Readme states ("year (0: 2011, 1:2012)").
Evidence: day.csv, dteday and yr; Readme.txt, field yr. Confidence: high.

**30fe1345-21de-4df6-aa0b-1e739ec1e7db**: No. has_missing_values = "no" refers to blank cells (there are 0 blank cells in hour.csv and day.csv), but 731 x 24 = 17,544 possible date-hour pairs against 17,379 rows means 165 date-hour pairs are absent, spread over 76 dates.
Evidence: publisher_metadata.json, data.has_missing_values; hour.csv, dteday and hr grouped by date. Confidence: high.

**629669a8-0e9e-4f32-a081-3751a4c9eae7**: hour.csv contains 17,379 hourly data rows, 10 fewer than the catalogue's num_instances of 17,389. The supplied Readme's own figure (Records: 17379 hours) matches the file.
Evidence: publisher_metadata.json, data.num_instances; hour.csv, instant 1 to 17379; Readme.txt, Files. Confidence: high.

**befcb93c-26b2-4cb2-8604-9507f2a926ec**: No. instant is a separate record index in each file (Readme: "record index"): instant 2 is the date 2011-01-02 in day.csv but 2011-01-01 hour 1 in hour.csv. Join the tables on dteday instead.
Evidence: day.csv, instant=2; hour.csv, instant=2; Readme.txt, field instant. Confidence: high.

## Case rental-accounting

**20abdd42-06bf-4526-a214-a71727cffccd**: Recorded rentals rose from 1,243,103 in 2011 to 2,049,576 in 2012, an increase of 806,473, which is 64.88% growth on the 2011 baseline.
Evidence: day.csv, cnt summed by yr (hour.csv gives the same totals). Confidence: high.

**29d5566f-c795-4b6c-a2d5-2097b25ccbea**: Both files total 3,292,679 rentals, and there are 0 dates where the daily cnt differs from the sum of that date's hourly cnt, even on dates with absent hours.
Evidence: day.csv, cnt; hour.csv, cnt summed by dteday. Confidence: high.

**634441d4-dbab-4d2a-8af7-fddc9ca9966d**: Yes: cnt = casual + registered holds on all 731 day.csv rows and all 17,379 hour.csv rows (0 mismatches), as the Readme's definition of cnt says.
Evidence: day.csv and hour.csv, columns casual, registered, cnt; Readme.txt, field cnt. Confidence: high.

**8bf7bd6f-9118-4127-ba3c-be4948a914bd**: September 2012 had the most recorded rentals, with a total of 218,573.
Evidence: day.csv, cnt summed over 2012-09-01 to 2012-09-30. Confidence: high.

## Case planning-and-evidence-limits

**25f916dc-8087-4e0f-b415-f3402b9d4598**: No. Only 3 hourly rows have weathersit 4 (2011-01-26 hr 16: 36; 2012-01-09 hr 18: 164; 2012-01-21 hr 1: 23), all with rentals, for a mean cnt of 223 / 3 = 74.33. Three examples are too few for a reliable estimate, they say nothing about unrecorded hours, and the association does not show cause.
Evidence: hour.csv, weathersit=4 (instants 586, 8855, 9124); Readme.txt, weathersit. Confidence: high.

**2d0f79df-75d4-4f3c-9b11-d956696b675e**: No. The files hold only system-wide hourly and daily counts with weather and calendar fields (the Readme says the data was aggregated on hourly and daily basis), with no station ID, location or bike availability. You would also need a station list with coordinates, per-station bike availability at 08:00, the resident's location and walking routes, and ideally trip-level start and end stations.
Evidence: hour.csv, header row; Readme.txt, Data Set. Confidence: medium (the list of missing items is open-ended).

**3bd94b72-0c92-4770-b2c9-0854e6c1a928**: On 29 and 30 October 2012 there were 89 casual and 1,029 registered rentals: 89 x 0.50 = 44.50, plus 1,029 x 0.20 = 205.80, plus 2 dates x 15 = 30.00, for a total of 280.30 credits.
Evidence: day.csv, dteday 2012-10-29 and 2012-10-30, casual/registered/cnt. Confidence: high.

**ee60e635-6d1b-42d6-a56d-d47a507b2bae**: The highest daily demand was on 2012-09-15 (a Saturday), with 8,714 rentals, of which 3,160 (36.26%) were casual. These are rental counts, not unique visitors (cnt counts rental bikes, and there is no user identifier).
Evidence: day.csv, dteday=2012-09-15, casual/registered/cnt; Readme.txt, field cnt. Confidence: high.

## Case workdays-and-demand-profiles

**475a06f0-ccc0-47be-9ef4-7febad339fdb**: On working days, hour label 17 has the highest mean cnt, at 525.29 over 499 recorded rows. On other days, hour label 13 is highest, at 372.73 over 231 rows.
Evidence: hour.csv, workingday=1 and hr=17; workingday=0 and hr=13. Confidence: high.

**4fa4902f-c43a-4276-bbbb-ffa11b703f8d**: The average daily cnt is 4,584.82 on working days (2,292,410 / 500 dates) and 4,330.17 on other days (1,000,269 / 231 dates).
Evidence: day.csv, workingday and cnt. Confidence: high.

**77a19e2e-ec71-477e-bee0-8e2794b762e4**: No. 2012-12-25 has weekday code 2 (Tuesday) but holiday = 1, so workingday = 0. The Readme defines workingday as 1 only if the day is neither weekend nor holiday.
Evidence: day.csv, dteday=2012-12-25, holiday/weekday/workingday; Readme.txt, field workingday. Confidence: high.

**f35043c9-58dd-4105-88cf-58c7bd546ed5**: Hour 17 on working days has 499 recorded rows totalling 262,120 rentals, so the mean over recorded rows is 525.29. Over all 500 working dates, counting the absent hour (2012-10-29) as zero, it is 524.24. The recorded-row mean is the average of observed hours; the 500-date mean rests on the assumption that the absent hour had zero rentals, which the sources do not state.
Evidence: hour.csv, workingday=1 and hr=17; day.csv, workingday=1. Confidence: medium (which denominator "should" be used is a judgement; both figures are certain).

## Case documentation-and-weather

**50e252e0-68ac-4ac1-a4c6-7b3863e53fde**: The first hourly row has temp 0.24. Under the Readme's rule (divided by 41) that is 9.84 °C; under the metadata's min-max rule (t_min = -8, t_max = 39) it is -8 + 0.24 x 47 = 3.28 °C. The two disagree by 6.56 °C.
Evidence: hour.csv, instant=1, temp; Readme.txt, field temp; publisher_metadata.json, data.variables[name=temp].description. Confidence: high.

**76e8dde8-8a64-45b2-aa67-27a887be01d0**: 81%: both the Readme and the metadata say hum is divided by 100, so 0.81 x 100 = 81% relative humidity.
Evidence: hour.csv, instant=1, hum; Readme.txt, field hum; publisher_metadata.json, variables[name=hum]. Confidence: high.

**a19321b2-0f6a-427a-99cd-83f2b4da5554**: The Readme says season "1:springer, 2:summer, 3:fall, 4:winter", while the publisher metadata says "1:winter, 2:spring, 3:summer, 4:fall"; the codes are the same and only the labels differ. In the data, code 1 runs from about 21 December to 20 March, which fits the metadata's "winter".
Evidence: Readme.txt, field season; publisher_metadata.json, data.variables[name=season].description; day.csv, season and dteday. Confidence: medium (the data-based reconciliation is an inference).

**d28c224c-5098-4b3d-9107-6f960522aa9e**: The last hourly row (2012-12-31 hr 23) has windspeed 0.1343, and 0.1343 x 67 = 8.9981 (9.00). No: neither the Readme nor the metadata (units null) states a physical unit, so metres per second is not established.
Evidence: hour.csv, instant=17379, windspeed; Readme.txt, field windspeed; publisher_metadata.json, variables[name=windspeed].units. Confidence: high.
