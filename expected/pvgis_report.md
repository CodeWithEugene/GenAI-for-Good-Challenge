# pvgis_report: expected answers (review checklist, not read by the pipeline)

Source: PVGIS_Status_Report_2024.pdf (SRC_bcf6d961527d). Page numbers are physical PDF pages; the printed label is two lower.

## Case release-and-coverage

### 0d64fd67-bf44-49c9-848c-d40a7b176930
SARAH-3: about 1,300 of about 166,536 hourly SID timestamps = 0.78% missing; SARAH-2: about 8,670 of 140,232 = 6.18% (worst-case regions, 19- and 16-year ranges). No: the ERA5LandPlus check found no NaN, but the report says NaN values were found in the original files of both SARAH versions (inherited from raw SARAH), so neither SARAH series can be called gap-free, even though the report judges the gaps not critical.
Evidence: p. 14 (printed 12), section 3.3, NaN sentences ("For SARAH-3 ...", "For SARAH-2 ...", "In short, no NaN values were found in the developed ERA5LandPlus dataset ...").
Confidence: high.

### 23c0498d-d5fd-438d-a182-75910d3f0cc9
PVGIS 5.3 was released on 22 September 2024, and its solar radiation and meteorological data run up to 2023 (coverage 2005 to 2023).
Evidence: p. 13 (printed 11), section 3.3 (release date, "up to the year 2023"); p. 23 (printed 21), conclusions ("coverage is now 2005 to 2023").
Confidence: high.

### 701a5247-54c4-49ad-9203-373c79467ea9
No. Table 2 marks the spatial resolution unchanged for both radiation datasets: satellite SARAH-2 to SARAH-3 stays at 5 km, and reanalysis ERA5 stays at 31 km (temporal resolution 1 h for both). What changed is the time frame (to 2023) and the new 25 km coastal sea zone. The 9 km ERA5-Land grid is for temperature and wind, not radiation.
Evidence: p. 15 (printed 13), Table 2, rows Solar radiation (satellite) and Solar radiation (reanalysis).
Confidence: high.

### a93c1a07-9f7d-4c61-b4e3-1c68420b953e
No. The report says the outdated NSRDB dataset has been removed (Table 2 lists "NREL NSRDB removed" for 5.3), and that the JRC-ERA-Interim and NSRDB datasets have been taken offline. A newer NSRDB might be considered in the future, but it is not supplied now.
Evidence: p. 14 (printed 12), section 3.3; p. 15 (printed 13), Table 2, satellite row; p. 9 (printed 7), section 2.2.
Confidence: high.

### c14dc2ce-17ad-44b0-94ef-83719e204a98
For both SARAH and ERA5, the old range 2005-2020 covers 16 calendar years and the new range 2005-2023 covers 19. The new range is 3 years longer, which is 18.75% of the old range.
Evidence: p. 15 (printed 13), Table 2, rows Solar radiation (satellite) and (reanalysis), time frames. The 19- and 16-year counts match the NaN section on p. 14.
Confidence: high.

### d400e19a-95e2-4bb3-9b56-f1ab53b17d94
Only the 10 km site falls inside the stated extension: PVGIS 5.3 data availability now reaches 25 km outside the coastline, so 30 km is outside it. That is a statement about coverage only. The report gives no offshore accuracy figures, so it does not promise good data at either site.
Evidence: p. 13 (printed 11), section 3.3 ("cover 25 km outside the coastline"); p. 14 (printed 12), section 3.3 (floating PV, 25 km of coastal waters).
Confidence: high.

### f10ceec8-2d9d-4c8d-84d6-2a6d7d9da65b
No. The report says PVGIS 5.2.1 and 5.3 (the default) are both available online, and users can still use PVGIS 5.2. It is PVGIS 5.1 that was decommissioned: access to it was removed from both the GUI and the API after 5.3 was introduced.
Evidence: p. 13 (printed 11), section 3.3 ("Currently, both PVGIS 5.2.1 and 5.3 (default) are available online, and PVGIS 5.1 is decommissioned"); p. 9 (printed 7), section 2.2.
Confidence: high.

## Case service-reporting

