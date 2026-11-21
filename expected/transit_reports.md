# transit_reports: expected answers (review checklist, not read by the pipeline)

Papers: kenya = Macharia et al. 2021; accra = Amegah et al. 2023; burgos = Elorduy et al. 2025. Page numbers are physical PDF pages.

## Kenya, case 48c86e06

- **076e61fe**: Wajir is lower on both measures. Total transport-asset ownership (Table 1) is Wajir 10.7% vs Garissa 14.5%. The scenario 7 (pragmatic) 1-hour access share (Table 3) is Wajir 24.21% [21.47–27.23] vs Garissa 35.35% [30.32–37.52]. Ownership is not an access measure. Evidence: kenya.pdf p.8 Table 1; p.14 Table 3. Confidence: high.
- **470ed480**: Only Wajir qualifies, with an upper bound of 27.23% (below 30%). Garissa's upper bound is 37.52% and Mandera's is 45.67%. Evidence: p.14 Table 3 S7; p.10 (±20% sensitivity bounds). Confidence: high.
- **63004a12**: Order by share outside 1 hour (100 − Table 3 S7): Wajir 75.79%, then Garissa 64.65%, then Mandera 59.28%. Evidence: p.14 Table 3. Confidence: high.
- **748e2730**: Wajir S7: 75.79% outside 1 hour, with a range of 72.77–78.53% (100 minus 27.23 and 21.47). The range comes from varying travel speeds by ±20%; it is not a 95% confidence interval. Evidence: p.14 Table 3 and its footnote; p.10 Modelling travel time. Confidence: high.
- **d05d2011**: Samburu, Mandera and West Pokot join the 8 vehicle-only counties (Marsabit, Tana River, Turkana, Isiolo, Garissa, Wajir, Lamu, Kitui), giving 11 in total. Evidence: p.12 Results. Confidence: high.

## Kenya, case 0230134a

- **36603af3**: 270.4 − 87.4 = 183.0 minutes shorter, which is 67.68% of the walking-only time. Evidence: p.12 Results. Confidence: high.
- **3d73a427**: 41.6 million (87.4%, range 84.4–89.2) are within 1 hour; 3.2 million (6.7%) are beyond 2 hours. The two groups are not complementary: about 5.9% (≈2.8 million of 47.6 million) fall in the 1–2 hour band. The paper puts "over 6 million (12.6%)" beyond 1 hour. Evidence: p.12 Results; p.16 Discussion; p.3. Confidence: high.
- **e9d24cbb**: Scenario 7 is walking, then motorcycle, then vehicle. The traveller walks where there is no road or motorcycle path, takes a motorcycle to the nearest higher-class road, then a vehicle to town. Evidence: p.10 Travel scenarios. Confidence: high.

## Kenya, case 022ce3aa

- **5c65005b**: No. The study is a 1 km raster travel-time model to the nearest urban centre and covers physical access only. It has no pavement, street-side or step-free data. Evidence: p.10 (1 km resolution); p.17–18 Limitations. Confidence: high (the reasoning is partly by absence).
- **70257725**: No, they were not both measured in 2019. Electricity connectivity (7.1.1) uses 2019 data; under-five mortality (3.2.1) uses 2014 data. Under-five mortality is the non-significant correlation (p = 0.0834). Evidence: p.11 Table 2; p.13 Results. Confidence: high.
- **83d428f2**: The text prints 79 (29%), but 79/307 = 25.73%. 29% of 307 would be about 89 centres. The paper leaves this inconsistency unresolved. Evidence: p.12 Results; p.1 Abstract (307). Confidence: high.
- **8902580b**: No. The paper models physical access only. Good physical access does not guarantee affordability or economic and social access. The nearest centre may also be bypassed or lack the needed services. Evidence: p.18 and p.17 Limitations. Confidence: high.

## Accra, case 6da27d4d

- **0f0bc4fc**: 921 + 907 = 1,828, so 86 gender responses are unaccounted for (the Missing row has no count). The printed 50.4% matches 921/1,828 = 50.38%; 921/1,914 would be 48.12%. Evidence: accra.pdf p.7 Table 2. Confidence: high.
- **79b9a1c9**: Interviews took place in January 2022. The latest NDVI image is dated 2020-08-13 (Landsat 8). 2023 is only the publication year (23 June 2023). Evidence: p.4; p.5; p.1. Confidence: high.
- **7c4fff15**: No. 6.92 is the adjusted odds ratio (95% CI 3.13–15.26), not a probability ratio. The crude OR is 5.91 (2.83–12.35). The model adjusts for district population density, district income level and neighbourhood greenness, and is limited to the n = 600 heads who reported green space available. Evidence: p.12 Table 6 and footnote; p.9 text. Confidence: high.
- **e14504f8**: NDVI = (0.42 − 0.18)/(0.42 + 0.18) = 0.400. The bands do not carry over: Landsat 7 uses band 4 (NIR) and band 3 (red). Evidence: p.5. Confidence: high.

## Accra, case 680ac4ff

