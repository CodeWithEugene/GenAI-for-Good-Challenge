# dft_bus: expected answers (review checklist, not read by the pipeline)

Sources: eleven DfT annual bus statistics ODS workbooks (bus01, bus02_mi, bus02_km, bus03, bus04i, bus04ii, bus05i, bus05ii, bus06, bus08, bus08_policy), dft-bus-quality.html, SourceGuide.txt. Convention (Context and SourceGuide): compute from the displayed cell text, not the stored decimals; percentages to 2 dp. All three questions are Train, and the retrieval reproduces each reference number.

## Case 8feaba73-4936-5395-a535-4c8ccf259169

**0840316b-4488-43bb-9a16-de9ffa445d7c**: No. In BUS04aii, the English metropolitan and non-metropolitan cells for the year ending March 2022 (C26, D26) show [z], which the sheet's shorthand line defines as "not applicable". That is not a measured zero. Notes, note 4 says operating revenue for England cannot be split into metropolitan and non-metropolitan areas for the years ending March 2021 and 2022, so neither group can be given a share, zero or otherwise. England's total for that year is 6,266 (£m, constant prices).
Evidence: bus04ii.ods, sheet BUS04aii, row 3 and cells C26:D26; bus04ii.ods, Notes, note 4. Confidence: high.

**2e0fb2b9-99d3-4f21-bf7a-a56489ce351a**: London's bus passenger journeys in the year ending March 2025 were 82.85% of the year ending March 2019 total (1,821 / 2,198 million). England outside London was at 87.60% (1,851 / 2,113 million), so England outside London is closer to its 2019 level.
Evidence: bus01.ods, sheet BUS01a, cells H23, H29, T23, T29. Confidence: high.

**41108499-f2b9-45d4-922b-4ad00a9216e3**: The displayed totals for England in the year ending March 2025 (22.3 billion passenger-km and 3,672 million journeys) give about 6.07 km per passenger journey. The passenger distance is built from the 2024 calendar-year National Travel Survey average stage length (journeys multiplied by average stage length), not from trip lengths measured for every bus journey.
Evidence: bus03.ods, sheet BUS03a_km, cell E29; bus01.ods, sheet BUS01a, cell P29; bus03.ods, Notes, note 1. Confidence: high.
