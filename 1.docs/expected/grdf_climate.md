# grdf_climate: expected answers (review checklist, not read by the pipeline)

Case 24511416 (10 questions). Climate = records.csv SRC_2c622d61f6e8 (dataset correction_climatique_grdf, GWh, GRDF-France columns *_grdf). Annual = records.csv SRC_d760112284e3 (dataset consommation-annuelle-de-gaz-par-region-et-code-naf, MWh). PDF = correction_climatique_definitions_v2_pdf.pdf (image-based, OCR).

## 17a24aeb-88ff-4a13-9570-eb4316b7021e
It does not make sense: P011 is defined as monthly/half-yearly-read customers with low consumption (under 4 MWh per year, mainly hot water or cooking), so 125 MWh in one month is about 31 times P011's whole annual level. Check the profile assignment (and the unit) first; the profile ratios are GRDF-France aggregates per profile (Feb 2024 P011 corrected/raw ratio 1.136), not a customer-specific factor.
- Evidence: PDF page 4 (Profils, P011 and P012/P013-P019); climate records.csv mois_annee=2024-02-01, ratio_consommation_corrigee_consommation_brute_profil_p011_grdf; PDF page 4 "indicateurs par profil ... GRDF-France uniquement".
- Confidence: medium (reference may phrase the first check differently, e.g. unit or annual-vs-monthly).

## 29422909-83f4-4887-9623-716219cde8dc
July 2026 (Définitive): corrected 5,442 GWh minus raw 5,386 GWh = 56 GWh, but the published correction is 55 GWh, a 1 GWh mismatch; the files do not explain it.
- Evidence: climate records.csv, mois_annee=2026-07-01, consommation_brute_grdf, consommation_corrigee_grdf, correction_climatique_grdf; PDF page 5 (correction = corrected - raw).
- Confidence: high.

## 377d1f5b-8dfb-4628-b237-c2182daa6d8e
Yes. From January 2024 the correction uses Météo-France's updated reference climate for 1991-2020 (until December 2023 it used a 1986-2015 reference temperature). Corrected figures before and after the switch rest on different reference climates, so part of a before/after change may come from the reference change.
- Evidence: PDF page 3 ("Remarque"); climate DatasetMetadata.json metas.default.description.
- Confidence: high.

## 720e41c9-ca3e-467d-995b-0e0fb77546a6
Île-de-France residential 2023: 24,748,592.78 MWh / 2,318,107 delivery points = 10,676.2 kWh per delivery point (10.68 MWh); it is per gas delivery point, not per resident.
- Evidence: annual records.csv, annee_consommation=2023, libelle_region_administrative=ILE-DE-FRANCE, libelle_grand_secteur_activite=Résidentiel.
- Confidence: high.

## 8d75f85c-6583-401a-b04f-20548606683f
No. With 2022 as baseline, Île-de-France residential total consumption fell 5.54% (26,200,821.77 to 24,748,592.78 MWh) while consumption per delivery point fell 3.98% (11,119.3 to 10,676.2 kWh), because delivery points also fell 1.62% (2,356,345 to 2,318,107).
- Evidence: annual records.csv, ILE-DE-FRANCE Résidentiel rows for 2022 and 2023.
- Confidence: high.

## aa54d895-d321-4366-9da7-fe6e2cd5253f
2024 climate-corrected total 232,846 GWh is 103.51% of the raw total 224,951 GWh (annual totals; the unweighted monthly-ratio mean would be 100.43%).
- Evidence: climate records.csv, annee=2024, consommation_brute_grdf and consommation_corrigee_grdf.
- Confidence: high.

## bacc0272-b174-4cc6-ad62-08abaa7fda46
January 2024: raw 40,429 GWh, climate-corrected 40,524 GWh; the published correction is +94 GWh, 0.23% of raw (corrected minus raw is 95 GWh, also 0.23%). Version Définitive corrigée.
- Evidence: climate records.csv, mois_annee=2024-01-01.
- Confidence: high.

## d3f45957-5a8b-4fbe-a92d-c04cee8629ac
February 2024 has the largest correction: +7,792 GWh (upward: corrected 35,785 GWh above raw 27,993 GWh).
- Evidence: climate records.csv, mois_annee=2024-02-01, correction_climatique_grdf.
- Confidence: high.

## e9cec25c-ae08-4198-a601-c4dfd9d7c4ac
2024 raw 224,951 GWh = 224.95 TWh; corrected 232,846 GWh = 232.85 TWh; difference 7,895 GWh (the published monthly corrections sum to 7,894 GWh because January 2024 is off by 1 GWh).
- Evidence: climate records.csv, annee=2024, consommation_brute_grdf, consommation_corrigee_grdf, correction_climatique_grdf.
- Confidence: medium (reference may quote 7,894 GWh from the correction column).

## ebc720ee-6186-4357-b812-a8ce8669b930
2023 residential: Île-de-France 10.68 MWh per delivery point (24,748,592.78 MWh / 2,318,107) versus Bretagne 7.73 MWh (3,911,369.02 MWh / 506,287); Île-de-France is 38.19% higher with Bretagne as baseline.
- Evidence: annual records.csv, annee_consommation=2023, Résidentiel rows for ILE-DE-FRANCE and BRETAGNE.
- Confidence: high.