- **11a6a660**: 3 users (5.3%) said their physical health improved and 54 (94.7%) said it had not, out of n = 57. Evidence: p.10 Table 4. Confidence: high.
- **18a9e136**: No exact count is possible. The minimum is 17 (<50 m: 13, plus 50–99 m: 4). The maximum is 27, adding the whole 100–199 m band (10), which straddles 150 m. Evidence: p.8 Table 3. Confidence: high.
- **839480ab**: 145 respondents, which fits a 150-person pilot with 5 places spare. That is 145/543 = 26.70% of non-users (non-users among those with green space available). Evidence: p.9 Table 3. Confidence: high.
- **93b6b84e**: 57/1,914 = 2.98% of all household heads. The 9.5% is 57/600, counting only heads who reported green space available in their community. Evidence: p.8 Table 3; p.6 text. Confidence: high.
- **de08df4b**: 37 of 57 = 64.91% (daily 8 + 1x/week 14 + 2–3x/week 13 + 4–5x/week 2). Evidence: p.8 Table 3. Confidence: high.

## Accra, case 0f39dd6d

- **65723dc8**: No, they measure different things. 83.8% (503/600) is heads with green space available who said the identified green spaces lost or are losing greenness (Table 3). 33.6% (643/1,914) is all heads who felt neighbourhood green spaces were depleting (Table 5). The questions and the denominators differ. Evidence: p.8 Table 3; p.11 Table 5; p.6 text. Confidence: high.
- **851c36d1**: No. The crude OR is 0.27 (0.18–0.41), clearly lower. The adjusted OR is 0.97 (0.63–1.50); its CI includes 1, so the effect disappears after adjustment. Evidence: p.14 Table 8. Confidence: high.
- **e8127164**: 406 households report green space at home, but the five type rows sum to 405, a gap of 1 that is not explained. The printed percentages match 405 (315/405 = 77.8%). Evidence: p.11 Table 5. Confidence: high.

## Burgos, case 7c94e265

- **39bbd4e0**: No. 68.91% met all critical requirements for *access to* the stop (CA) only. None of the 431 stops met all seven critical stop requirements (CS), and no stop fully met the non-critical requirements. Evidence: burgos.pdf p.9, p.10, p.16. Confidence: high.
- **4955ecfb**: 405 stops got the full checklist (431 − 26). The 26 unidentified stops were not dropped: line post and/or shelter presence was assessed and recorded as "No". Evidence: p.9 Results. Confidence: high.
- **4c061b01**: No. The authors say a shelter's presence (CS2) is not a legislative requirement, though a shelter that exists must meet specific requirements. In their own evaluation they nevertheless listed "Existence of bus shelter" as critical stop requirement CS.2 (34.11% of stops had one). Evidence: p.11; p.8 Table 3. Confidence: high.
- **a7e846be**: No. The fieldwork ran January–June 2022 (focus groups in January 2022); 2025 is the publication year (29 April 2025). The authors note infrastructure may have changed since. Evidence: p.6; p.17; p.1. Confidence: high.
- **de16b9dc**: 297 is the count (297/431 = 68.91%; 297/405 = 73.33%), and it is the only integer that fits both. The denominators are 431 and 405. Evidence: p.9. Confidence: high.

## Burgos, case 1cfaae85

- **54cc3f4c**: 12 critical requirements (5 CA access, 7 CS stop) and 11 non-critical (2 NCA access, 9 NCS stop), 23 in total. Evidence: p.7; p.8 Table 3. Confidence: high.
- **59c283d8**: No. NCS.7 prints "0.45 cm ... +/- 2 cm", where the tolerance exceeds the value; 0.45 m (45 cm) is plausible but never stated. It is a non-critical assessment item that was 98.71% met, not a construction specification, and the S1 checklist is not supplied. Evidence: p.8 Table 3; p.15. Confidence: medium (the conclusion relies on a unit inference).
- **d8a4bdae**: Pavement 1.60 m vs CA.4 (at least 1.50 m): pass. Crossing at 90 m vs CA.5 (less than 100 m): pass. Shelter entrance 0.85 m vs CS.3 (at least 0.90 m): fail. Evidence: p.8 Table 3; p.10. Confidence: high. (Table 3 labels CA.3 "Sidewalk wide enough", but the results describe CA3 as slope.)
- **ef3377fa**: No, the conditions differ. 94.32% of stops have flush manhole covers, grilles and gratings (NCA1). 38.2% of tree surrounds are uncovered or not flush (NCA2), roughly 61.8% compliant. Evidence: p.12. Confidence: high.

## Burgos, case bf457b93

- **568f28d2**: CS5 requires 2 horizontal contrasting stripes 5–10 cm wide, at 0.70–0.80 m and 1.40–1.70 m. The shelters have five bands narrower than required, so none comply. Evidence: p.8 Table 3; p.11; p.16. Confidence: high.
- **a9aa8b52**: Neither. Non-critical means people with *physical* disabilities can manage without the item, while the paper calls such items "important according to regulations". They were retained because they are essential for visually or hearing-impaired users, and no stop had Braille. Evidence: p.7; p.16; p.15. Confidence: high.
- **c27d5b4e**: 67 stops (15.55%) had information displays (NCS8). None had audible announcements (NCS9). Evidence: p.15. Confidence: high.
