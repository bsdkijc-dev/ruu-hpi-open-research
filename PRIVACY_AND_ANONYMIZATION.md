# Privacy & Anonymization Protocol (Agent 06)

## Source Risk Assessment (`Data HPI 2020-2025_ALL_EDIT`)
The raw administrative compilation (20,684 rows across 86 Religious Court satkers) contains high-risk direct and quasi-identifiers:
- **Direct Identifiers**: Full names of plaintiffs/defendants, street addresses (RT/RW, Kelurahan, foreign residential addresses), passport numbers, Taiwan resident IDs, and phone numbers.
- **Quasi-Identifiers**: Exact `Nomor Perkara`, exact `Nama Satker`, `Tempat Lahir`, `Tahun`, and rare foreign nationalities.

## Applied Controls
1. **Direct PII Removal**: All names, addresses, birthplaces, passport/ID numbers, phone numbers, and raw `Nomor Perkara` are completely stripped and never written to output files.
2. **Geographic Generalization**: All 86 satkers are aggregated to their parent **PTA Region** (6 regions).
3. **Rare-Nationality Suppression**: Foreign nationalities with `< 10` occurrences across the corpus are generalized to `Foreign_Other_Suppressed`.
4. **k-Anonymity Enforcement (`k >= 5`)**: On quasi-identifiers `(pta_region, decision_year, case_type, cross_border_element)`, **215** records falling below `k = 5` are further generalized (`Other_Civil_Generalized`, `Generalized` nationality) and flagged `MEDIUM_GENERALIZED_K_LT_5`. The remaining **20,469** records satisfy `k >= 5` (`LOW_K5_VERIFIED`).
5. **No Published Mapping Table**: Non-reversible sequential IDs (`HPI-PA-ANON-00001`..`20684`) are assigned without publishing any linkage table. Gaps in the sequence correspond to suppressed records.

## Version 1.1.0 correction (8 Dec 2026)

A pre-publication review found that steps 3–4 above did not treat **plaintiff and defendant nationality** as quasi-identifiers, although both are published columns. With nationality included, 226 records sat in groups of 1–4 (for example, a single mixed-nationality divorce in one PTA region and year), and 131 of them were labelled `LOW_K5_VERIFIED`. Version 1.1.0 (`src/reanonymize_v1_1.py`) therefore:

6. **Recodes all specific foreign nationalities to `Foreign`** (global recoding), keeping `Indonesia` and `Generalized`.
7. **Generalizes `case_type` to `Other_Civil_Generalized`** for records still in groups smaller than 5 (129 records).
8. **Suppresses** the records still below k = 5 (119 records removed).
9. **Recomputes `qi_k_group_size`** on the full quasi-identifier set `(pta_region, decision_year, case_type, cross_border_element, plaintiff_nationality_group, defendant_nationality_group)`.

Result: **20,565 records, every one in a group of at least 5** (`privacy_risk = LOW_K5_VERIFIED_INCL_NATIONALITY`). The audit trail is in `audit/reanonymization_v1_1_log.json`, and `tests/test_pipeline_quality.py` checks k ≥ 5 on the full set.

Internal source spreadsheets (including the raw file containing direct identifiers) are referenced only as `restricted://internal-source`; their links are not published.
