# Changelog

## [1.1.0] - 2026-12-08
- **Privacy fix:** PA anonymized dataset re-anonymized with plaintiff/defendant nationality as quasi-identifiers. Foreign nationalities recoded to `Foreign`, 129 case types generalized, 119 records suppressed; all 20,565 remaining records have k >= 5 on the full quasi-identifier set (`src/reanonymize_v1_1.py`).
- Removed links to internal Google Sheets (including the raw file with direct identifiers) from all files; references now read `restricted://internal-source`.
- Parquet copies withdrawn from this release (CSV/JSONL are authoritative); they will return when regenerated from v1.1.0.
- Consolidated the 9 staged repositories into one repository (`ruu-hpi-open-research`) with the GitHub Pages portal in `docs/`; corrected the `rru-` prefix to `ruu-`.
- Tests updated: record count 20,565, k >= 5 including nationality, restricted internal source URLs.

## [1.0.0] - 2026-12-08
- Initial release of RUU HPI Open Research Ecosystem.
- Extracted 76 DIM micro-issues across 15 PIL taxonomy categories.
- Processed MA Rogatori 2025 institutional aggregate (61 countries, 883 requests).
- Anonymized 20,684 6-PTA Religious Court foreign-element records (k >= 5).
- Generated 45 clearly labeled synthetic HPI benchmark records.
- Staged 9 GitHub repositories, 4 Kaggle dataset bundles, GitHub Pages portal, and Executive Policy Brief PB-HPI-2026-001.
