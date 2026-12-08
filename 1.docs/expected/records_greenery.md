# records_greenery (Mairie de Toulouse, Plan 100 000 arbres): expected answers

Evidence ids: records.csv = SRC_6eef62cb8980, records.json = SRC_850384cadaf3, DatasetMetadata.json = SRC_82ce8e61c4e0, SourceGuide.txt = SRC_1a80f3e7097f.

## 1340f4ba-e1a9-4847-97b4-ed0e52e4db50
Starting from the published 2025 cumulative net of 114,201, adding 12,000 plantings and subtracting 350 removals gives 125,851 net trees, which passes the 125,000 benchmark by 851. The added figures are hypothetical, not observations.
Evidence: records.csv, annee=2025, solde_net_cumule. Confidence: high.

## 16ec7355-7068-46bb-9800-d824a862313a
Across 2020-2025, gross plantings total 116,823 and removals total 2,622, so the net addition is 114,201. That equals the 2025 cumulative net. Gross planting is not the net gain.
Evidence: records.csv, annee 2020-2025, plantes_annuel and abattus_annuel; annee=2025, solde_net_cumule. Confidence: high.

## 1f444700-349c-444f-8cc1-b5b3579dab55
Use the latest cumulative entry, 114,201 (2025 solde_net_cumule). The cumulative column is a running stock since 2020, so adding its entries (281,360) counts earlier years several times. The annual net entries do sum to 114,201.
Evidence: records.csv, annee=2025, solde_net_cumule; DatasetMetadata description; SourceGuide (flow vs stock). Confidence: high.

## 5bb6e3a7-2393-4da6-bcb0-0f28e9015506
The cumulative net rose from 43,893 (2023) to 114,201 (2025), an increase of 70,308. This equals the 2024 annual net (25,782) plus the 2025 annual net (44,526).
Evidence: records.csv annee=2023 and 2025 solde_net_cumule; annee=2024 and 2025 solde_net_annuel. Confidence: high.

## 7502cb43-2364-4b9b-93e7-a0709d9acf8a
The 2025 cumulative net of 114,201 is 114.2% of the 100,000 benchmark, 14,201 trees above it.
Evidence: records.csv, annee=2025, solde_net_cumule. Confidence: high.

## 9e697cb0-cace-4829-b87d-542a67a77dcf
In 2024, 25,966 trees were planted and 184 removed (stored as -184; the sign only marks removals), for a net addition of 25,782.
Evidence: records.csv, annee=2024, plantes_annuel, abattus_annuel and solde_net_annuel. Confidence: high.
