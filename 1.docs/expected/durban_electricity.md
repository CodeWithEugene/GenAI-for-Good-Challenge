# durban_electricity: expected answers (24 Test questions, 8 cases)

Files: `electricity-use-ethekwini.xlsx` (Sheet1, rows 2-42 = 1978/1979 to 2018/2019; B max kVA, C kVA growth, D kWh sold, E sold growth, F kWh purchased, G purchased growth, H % loss, I power factor, J load factor, K customers; percent columns stored as fractions), `annual-free-basic-electricity-claims.xlsx` (Sheet1, B2:B11, 08/09 to 17/18), dictionary PDF page 1, `CatalogueRecord.json`, `SourceGuide.txt`.

## durban-accounts

**0281d61c-f50b-486a-af46-d9c7602461dd**: Customer accounts rose from 632,112 (2007/2008) to 777,143 (2018/2019), +22.94%. Energy sold fell from 11,163,191,491.69 kWh to 10,316,741,850.16 kWh, -7.58%.
Evidence: electricity-use-ethekwini.xlsx, Sheet1, cells K31 and K42; cells D31 and D42. Confidence: high.

**76163b71-e58f-4f82-9914-9d10989d2637**: 103,378 (FBE 17/18) / 768,064 accounts (2017/2018) = 13.46%. It is not a proven coverage rate: the numerator is an average-claims-per-year indicator, not a count of distinct eligible households; the denominator is all municipal customer accounts of every type, not indigent households under 150 kWh/month; the files have no count of eligible households.
Evidence: FBE workbook Sheet1 B11; electricity-use Sheet1 K41; CatalogueRecord.json resources[4].description. Confidence: high (13.46%); medium on which caveat the reference stresses.

**e626d735-baf0-448a-bad5-392285853893**: 10,316,741,850.16 kWh / 777,143 accounts = 13,275.22 kWh per customer account in 2018/2019. It should not be presented as average household use: the count covers all eThekwini customers (accounts of all user types, from large customers to informal communities), not households, and energy sold covers all of them.
Evidence: electricity-use Sheet1 D42 and K42; dictionary p1 'Number of customers'; CatalogueRecord.json notes. Confidence: high.

## durban-source-limits-and-rule

**046cefe8-3337-43de-a98e-2de3e9e7bdbb**: The catalogue says only indigent households consuming less than 150 kWh per month are eligible. On that consumption test alone 149 kWh passes (below 150) and exactly 150 kWh fails (not less than 150). Indigence is a separate condition, and this is a historical rule, not a current entitlement.
Evidence: CatalogueRecord.json resources[4].description. Confidence: high.

**f7150f4c-4be0-4fdd-9a80-3ed1371bf09e**: No. The supplied workbooks hold energy, demand, loss and customer counts, plus FBE claims, but no revenue, price or tariff field. One missing input is the 2018/2019 tariff (price per kWh by customer category). The catalogue lists a revenue workbook (electricity-customers-and-revenue.xlsx) and the 2018/2019 tariff booklet, but neither file is supplied.
Evidence: electricity-use Sheet1 A1:K1; CatalogueRecord.json resources[2] and resources[5]; SourceGuide.txt (catalogue resource is not necessarily a supplied file). Confidence: high.

## durban-coverage

**1d73f7b8-7e34-441a-9f9e-3045a48836d1**: No. The final record is labelled 2018/2019, a split-year period spanning parts of 2018 and 2019. No file states its start and end months, so neither "calendar year 2019" nor a January-to-December interval is supported. Keep the label 2018/2019.
Evidence: electricity-use Sheet1 A42; dictionary p1 (no Year entry); CatalogueRecord.json notes ("1978 - 2019"). Confidence: high.

**acd38301-3366-4e8a-974c-78664fe9ab11**: No. Cells I2 and J2 are empty (not reported), not stored zeros. The reported loss for 1978/1979 is 5.00% (H2 = 0.05), which matches the recomputed (purchased - sold) / purchased = 5.00%.
Evidence: electricity-use Sheet1 I2, J2, H2 (and D2, F2). Confidence: high.

**e107d082-c482-4299-b54b-fccd7273f6ba**: 41 populated period records, in rows 2-42. The first label is 1978/1979 and the last is 2018/2019. The sheet's used range runs to A1:P53, but rows 43-53 are empty.
Evidence: electricity-use Sheet1 A2 and A42. Confidence: high.

## durban-FBE-indicator

**285f7282-a4d8-498b-bc20-9cea80403f10**: From 96,541 (16/17) to 103,378 (17/18), an increase of 6,837 or 7.08%.
Evidence: FBE workbook Sheet1 B10 and B11. Confidence: high.

**2f0c8d1a-207d-4fe8-9e5d-9f2ac22471e2**: 10 records, labelled 08/09, 09/10, 10/11, 11/12, 12/13, 13/14, 14/15, 15/16, 16/17 and 17/18. The value column header "Average FBE claims per year" says it holds an annual average number of FBE claims, not a total or a household count.
Evidence: FBE workbook Sheet1 A2:B11 and B1. Confidence: high.

