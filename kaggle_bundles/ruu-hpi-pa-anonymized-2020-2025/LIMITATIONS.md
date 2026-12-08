# Research & Empirical Limitations

## Mandatory Research Statement

> RUU HPI saat ini belum memuat data kuantitatif perkara maupun statistik lintas negara secara terperinci. Tidak terdapat angka perkara atau pola sengketa HPI nasional yang dapat dipastikan dari bahan yang tersedia. Statistik dan tren empiris memerlukan penelitian tersendiri.

## Specific Dataset Boundaries

1. **No Nationwide Judicial Census**: The 20,565 anonymized Religious Court records (v1.1.0; drawn from 20,684 raw rows, 119 suppressed for k-anonymity) cover a 6-PTA regional administrative compilation (`PTA Surabaya`, `PTA Bandung`, `PTA Bali`, `PTA Mataram`, `PTA Makassar`, `PTA Kepulauan Riau`) for 2020–2025. They do **not** represent all Indonesian courts (including District Courts / Peradilan Umum) and cannot be extrapolated as national HPI litigation trends.
2. **Rogatory Data Scope**: `Data Rogatori 2025_update` (61 countries, 883 requests) measures formal cross-border service (`Panggilan`) and notice (`Pemberitahuan`) requests, not total substantive HPI disputes.
3. **DIM Corpus Coverage**: Local structured micro-issues cover 76 prompts (`DIM 215`–`DIM 290`). On 7 December 2026, Pansus DPR submitted 387 DIMs (262 body + 125 explanation) to the Government for deliberation starting January 2027; verbatim fraction positions for all 387 DIMs are not inferred where absent.
4. **Synthetic Isolation**: The 45 records in `synthetic_hpi_benchmark` are artificial scenarios (`synthetic=true`, `not_real_case=true`) for schema, RAG, and classification testing only.
