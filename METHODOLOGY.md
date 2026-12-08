# Methodology & Reproducible Pipeline

1. **Phase 1 — Source Inventory**: SHA-256 hashing of authorized local spreadsheets and Tier 1–4 provenance logging (`sources_manifest.csv`).
2. **Phase 2–3 — DIM Extraction & Micro-Issue Atomization**: Extraction of 76 micro-issues from `Bank_Prompt_AlexAI_DIM_RUU_HPI (1)` mapped to a 15-category controlled PIL taxonomy.
3. **Phase 4 — Legal Research**: Crosswalk against Indonesian positive law (AB 1847, BW, UU 1/1974, UU 30/1999, UU 24/2000, UU 37/2004, UU 1/2023, UU 1/2024, Perpres 2/2021, Perpres 98/2025, Permenkum 50/2025, PERMA 1/1990, PERMA 3/2023) and HCCH/UNCITRAL instruments.
4. **Phase 5 — Data Transformation**: Zero-imputation UTF-8 CSV, JSONL (and Parquet in v1.0.0; withdrawn in v1.1.0) generation for Rogatori 2025 (61 countries), Anonymized PA HPI (20,684 rows), Synthetic Benchmark (45 rows), and Research Gaps (5 records).
5. **Phase 6 — Quality Assurance**: Automated `pytest` validation verifying schema, arithmetic integrity, synthetic isolation, and zero PII leakage.