**34e9567c-d99a-4cda-9b6e-e248ff1ac401**: 15/16, with 125,304 average FBE claims per year.
Evidence: FBE workbook Sheet1 A9:B9. Confidence: high.

**605fad4c-9bcf-491d-90f4-204eea7804c1**: 64,385.72 (stored 64385.7222..., displayed as 64,386). That does not make it invalid: the column is an average of claims per year, so fractions are expected, and it is not a count of unique households in the first place.
Evidence: FBE workbook Sheet1 B4 (and header B1). Confidence: high.

## durban-retrospective-screen

**2fa84d08-411b-43e4-b4ef-73184ab2d52e**: Four periods qualify: 2014/2015 (7.70%, 724,477), 2015/2016 (10.71%, 734,005), 2016/2017 (7.58%, 743,331) and 2017/2018 (7.12%, 768,064). 2018/2019 is excluded at 6.48% loss, and 1998/1999 and 1999/2000 have loss above 7% but too few accounts.
Evidence: electricity-use Sheet1 H2:H42 and K2:K42. Confidence: high.

## durban-power-units

**30a08018-04e6-4e57-9d9f-077ae330da2c**: No. Maximum kVA is apparent power, so kVA x 8760 gives kVAh, not kWh, without a power factor. The load factor is an average of monthly ratios, each against its own billing-period peak, not an annual factor against the single annual maximum. For 2018/2019 the product, 11,376.48 million, overshoots reported purchases (11,031.57 GWh) by 3.13%. The load factor is also blank for 1978/1979.
Evidence: dictionary p1 'Maximum kVA' and 'Average monthly load factor (%)'; electricity-use Sheet1 B42, J42, D42, F42. Confidence: medium (any one sufficient limitation should score).

**505ad393-7830-46d5-ac76-5d9eb921eafd**: P = 1,708,346.72 kVA x 0.9898 = 1,690,921.58 kW (about 1,690.92 MW), a hypothetical estimate.
Evidence: electricity-use Sheet1 B42 and I42. Confidence: high.

## durban-energy-trends

**7fe12ae7-c3af-47b2-ba34-1cb522e66608**: No, they moved in opposite directions: sales fell 1.99% and purchases rose 1.32%. Reported loss went from 7.70% to 10.71%, +3.01 percentage points.
Evidence: electricity-use Sheet1 D38:D39 (E39), F38:F39 (G39), H38:H39. Confidence: high.

**8457add5-d359-438e-b95f-4ddbec5bcfcb**: Published loss is 5.00% (H33 = 0.05). The recomputed 100 x (11,495,870,884 - 10,924,656,709) / 11,495,870,884 = 4.97%. They differ by 0.03 percentage points; keep 5.00% as the source figure.
Evidence: electricity-use Sheet1 H33, F33, D33. Confidence: high.

**9c31aaef-bf3c-46e3-b77f-b9fd8b88ff36**: 2007/2008, with 11,163,191,491.69 kWh = 11,163.19 GWh.
Evidence: electricity-use Sheet1 D31. Confidence: high.

**ab945b47-cee4-4ce7-bcca-01441e27bf08**: 0.76%, from 10,238,624,410.00 kWh to 10,316,741,850.16 kWh. Cell E42 stores the fraction 0.00763, formula =(D42-D41)/D41.
Evidence: electricity-use Sheet1 E42 (D41, D42). Confidence: high.

**c667a09c-d10d-4801-a2e3-090bb9ede5ae**: Pooled loss is (55,408,328,035.81 - 51,016,779,201.63) / 55,408,328,035.81 = 7.93%. The simple average of 7.70, 10.71, 7.58, 7.12 and 6.48 is 7.92%, so the pooled figure is about 0.01 percentage points higher (7.9258% vs 7.9173%).
Evidence: electricity-use Sheet1 F38:F42, D38:D42, H38:H42. Confidence: high.

**d808f079-7d42-4e95-ba5e-810bbf1ee935**: 11,031,571,314.33 - 10,316,741,850.16 = 714,829,464.17 kWh = 714.83 GWh, which is 6.48% of purchases (matches published H42 = 6.48%).
Evidence: electricity-use Sheet1 F42, D42, H42. Confidence: high.

## durban-peak-and-growth

**c57af44e-18cd-4844-9038-d12e8f0d59b7**: 4.23% is published (C2 = 0.0423). It cannot be reconstructed: 1978/1979 is the first record, and the workbook has no earlier peak value.
Evidence: electricity-use Sheet1 C2, A2. Confidence: high.

**deb66739-7394-48be-8abe-3f1b1c262f55**: No. Maximum kVA went from 1,585,122 (1996/1997) to 1,585,060 (1997/1998), a fall of 62 kVA (-0.0039%). The published 0 (C21) is a rounded figure, not an exact zero change.
Evidence: electricity-use Sheet1 B20, B21, C21. Confidence: high.

**f6c07c4f-204b-498f-864b-52a584c1dd63**: 2008/2009, with 1,897,005 kVA (about 1,897 MVA). That is a peak apparent-power value, not energy, whereas energy sold is in kWh.
Evidence: electricity-use Sheet1 B32; dictionary p1 'Maximum kVA'. Confidence: high.
