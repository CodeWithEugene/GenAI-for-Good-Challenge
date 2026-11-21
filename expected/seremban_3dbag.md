# seremban_3dbag: expected answers (review checklist, not read by the pipeline)

## Case ac7e3c34 (Port Dickson -> Terminal One -> Nilai Sentral, 8-min transfer)

### 0070918e-a309-4412-a57c-5ca340733f06
No. The N30A (trip R1705027_T3) reaches Terminal One (T1_T1R) at 08:54 and the N50 (R1705007_T7) leaves T1_T10 at 09:00, a 6-minute gap, below the 8-minute minimum transfer. From that arrival the next valid onward bus is the 09:30 N52, which reaches Nilai Sentral at 10:15.
Evidence: seremban_b.zip stop_times.txt trip_id=R1705027_T3; seremban_a.zip stop_times.txt trip_id=R1705007_T7.
Confidence: high.

### 129e782e-be8c-4a6a-91e7-232f69932a7a
Earliest arrival is 09:45. Take the 07:30 N30B from Terminal Port Dickson (TPD_PD), arriving Terminal One at 08:27, then the 09:00 N50 from T1_T10, arriving Nilai Sentral (NS_NS512) at 09:45. The 08:30 N50 and N52 leave only 3 minutes after the 08:27 arrival, so they break the 8-minute rule.
Evidence: seremban_b.zip stop_times.txt trip_id=R1705041_T2; seremban_a.zip stop_times.txt trip_id=R1705007_T7.
Confidence: high.

## Case e25b75d6 (solar screen)

### 0658934a-d449-4c6f-a13a-42811b3ec7ea
With 4 distinct buildings each counted once, the LoD 2.2 roof faces with tilt 15–50° and azimuth 90–180° total 107.63 m²: 4562 face 17 is 44.74 m², 4563 face 24 is 26.15 m² and 4567 face 15 is 36.74 m². 4561 fails because its tilt is 50.48°. Panel area is 107.63 × 55% = 59.20 m², which at 200 Wp/m² gives 11.84 kWp.
Evidence: 3dbag_page_a.json features[0]/[1] LoD 2.2 RoofSurface semantics; 3dbag_page_b.json features[2].
Confidence: medium. The reference may have computed area differently (for example triangulated versus Newell area), but the faces are planar enough that the difference should be under 0.01 m².

### 080a2f5a-7089-4a17-830c-0b077d7654cb
No. The packet gives roof geometry, tilt and azimuth plus a hypothetical 11.84 kWp nameplate. It has no irradiance, specific yield (kWh/kWp per year), shading or loss data, so it cannot produce an annual kWh figure. kWp is a peak rating, not annual energy.
Evidence: SourceGuide.md introductory paragraph ("explicitly hypothetical planning assumptions"); 3dbag pages LoD 2.2 roof semantics.
Confidence: high.

## Case da77136c (GTFS feed questions)

### 121f2e2d-e6b2-4545-acda-2237faf3691c
The 2,389 rows (966 in A + 1,423 in B) hold 2,265 distinct stop_ids, because 124 stop_ids appear in both archives with identical attributes. That is not a count of physical stops: many ids are directional or bay variants with the same name and point (only 1,336 distinct coordinate pairs), and parent_station is empty, so the feed does not group them into physical stops.
Evidence: seremban_a.zip stops.txt; seremban_b.zip stops.txt.
Confidence: medium. The reference's "physical" caveat may cite a different figure, such as distinct names (884) or coordinates.

### 1922f8cc-1712-4f2d-b74d-3e1d5ca54b8b
Take the 08:30 departure. The N50 (from T1_T10) and the N52 (from T1_T1) both leave at 08:30 and reach Nilai Sentral at 09:15, so they tie. The 08:00 N50 has already left by 08:10.
Evidence: seremban_a.zip stop_times.txt trip_id=R1705007_T6 and R1705016_T3.
Confidence: high.

### 35bf771d-aa1c-4454-8370-ca4f34dd067e
No. Operator A (MYBUS KR TRAVEL) has 11 route_ids. B (MYBUS GOPI TRAVEL) adds 11 more with no overlap, for 22 in total. SourceGuide says Seremban uses two separate operators/endpoints.
Evidence: routes.txt in both zips; SourceGuide.md Seremban paragraph.
Confidence: high.

### 524c7138-8db1-4a99-9267-a3c34deff6c4
6 departures: 07:05, 07:25, 07:45, 08:05, 08:25 and 08:45. These are N57 direction 0 from NS_NS toward KLIA2, on 3 Nov 2026.
Evidence: seremban_a.zip stop_times.txt trip_id R1705003_T8 to R1705003_T13, stop NS_NS.
Confidence: high.

### 99786b9c-586f-4219-b7c1-658988f021e9
No. Neither archive has wheelchair_accessible in trips.txt or wheelchair_boarding in stops.txt, so accessibility is unknown: it is neither confirmed nor ruled out.
Evidence: trips.txt and stops.txt headers in both zips.
Confidence: high.

### be6ebdd8-6ead-40ef-a2de-415c6f01b082
The cost cannot be determined: neither archive contains fare_attributes.txt, fare_rules.txt or any other fare file. That does not mean the trip is free. Fare files are optional in GTFS, so the feed is simply silent on price.
Evidence: member lists of seremban_a.zip and seremban_b.zip.
Confidence: high.

