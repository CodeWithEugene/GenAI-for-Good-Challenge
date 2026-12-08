# vic_gtfs expected answers (review checklist, not read by the pipeline)

Evidence file names below stand for their Source_IDs. RG = ReadingGuide.txt.

## Case vehicle-rules-and-through-services

### 01f0de00-a6da-4738-9a38-2fbb02f35f88
No. Replacement trip 02-WER-R-73-T5_WD07-BW0001 (Werribee replacement bus, service T5+WD07, active Wed 4 Nov 2026) has bikes_allowed = 2, so bicycles are prohibited; its wheelchair_accessible = 1, meaning the vehicle can accommodate at least one wheelchair rider.
Evidence: trips.txt trip_id=02-WER-R-73-T5_WD07-BW0001 (bikes_allowed, wheelchair_accessible); RG reading conventions sentence 5.
Confidence: high.

### 1d545a2a-0164-4267-b383-c765415ae5b2
Yes. transfers.txt has a trip-specific transfer_type 4 (in-seat) record 02-ALM--73-T5-2212 -> 02-BEG--73-T5-3613 at stop 11214 Flinders Street; the incoming trip arrives at 15:40:00 and the onward trip departs at 15:44:00, so 240 s (4 minutes) separate them.
Evidence: transfers.txt from_trip_id/to_trip_id row; stop_times.txt trip 02-ALM--73-T5-2212 stop_sequence 14 arrival_time; trip 02-BEG--73-T5-3613 stop_sequence 1 departure_time; RG sentence 7.
Confidence: high.

### cba0c12d-9d72-4340-bbbb-0791999a7ef0
No. The selected record is a trip-specific type 4 in-seat continuation for that one trip pair, not a walking transfer, and a blank min_transfer_time is an empty field, not zero seconds (RG: empty numeric fields are not zero). Flinders Street has 988 separate transfer records, each scoped to its own trips.
Evidence: transfers.txt row for 02-ALM--73-T5-2212 -> 02-BEG--73-T5-3613; RG sentences 7 and 8.
Confidence: high.

### d223b33d-8094-4d71-b5e2-be018599dc4f
No. All 34 route records in routes.txt have route_type 400, including the 17 replacement-bus routes (route_short_name "Replacement Bus", route_id suffix -R), so all 17 would slip through; they must be separated by name/id, not route_type.
Evidence: routes.txt column route_type; replacement-bus rows.
Confidence: high.

## Case geometry-versus-network-access

### 0e42ae13-4308-4c6f-bac4-7bd52ffb0001
The absolute difference is |0 - (-3)| = 3 levels. It cannot be called a three-metre drop: level indices only order levels and do not measure height, and levels.txt has no height/elevation field.
Evidence: stops.txt vic:rail:FGS_EN1 level_id "Level 0", 10920 level_id "Level -3"; levels.txt columns; RG sentence 10.
Confidence: high.

### 983581ce-6200-466e-8b75-f9f80e440eec
Spencer St entrance vic:rail:SSS_sEN4 is the closest of Southern Cross's 13 entrance/exit records to platform 9 (stop 22188): 119.62 m (WGS84 ellipsoidal). The name "Spencer St" is shared by 7 entrances, so the stop_id is the unambiguous identifier.
Evidence: stops.txt stop_id=vic:rail:SSS_sEN4 and 22188 coordinates; RG study assumptions sentence 5.
Confidence: high (haversine cross-check gives 119.41 m, same ranking).

### a7b050e8-3e29-42ef-9cae-5211b91d5941
Collins St entrance vic:rail:SSS_cEN1 wins with 180 s (3 min): cEN1 -> cCN1 walkway 30 s -> cDP4 fare gate 24 s -> LI6 walkway 6 s -> 22188 lift 120 s. The straight-line closest entrance sEN4 needs 462 s step-free.
Evidence: pathways.txt the four pathway_ids; RG study assumptions.
Confidence: high.

### cdfaa432-cabe-4caa-b8ae-76bc16a9ef19
Within 100 m of stop 10920 there are 13 location records in total (including the centre), 5 of them stop/platform-coded (location_type blank), and these collapse to 1 station key, vic:rail:FGS.
Evidence: stops.txt coordinates of rows within 100 m of 10920; RG sentences on geodesic distances and location types.
Confidence: high (next record beyond the radius is about 485 m away, so the boundary is not sensitive).

## Case snapshot-and-record-identity

### 1af4836b-738a-4c81-86c7-59930c609c8d
stops.txt has 2,868 rows: 778 stop/platform-coded (all with blank location_type), 226 stations, 746 entrances/exits and 1,118 generic nodes. The row count is not a platform count: it mixes stations, entrances and pathway nodes, and even the 778 stop/platform rows include 224 replacement-bus stops (526 have numbered platform codes).
Evidence: stops.txt column location_type; RG sentence 4.
Confidence: high.

