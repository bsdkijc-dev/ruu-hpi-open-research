# Canonical Data Dictionary (v1.0.0)

Core fields across the canonical RUU HPI datasets:
- `record_id` (string, unique): Stable identifier (`RUU-HPI-DIM-*`, `ROG-2025-*`, `HPI-PA-ANON-*`, `SYN-HPI-*`).
- `dataset_version` (string): Semantic version (`1.0.0`).
- `dataset_type` (enum): `legal_metadata` | `empirical_observed_aggregate` | `anonymized_derived` | `synthetic` | `research_gap`.
- `synthetic` (boolean): `true` strictly for synthetic records, `false` otherwise.
- `not_real_case` (boolean): `true` for synthetic records and non-case metadata.
- `source_title`, `source_url`, `source_institution`, `source_date`, `retrieval_date`, `verification_status`: Provenance metadata.
- `dim_number`, `article`, `paragraph`, `legal_issue_id`, `legal_issue_title`, `taxonomy_category`: Legislative micro-issue fields.
- `jurisdiction`, `court`, `decision_number`, `decision_date`, `cross_border_element`, `applicable_law`, `foreign_law_reference`: Case/legal fields (stripped/generalized in anonymized releases).
- `anonymization_method`, `privacy_risk`, `publication_eligibility`, `license`, `citation`, `review_status`, `limitations`, `notes`: Governance & quality fields.
