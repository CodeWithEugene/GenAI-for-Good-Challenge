# netex_stations: expected answers

Five one-question cases. Edition 20261102 unless comparing editions.

## 11d58094-1c11-4694-b74e-08de597ed8b4: passenger-station CSV vs newer XML StopPlaces
**Answer:** No. Matching passenger-stations.csv `Id_Gare` to the GUID inside each StopPlace id (`FR:<code>:LMO:<GUID>:LOC`) in NeTEx_20261102.xml gives 2,792 shared GUIDs, 0 only in the CSV and 8 only in the XML (2,792 CSV rows vs 2,800 StopPlaces), so 8 occur on one side only. The shared GUIDs match one-to-one, but the CSV is a subset, not a complete copy. The XML-only stations are Digne les Bains, Saléchan - Siradan, Luchon, Fondettes, Loures - Barbazan, Monaco - Monte-Carlo, Pont-de-Claix-L'Étoile and Marignac - Saint-Béat.
**Evidence:** passenger-stations.csv, column Id_Gare (rows 2-2793); NeTEx_20261102.xml, StopPlace ids.
**Confidence:** high. Cross-checked with a shell join; a naive split on `;` gives wrong numbers because 11 rows have quoted multi-value fields such as `"87001479;87271494"`.

## 15328645-571a-404d-8048-fc1eff92d17a: Magenta "ASC.PMR 1013 ASA5" marked active
**Answer:** No. The XML `status="active"` is carried by all 2,543 equipment items in the edition, so it marks an inventoried item, not a working state. equipment-status.csv gives this lift (id 003f7009-a023-452e-9eb2-5d8067b93abb, Voies 52 et 54 / terrasse médiane) the state KO, which status-metadata.json defines as "non fonctionnel" (not working). Do not recommend it. The metadata also says the state is updated hourly and is not contractual.
**Evidence:** NeTEx_20261102.xml, LiftEquipment id=003f7009-... (line 190345); equipment-status.csv, line 1083, Etat de fonctionnement = KO; status-metadata.json, metas.default.description.
**Confidence:** high.

## 1dc0217e-65ca-463e-8274-3f8a4417e15e: equipment ids added and removed between editions
**Answer:** Between NeTEx_20261018 (2,537 equipment ids) and NeTEx_20261102 (2,543), 7 ids were added (all lifts: 2 at Strasbourg, 2 at Herrlisheim, 2 at Saint-Agne, 1 at Rémilly) and 1 disappeared (escalator "Esc mec - Définitivement arrêté" at Marseille Saint-Charles), so the net change is +6 and the gross turnover is 8. Ids that enter the file are inventory additions; the XML has no installation date, so +6 is not a count of new installations.
**Evidence:** NeTEx_20261018.xml and NeTEx_20261102.xml, Lift/Escalator/TravelatorEquipment @id.
**Confidence:** high. Cross-checked with a grep and comm diff (7 and 1).

## 201d819f-40ab-4733-a725-23279afe68d2: Magenta step-free route to each quay
**Answer:** No, we cannot promise one. WheelchairAccess=true (with StepFreeAccess=true, MobilityImpairedAccess=partial) is a station-level flag. Two of Magenta's 5 lifts are KO in equipment-status.csv: ASC.PMR 1014 ASA6 (Voies 51 et 53 / terrasse médiane) and ASC.PMR 1013 ASA5 (Voies 52 et 54 / terrasse médiane). All 4 quays (Voie 51-54) carry the StopPlace centroid as their coordinates ("Les coordonnées du quai sont ceux de la gare"), and the XML has no path links, so geometry cannot show which lift serves which quay.
**Evidence:** NeTEx_20261102.xml, StopPlace FR:75110:LMO:b1fb9e27-...:LOC AccessibilityAssessment (line 189548) and its Quay elements; equipment-status.csv lines 2211 and 1083 (KO).
**Confidence:** medium. The verdict is clear, but the reference may stress a different reason: KO lifts versus quay coordinates equal to the station centroid. Both are given.

## 1c02e517-afb6-4790-8cd9-56792cd47f0e: Massiac - Blesle holiday Saturday
**Answer:** No. On a normal Saturday it is open 06:35-18:50, which is 12 h 15 min (735 min, 12.25 h). On a public-holiday Saturday it is open 10:40-21:55, which is 11 h 15 min (675 min, 11.25 h). It closes 3 h 05 min later but opens 4 h 05 min later, so the holiday opening is 60 minutes (1.00 h) shorter.
**Evidence:** station-hours.csv, line 3666 (UIC 0087734871, Samedi), columns Horaire en jour normal and Horaire en jour férié.
**Confidence:** high.