### 4e70ec57-1f46-4342-a8b6-aca5e515927c
agency.txt names Transport Victoria as the agency (manifest publisher: Department of Transport and Planning, Victoria / Transport Victoria); use the agency time zone Australia/Melbourne for stop times.
Evidence: agency.txt agency_name, agency_timezone; RG sentence 3.
Confidence: high.

### b6d99ebd-f8ad-4de6-b6ff-2bae433c1c64
shapes.txt has 1,037,143 coordinate records and 1,700 distinct shape IDs. They are not station locations: shape points describe vehicle alignments (paths trips follow); locations are in stops.txt.
Evidence: shapes.txt all rows / shape_id; RG sentence 9.
Confidence: high.

### bfeed801-877e-4950-bc4e-49009bb9be09
trips.txt has 36,042 trip IDs, but only 2,746 are active on Wednesday 4 November 2026 (services T5, T5+WD04_1, T5+WD07). The full-file count cannot stand in for one day because it pools every weekday pattern and service window.
Evidence: trips.txt trip_id; calendar.txt services active on 20261104; RG sentence 1.
Confidence: high.

## Case holidays-and-service-calendars

### 1ed6a738-af9b-45ed-a5cb-c6e21b222150
4 of the 2,746 trips active on 4 November 2026 prohibit bicycles (all Werribee replacement-bus trips). The whole table has 134 bike-prohibited records, but that pools all service windows and weekday patterns, not one day.
Evidence: trips.txt active services bikes_allowed=2; all rows bikes_allowed=2; RG sentences 1 and 5.
Confidence: high.

### 9d7d21f4-f480-4335-a3ec-4b48d26e390e
Boxing Day (Saturday 26 December 2026): 1,992 trip IDs are active after exceptions (service UI only, because calendar_dates removes T2_2 on 20261226). Using ordinary Saturday flags and ignoring exceptions gives 3,984 (T2_2 1,992 + UI 1,992).
Evidence: calendar_dates.txt T2_2 20261226 exception_type 2; trips.txt service_id UI.
Confidence: high.

### aa6b4cf0-c857-411d-8ec6-071038a94580
The latest end_date is 20261231. No: services run only on their flagged weekdays within their own windows, 17 service_ids end earlier, calendar_dates removes services on 21 dates, and only 16 of 34 routes have trips on services reaching 31 Dec (the 17 replacement-bus routes and the Flemington Racecourse line do not).
Evidence: calendar.txt end_date; calendar_dates.txt removals; trips.txt route/service.
Confidence: medium (the reference may stress a different "not every route" illustration).

### cee8c4bd-44aa-43ca-8532-9a12d44e760b
On Monday 28 December 2026, T5_2 is removed by calendar_dates (exception_type 2), so only service UY remains, giving 1,992 trips (versus 4,734 if treated as an ordinary Monday).
Evidence: calendar_dates.txt T5_2 20261228; trips.txt service_id UY.
Confidence: high.

## Case directed-pathways-and-costs (Bonbeach, platform 2 stop 11229, Station St vic:rail:BON_EN3)

### 235dcbfa-6b38-4c5e-9301-63433546329f
The final leg vic:rail:BON_LI2 -> 11229 is a lift (pathway_mode 5) with traversal_time 60 s, so the return EN3 -> BR1 (36 s) -> LI2 (66 s) -> platform is not walking-only.
Evidence: pathways.txt vic:rail:BON_LI2_11229_elevator_1.
Confidence: high.

### b2a95fd3-e76f-41e9-9eb8-552cc40eb3d6
One source link (vic:rail:PKM_EN2 -> vic:rail:PKM_EN3 walkway, bidirectional) has traversal_time 0, so the loader would remove 1 record. It should not: the study rule uses native traversal seconds including 0, and a recorded 0 is a model value, not proof of instantaneous physical travel.
Evidence: pathways.txt row with traversal_time 0; RG study assumptions sentences 3 and 4.
Confidence: medium (the reference might count directed links, 2).

### e0f35594-ee5d-485d-af88-bfa9d10ac27a
The correct directed step-free return EN3 -> platform 2 is 162 s, so the all-bidirectional 36 s understates it by 126 s.
Evidence: pathways.txt 11229_vic:rail:BON_EN3_walkway_0 (is_bidirectional 0) and the BR1/LI2 legs.
Confidence: high.

### f0432119-5362-4241-96e2-9e4f81caf9ba
No. Out (platform 2 -> Station St) is 36 s via a one-way walkway; back (Station St -> platform 2) is 162 s via BR1 and lift LI2, because pathways are directed.
Evidence: pathways.txt the four pathway_ids.
Confidence: high.

## Case inheritance-and-evidence-limits