### ecf3cf0d-7121-41b7-a3eb-dde09d78a388
No. calendar.txt (service Bas.my) has all seven day flags set to 1, but start_date = end_date = 20261103, so service is defined only for Tuesday 3 Nov 2026. Tomorrow (4 Nov) is outside that range and has no calendar_dates.txt either. The feeds are historical snapshots.
Evidence: calendar.txt in both zips; SourceGuide.md Seremban paragraph.
Confidence: high.

### fbb9044e-eacf-45b8-b467-931f7df885af
The first departure is the N57 at 04:45 from Nilai Sentral (NS_NS), arriving at KLIA2 at 05:05. The last is the N57 at 23:25, arriving at 23:45. There are 57 trips toward KLIA2 that day.
Evidence: seremban_a.zip stop_times.txt trip_id=R1705003_T1 and R1705003_T57.
Confidence: high.

## Case 3633bca5 (focus building 0503100000004563)

### 129b49fc-d320-4d8a-b08c-860d597cd936
The LoD 1.2 closed solid is 675.0 m³ and the LoD 2.2 solid is 582.1 m³. LoD 2.2 is 92.9 m³ smaller, a 13.8% reduction relative to LoD 1.2.
Evidence: 3dbag_page_a.json features[1], BuildingPart 0503100000004563-0, LoD 1.2 and LoD 2.2 Solids.
Confidence: medium. My volumes come out about 0.1 m³ below the b3_volume fields (675.087 and 582.218), and 13.76% sits close to a rounding boundary.

### 62f14f1c-a218-4ad5-8fd2-356fc21de4e6
The top-down (projected) roof area is 69.1 m², against 85.1 m² of 3D roof surface. Using it would miss 16.1 m², which is 18.9% of the roof surface.
Evidence: 3dbag_page_a.json features[1] LoD 2.2 RoofSurface faces 21-24.
Confidence: medium. The reference may use a different denominator (relative to the projected area that would be 23.3%) or use the LoD 0 footprint (69.5 m²).

### adb69e30-5504-492f-a302-4a08df8a09df
The LoD 2.2 mesh has 85.1 m² of roof surface across 4 RoofSurface faces. That does not agree with the published b3_opp_dak_plat 0.3 + b3_opp_dak_schuin 90.54 = 90.84 m²: the mesh is 5.7 m² (6.3%) smaller.
Evidence: 3dbag_page_a.json features[1] LoD 2.2 roof faces; attributes b3_opp_dak_plat and b3_opp_dak_schuin.
Confidence: medium. The mismatch is real, but the reference's explanation of it is unknown.

### c885caff-f37f-4e74-9ae8-e54d6fe7294b
One LoD 2.2 closed solid (25 faces) gives 582.1 m³ from the decoded coordinates. The precomputed b3_volume_lod22 is 582.218 m³. The building appears on both pages with identical decoded geometry, so it is counted once.
Evidence: 3dbag_page_a.json features[1] BuildingPart LoD 2.2 Solid.
Confidence: medium. The value is 0.1 m³ below the attribute, which suggests a slightly different volume method in the reference.

## Case b73c4628 (3DBAG pages scope)

### 6c65faf4-e945-43fd-a168-074c8d017147
No. Page A (bbox 85000,446700,85100,446800) reports numberMatched 60 but holds 2 features. Page B (bbox 85000,446800,85100,446900) reports 58 but holds 3. Both pages have rel=next links, and SourceGuide says the files are partial extracts. Only 4 distinct buildings are present.
Evidence: numberMatched and links in both pages; SourceGuide.md 3DBAG paragraph.
Confidence: high.

### 812a8e8e-ff16-44fe-a8a8-072933dac94e
Neither. b3_h_nok is null and b3_n_nok = 0, meaning no ridge line was detected; that is missing information, not a zero height. The building still has 2 LoD 2.2 roof faces (99.0 m²) and roof height fields (b3_h_dak_70p 9.51 m and b3_h_dak_max 9.79 m NAP, with ground at -0.23 m). Keep the roof and use those values.
Evidence: 3dbag_page_b.json features[0] attributes; LoD 2.2 RoofSurface faces.
Confidence: medium. The reasoning is general because the packet has no attribute dictionary.

### ab52bffb-924d-4c5c-b78a-f3a4c88b2a15
4 distinct buildings: 4561, 4562, 4563 and 4567. The pages hold 5 features (2 + 3) because 4563 is on both. numberReturned says 3 and 6 (sum 9), and SourceGuide says page counters are not a substitute for inspecting the feature array.
Evidence: features, numberReturned and numberMatched in both pages; SourceGuide.md 3DBAG paragraph.
Confidence: high.

### fe1de9b3-8097-41f9-9c42-d796263f620e
It was not built in 2024: use oorspronkelijkbouwjaar 1928. The January 2024 date is tijdstipregistratie 2024-01-03T09:07:50Z, the registration of record version 2 (voorkomenidentificatie 2). That version has been valid since 2023-12-29 (begingeldigheid/documentdatum).
Evidence: 3dbag_page_a.json features[1] attributes.
Confidence: high.