### 241eb132-9788-4a3c-b0a4-0e608bed67b1
The fall from 69% to 54% is -15 percentage points, a relative change of (54 - 69) / 69 = -21.74%. This is the share of PVGIS web traffic (visitors/queries) coming from European IP addresses (Figure 6), not the share of European citizens using solar.
Evidence: p. 12 (printed 10), section 3.1 ("now down to 54%, compared to 69% last year"); Figure 6 caption; footnote 2 on p. 11 (unique-visitor definition).
Confidence: high.

### 380ee610-ae9b-49f3-85ad-a47ccfc21860
No. Footnote 2 defines unique visitors as all views from the same IP address per day, including spiders, and the report itself calls that definition debatable. So 7.4 million is not a count of distinct people. The conclusions also give a different figure (6 million unique visitors).
Evidence: p. 11 (printed 9), section 3.1 and footnote 2; p. 23 (printed 21), conclusions.
Confidence: high.

### 44e888ea-b127-45f0-809c-af4a7f9ef4e1
Using section 3.1: requests (hits) went from 1 billion to 819 million, -18.10%; unique visitors went from 6 million to 7.4 million, +23.33%. They moved in opposite directions.
Evidence: p. 11 (printed 9), section 3.1, first two sentences.
Confidence: high.

### 4a234914-4be4-4e6b-b32d-800b117c82e1
The API row has 33 of the 194 reported emails, about 17.01%. No: it is a share of mailbox emails, not of service users. Only a fraction of the 2024 emails were sorted by subject (19 still sit in Inbox, pending allocation), and the mailbox count is tiny next to millions of visitors.
Evidence: p. 13 (printed 11), Table 1, rows API, Inbox and Total, column 2024; section 3.2 ("only a fraction of the emails were sorted by subject").
Confidence: high.

### 6dce37d5-973b-45be-be55-2d7c79508b27
Not necessarily a contradiction: 11.4 x 12 = 136.8 TB, which rounds to 137 TB, and 137 / 12 = 11.42, which is shown as 11.4, so the gap is rounding. The graph is not a sound basis for a growth claim, because the report says the measurement method varied over the period and the graph only gives a broad idea, not conclusions about change over time.
Evidence: p. 12 (printed 10), section 3.1 (Figure 5 caveat sentence and the 11.4 TB / 137 TB sentence).
Confidence: high.

### eccb78f2-a4c8-4dba-b1bb-2f7c9c84fe83
Section 3.1 gives 819 million hits and 7.4 million unique visitors. The conclusions give 963 million hits and 6 million unique visitors "up to December 2024". The PDF does not settle which pair is correct, because it never reconciles them. The abstract ("more than 7.4 million users and over 800 million hits") is closer to section 3.1, and the conclusions' 6 million equals the 2023 visitor figure.
Evidence: p. 11 (printed 9), section 3.1; p. 23 (printed 21), section 6; p. 5 (printed 3), abstract.
Confidence: medium. The reference may or may not mention the abstract; the core "not settled" verdict is solid.

## Case roof-and-modelling

### 350ff8f9-fcf5-442f-aed9-6e1bc555ec80
No. The recalibration found that updated coefficients give a mean absolute bias error below 1% "in almost all cases" for modern crystalline-silicon modules, compared with over 3.5% under the current coefficients. That is a module power-modelling result, not a per-roof guarantee, and thin-film modules still need more data. The coefficients had not yet been rolled in: the study was under journal review, and the online model would be updated only once it is published.
Evidence: p. 18 (printed 16), section 4.2.
Confidence: high.

### 8b1ec48a-4683-4133-a2f2-8bf94bae743f
No. The default horizon uses a 90 m DEM (SRTM) and only accounts for shadows from nearby hills or mountains. To include surrounding buildings, the user must enter that horizon data manually for each case. Incorporating buildings into the default horizon profiles is still a development project.
Evidence: p. 18 (printed 16), section 4.3; p. 5 (printed 3), abstract.
Confidence: high.

### fd1d8d3c-851e-4ed2-8450-144f1d0ccf25
No. The July 2024 date is when the ICTB approved the modernisation project, and the release of PVGIS 6 is only a goal for mid-2025. The working web-API runs on a development server, which is not the same as a launched public service.
Evidence: p. 20 (printed 18), section 5; p. 23 (printed 21), conclusions ("web-API running on a development server", "goal is to release ... mid-2025").
Confidence: high.
