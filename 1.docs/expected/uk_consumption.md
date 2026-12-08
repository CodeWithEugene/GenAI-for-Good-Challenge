# uk_consumption: expected answers (review checklist, not read by the pipeline)

Case 2d5687bc (12 questions). Values are XLSX stored cells; the ODS copy holds identical stored values (sheet names use underscores). EW = Consumption_headline_EW_2024.xlsx, SC = Consumption_headline_Scotland_2024.xlsx.

## 08a9074e-4b17-4919-a1a7-c10ee49fc3dd
No. Weighting the two published medians (Detached 13,771.1 kWh, 3,252,382 dwellings; Purpose built flat 5,703.8 kWh, 2,002,639 dwellings) gives 10,696.7 kWh, which is a weighted average of medians, not the median of the combined group; the exact median needs the dwelling-level distribution, which the headline tables do not publish. The tables only show the combined median lies between 5,703.8 and 13,771.1 kWh (the exact combined mean, 11,978.6 kWh, can be computed from counts x means).
- Evidence: EW, sheet Table_5, cells B27, I27, AB27, AI27; SourceGuide.txt line 5 (means, medians, counts are different quantities).
- Confidence: medium (reference may stress a different "something more", e.g. property-level data).

## 185c14fc-4d8b-452b-a630-dce2fe7729a7
For the 2024 England and Wales gas sample (18,942,019 dwellings) the mean is 11,191.4 kWh and the median 10,012.3 kWh; the mean is 11.78% above the median. The median is the better "typical" figure because the distribution is right-skewed.
- Evidence: EW, sheet Table_5, cells Y27, AL27 (same values in Table_1 U27, AF27).
- Confidence: high.

## 1d6a4082-81b1-4681-a180-6c133921a3b3
Detached mean 15,295.8 kWh versus purpose-built flat mean 6,591.3 kWh: detached used 8,704.6 kWh more on average, a ratio of 2.32.
- Evidence: EW, sheet Table_5, cells O27, V27.
- Confidence: high.

## 3127a6d0-73b5-4748-a1fe-54fabd44bba2
18,942,019 dwellings x 11,191.4 kWh mean = about 211.99 TWh, which is the consumption represented by the matched, filtered England and Wales 2024 gas sample only, not total domestic gas use.
- Evidence: EW, sheet Table_5, cells L27, Y27; Cover sheet A20-A21 (matched sample, 100-50,000 kWh filter).
- Confidence: medium (question does not name the geography; EW assumed. Scotland's sample would be 1,684,346 x 11,826.9 kWh = about 19.92 TWh; never count the ODS and XLSX copies twice).

## 45ef6630-1e6f-44e5-ac09-e047fff788e0
80 x 15,295.8 kWh + 120 x 6,591.3 kWh = 2,014,616.7 kWh; a 12% fall saves 241,754.0 kWh = 241.75 MWh, worth £16,922.78 at £0.07/kWh (energy charge only).
- Evidence: EW, sheet Table_5, cells O27, V27.
- Confidence: high.

## 5a6fdc12-8fa7-4a11-bd5d-f69cbeadfbb0
They are not calendar-year figures: gas year 2024 runs mid-May 2024 to mid-May 2025, and electricity year 2024 runs February 2024 to January 2025.
- Evidence: EW, sheet Cover sheet, cells A4 and A11.
- Confidence: high.

## 95a0bbc8-35d7-48f3-91d7-66bf3044bd78
No. The 201-250 m2 and Over 250 bands have been combined into "Over 200" since 2011 because of small sample sizes (Note 1), so the 2024 201-250 cells show [no data]; the Over 200 mean (23,589.8 kWh, 487,937 dwellings) covers every dwelling above 200 m2 and is not a 201-250 figure.
- Evidence: EW, sheet Table_1, cells R27 (201-250 [no data]), Q27 and F27 (Over 200); Notes, cell B4 (Note 1).
- Confidence: high.

## 9ee9edec-5d11-4273-be24-1beda194895a
The 2024 electricity sample (23,484,625) exceeds the gas sample (18,942,019) by 4,542,606 dwellings. That is not the number of homes without gas: both are matched, filtered samples (meter matching, consumption ranges 100-50,000 kWh gas and 100-25,000 kWh electricity, imputed and incomplete records excluded), not population counts.
- Evidence: EW, sheet Table_5, cell L27; Table_6, cell L27; Cover sheet A20-A21.
- Confidence: high.

## b8a01e53-6f3e-44ad-a93b-2a4d2cc118ac
Detached 2024 gas-sample means: Scotland 16,615.5 kWh, England and Wales 15,295.8 kWh; Scotland is 8.63% higher (1,319.6 kWh). The workbooks are separate and their property-type categories differ (EW has a separate Bungalow column; Scotland has Detached, Semi detached, Terraced only).
- Evidence: SC, sheet Table_3, cell K21; EW, sheet Table_5, cell O27.
- Confidence: high.

## bc6e84f3-a200-4941-ac1c-dbe9ed99f502
The 2024 gas-sample total is 18,942,019 dwellings (All dwellings). All houses (16,492,207) is the sum of Detached, Semi detached, End terrace, Mid terrace and Bungalow; All flats (2,449,812) is Converted flat + Purpose built flat; All houses + All flats = 18,942,019 (Unknown is [no data]). Adding every column including the subtotals double counts, giving 37,884,038.
- Evidence: EW, sheet Table_5, cells B27:L27 (G27 All houses, J27 All flats, L27 All dwellings).
- Confidence: high.

## d649ff0a-ec75-45ff-9289-47d00b2f7c4c
No. The publication says consumption values up to 2019 are rounded to the nearest 100 kWh (sample sizes to the nearest 10) and are unrounded from 2020 onwards, so 2019 figures (e.g. 13,300 kWh) carry no real decimal precision while 2024 values are stored unrounded (11,191.38... kWh, displayed 11,191).
- Evidence: EW, sheet Cover sheet, cells A25, A26; Table_5, cells Y22, Y27.
- Confidence: medium (Scotland's workbook changes earlier: rounded to 2017, unrounded from 2018; EW assumed as "the publication").

## ff20fcab-3ff6-460c-a58d-88f853131a59
Combining "50 or less" (1,709,135 dwellings, mean 6,235.3 kWh) and "51 - 100" (9,816,053 dwellings, mean 9,634.2 kWh) gives a count-weighted mean of 9,130.2 kWh for 11,525,188 homes.
- Evidence: EW, sheet Table_1, cells B27, C27, M27, N27.
- Confidence: high.
