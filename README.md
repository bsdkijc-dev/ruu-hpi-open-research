# RUU HPI Open Legal Research & Data Ecosystem

An open, reproducible legal research, anonymization, and data governance infrastructure for Indonesia's **Rancangan Undang-Undang tentang Hukum Perdata Internasional (RUU HPI)**, developed under the **Indonesian Judicial College (JPAIS-IJC)** framework.

## Empirical Research Limitation

> RUU HPI saat ini belum memuat data kuantitatif perkara maupun statistik lintas negara secara terperinci. Tidak terdapat angka perkara atau pola sengketa HPI nasional yang dapat dipastikan dari bahan yang tersedia. Statistik dan tren empiris memerlukan penelitian tersendiri.

## Repository Layout (v1.1.0)

| Path | Contents |
|---|---|
| `data/dim_microissues/` | 76 structured DIM micro-issues (DIM 215–290) mapped to 15 PIL taxonomy categories (CSV, JSONL, taxonomy JSON) |
| `data/rogatori_2025/` | MA RI rogatory requests 2025: 61 countries, 883 requests, institutional aggregate (CSV, JSONL) |
| `data/pa_anonymized/` | Anonymized 6-PTA Religious Court foreign-element metadata, 2020–2025: **20,565 records, k ≥ 5 including nationality** (full CSV as `hpi_pa_anonymized_2020_2025.csv.gz` — gzip, readable directly with `pandas.read_csv` — plus a 100-row sample CSV) |
| `data/synthetic_benchmark/` | 45 clearly labelled synthetic PIL benchmark records (`synthetic=true`, `not_real_case=true`) |
| `data/research_gaps/`, `data/sources_manifest.csv` | Research gaps and the source register |
| `src/` | Pipeline (`run_pipeline.py`), v1.1.0 re-anonymization (`reanonymize_v1_1.py`), policy-brief and portal builders |
| `tests/` | `pytest` quality suite |
| `policy_brief/` | Executive Policy Brief `PB-HPI-2026-001` (PDF; research analysis, not an official MA RI position) |
| `kaggle_bundles/` | Ready-to-upload Kaggle bundles with `dataset-metadata.json` |
| `docs/` | GitHub Pages portal: https://bsdkijc-dev.github.io/ruu-hpi-open-research/ |
| `audit/` | Execution and re-anonymization audit logs |

Kaggle datasets (profile `judicialcollege`): `ruu-hpi-dim-microissues`, `ruu-hpi-rogatori-2025`, `ruu-hpi-pa-anonymized-2020-2025`, `ruu-hpi-synthetic-benchmark`.

### Pipeline order

1. `src/run_pipeline.py` — extraction and v1.0.0 anonymization from the restricted internal sources (not public).
2. `src/reanonymize_v1_1.py` — v1.1.0 k-anonymity with nationality as a quasi-identifier.
3. `pytest -v tests/test_pipeline_quality.py`.

## Verification & Quality Status

- Quality Assurance Suite: `pytest -v tests/test_pipeline_quality.py` (6/6 checks passing on v1.1.0).
- Zero-PII & Zero-Imputation Policy enforced across all public datasets.
- Version 1.1.0 fixes a k-anonymity gap found before publication (nationality was not treated as a quasi-identifier); see `PRIVACY_AND_ANONYMIZATION.md` and `CHANGELOG.md`.
- Parquet files are withdrawn in v1.1.0; CSV and JSONL are authoritative.

## License

CC BY 4.0 for data and documentation; MIT for code in `src/` and `tests/` (see `LICENSE`).

## Citation

Mustafa, C. (2026). *RUU HPI Open Legal Research, Data Anonymization & Open-Data Publication Ecosystem* (v1.1.0). Indonesian Judicial College (JPAIS-IJC). https://github.com/bsdkijc-dev/ruu-hpi-open-research