### 3f802599-d758-4899-8a21-c2b185a11a3c
Do not label it inaccessible: vic:rail:BBN_LI1 (blank location_type, counted as stop/platform) is a child of vic:rail:BBN, so its blank wheelchair_boarding inherits the parent, and the parent Blackburn Railway Station says wheelchair_boarding = 1.
Evidence: stops.txt vic:rail:BBN_LI1 and vic:rail:BBN; RG sentence 6.
Confidence: high.

### 6b837e1a-d1a3-40d4-a8db-b4bdbcec7547
No. The station's 0 gives no information; the children carry explicit values: platforms 12263 and 12264 have wheelchair_boarding 2 (no wheelchair boarding) and replacement-bus stop 26194 has 1 (possible).
Evidence: stops.txt vic:rail:HEY, 12263, 12264, 26194; RG sentence 6.
Confidence: high.

### ac12f62b-444e-4c84-ac63-966014eed484
No. agency_fare_url is only a web link, not a fare amount or table, and the snapshot has no fare files (fare_attributes/fare_rules/fare products) or price columns.
Evidence: agency.txt agency_fare_url; supplied file list.
Confidence: high.

### ffb8fe3f-a83d-4243-bc17-19e06adb1ca9
No. It is a static schedule: stop_times.txt holds planned times only, there is no real-time or alerts data, and pathways.txt has no lift operating status; RG says model routes are not real-time guarantees.
Evidence: stop_times.txt arrival/departure columns; pathways.txt columns; RG study assumptions sentence 4.
Confidence: high.

## Case flagstaff-constrained-access (Williams St vic:rail:FGS_EN1, platform 1 stop 10920)

### 5affc88c-d748-4a5e-a23c-e02dbaf11868
No. La Trobe St (vic:rail:FGS_EN2) is marked wheelchair_boarding 1, but its only pathway is stairs to DP2, so the supplied graph has no route without stairs to platform 1 (an unrestricted route of 102 s uses stairs). We can conclude only that the model graph gives no step-free route; it does not prove the physical entrance inaccessible, and the flag and graph disagree.
Evidence: pathways.txt vic:rail:FGS_EN2_vic:rail:FGS_DP2_stairs_1; stops.txt FGS_EN2 wheelchair_boarding.
Confidence: high.

### 9609bdcb-3de5-43bc-ba0f-a52dd0d695e5
Removing lifts leaves no route from Williams St (FGS_EN1) to platform 1: the 330 s step-free route depends on lifts LII -> DP1 and CN1 -> 10920. That alone cannot establish the real station is closed; it is a property of the static model, not a real-time status.
Evidence: pathways.txt step-free route ids; RG study assumptions sentences 3 and 4.
Confidence: high.

### b97306eb-848e-4d28-8ead-6160374d8654
Step-free route 330 s + 30 s buffer = 360 s (6 min) budget; latest start at the Williams St entrance is 08:51:30.
Evidence: pathways.txt step-free route ids.
Confidence: high.

### efe36c44-78a2-492d-8182-da2d8b11fcf5
Unrestricted: 90 s (escalator 30 + fare gate 18 + stairs 42). Step-free: 330 s (walkway 66 + walkway 66 + lift 60 + fare gate 18 + lift 120).
Evidence: pathways.txt both route id sets.
Confidence: high.

## Case overnight-and-civil-time (trip 02-BEG--74-T2-3084, service day Sat 7 Nov 2026)

### 65c108a6-5076-4888-b8cb-e7a16890e87d
The destination row (stop 11214, arrival 27:49:00) is 03:49 AEDT on Sunday 8 November 2026, which is 16:49:00 UTC on Saturday 7 November 2026.
Evidence: stop_times.txt trip 02-BEG--74-T2-3084 stop_sequence 27; agency.txt agency_timezone.
Confidence: high.

### ace4ca34-a7a4-4f1c-bc5c-4ad26ee74876
27:49 on service day Saturday 7 November 2026 is Sunday 8 November 2026 at 03:49 local Melbourne time (AEDT).
Evidence: stop_times.txt arrival 27:49:00; RG sentences 2 and 3.
Confidence: high.

### eda74293-9623-40e7-96b5-631566291e4e
They should check service day Saturday 7 November 2026: the trip's service T2_1 (Saturday, 6-12 Nov) is active then; it is not active on Sunday 8 November. Times beyond 24:00 extend the service day on which the trip started.
Evidence: trips.txt service_id T2_1; calendar.txt T2_1; RG sentence 2.
Confidence: high.

### f592d5ac-d144-4de5-be9b-f897f9b74948
Trip 02-BEG--74-T2-3076 departs Belgrave at 23:42:00 and arrives Flinders Street at 24:51:00: 4,140 s end to end. Yes, the arrival is 00:51 on Sunday 8 November 2026, the following calendar date.
Evidence: stop_times.txt trip 02-BEG--74-T2-3076 stop_sequence 1 and 27.
Confidence: high.
