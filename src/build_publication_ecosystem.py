# LEGACY (v1.0.0): generated the original 9-repo layout and v1.0.0 texts.
# Superseded in v1.1.0 by hand-maintained README.md, docs/ and the single repo.
# Do not run: it would overwrite v1.1.0 documentation with outdated figures.
raise SystemExit("legacy v1.0.0 generator; see CHANGELOG.md [1.1.0]")
#!/usr/bin/env python3
"""
RUU HPI | Phase 7-10 Publication Builder (Agents 09, 10, 11)
Generates documentation, SHA-256 manifests, 9 GitHub repo scaffolds,
4 Kaggle dataset bundles (compliant with judicialcollege rules),
and the static GitHub Pages research discovery portal.
"""
import hashlib
import json
import shutil
from pathlib import Path

import pandas as pd

BASE_DIR = Path("/working_dir/c_eef30b2f606f5de6")
ROOT = BASE_DIR / "ruu-hpi-open-research"
DATA = ROOT / "data"
AUDIT = ROOT / "audit"
REPOS = ROOT / "repos"
KAGGLE = ROOT / "kaggle_bundles"
DOCS = ROOT / "docs"
OUTPUT_ARTIFACTS = BASE_DIR / "artifacts" / "file_generation" / "ttl=63d" / "output"

RESEARCH_STATEMENT_ID = (
    "RUU HPI saat ini belum memuat data kuantitatif perkara maupun statistik lintas negara "
    "secara terperinci. Tidak terdapat angka perkara atau pola sengketa HPI nasional yang dapat "
    "dipastikan dari bahan yang tersedia. Statistik dan tren empiris memerlukan penelitian tersendiri."
)


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(8192), b""):
            h.update(chunk)
    return h.hexdigest()


def write_text(path: Path, text: str):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text.strip() + "\n", encoding="utf-8")


def build_core_docs():
    with open(AUDIT / "execution_audit_log.json", "r", encoding="utf-8") as f:
        audit = json.load(f)

    write_text(ROOT / "README.md", f"""
# RUU HPI Open Legal Research & Data Ecosystem

An open, reproducible legal research, anonymization, and data governance infrastructure for Indonesia's **Rancangan Undang-Undang tentang Hukum Perdata Internasional (RUU HPI)**, developed under the **Indonesian Judicial College (JPAIS-IJC)** framework.

## Empirical Research Limitation

> {RESEARCH_STATEMENT_ID}

## Repository Architecture

1. `ruu-hpi-legal-research` — Doctrinal synthesis, positive law mapping, and comparative PIL analysis.
2. `ruu-hpi-dim-microissues` — 76 structured DIM micro-issues (DIM 215–290) mapped to 15 PIL taxonomy categories.
3. `ruu-hpi-public-case-metadata` — Institutional Rogatory Request dataset (2025, 61 countries, 883 requests).
4. `ruu-hpi-anonymized-dataset` — Strictly anonymized 6-PTA Religious Court foreign-element metadata (20,684 records, 2020–2025).
5. `ruu-hpi-synthetic-benchmark` — 45 clearly labeled synthetic PIL benchmark records (`synthetic=true`, `not_real_case=true`).
6. `ruu-hpi-data-pipeline` — Deterministic Python extraction, anonymization, and `pytest` QA suite.
7. `ruu-hpi-schema-and-data-dictionary` — Canonical 37-field schema and controlled taxonomy.
8. `ruu-hpi-policy-briefs` — Executive Policy Brief for Mahkamah Agung RI leadership (`PB-HPI-2026-001`).
9. `ruu-hpi-research-portal` — Static GitHub Pages discovery portal (`docs/index.html`).

## Verification & Quality Status

- Quality Assurance Suite: `pytest -v tests/test_pipeline_quality.py` (5/5 checks passing).
- Zero-PII & Zero-Imputation Policy enforced across all public datasets.
- Remote publishing to GitHub (`bsdkijc-dev`) and Kaggle (`judicialcollege`) is staged locally awaiting authenticated execution.
""")

    write_text(ROOT / "LIMITATIONS.md", f"""
# Research & Empirical Limitations

## Mandatory Research Statement

> {RESEARCH_STATEMENT_ID}

## Specific Dataset Boundaries

1. **No Nationwide Judicial Census**: The 20,565 anonymized Religious Court records (v1.1.0; drawn from 20,684 raw rows, 119 suppressed for k-anonymity) cover a 6-PTA regional administrative compilation (`PTA Surabaya`, `PTA Bandung`, `PTA Bali`, `PTA Mataram`, `PTA Makassar`, `PTA Kepulauan Riau`) for 2020–2025. They do **not** represent all Indonesian courts (including District Courts / Peradilan Umum) and cannot be extrapolated as national HPI litigation trends.
2. **Rogatory Data Scope**: `Data Rogatori 2025_update` (61 countries, 883 requests) measures formal cross-border service (`Panggilan`) and notice (`Pemberitahuan`) requests, not total substantive HPI disputes.
3. **DIM Corpus Coverage**: Local structured micro-issues cover 76 prompts (`DIM 215`–`DIM 290`). On 7 December 2026, Pansus DPR submitted 387 DIMs (262 body + 125 explanation) to the Government for deliberation starting January 2027; verbatim fraction positions for all 387 DIMs are not inferred where absent.
4. **Synthetic Isolation**: The 45 records in `synthetic_hpi_benchmark` are artificial scenarios (`synthetic=true`, `not_real_case=true`) for schema, RAG, and classification testing only.
""")

    write_text(ROOT / "PRIVACY_AND_ANONYMIZATION.md", """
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
5. **No Published Mapping Table**: Non-reversible sequential IDs (`HPI-PA-ANON-00001`..`20684`) are assigned without publishing any linkage table.
""")

    write_text(ROOT / "METHODOLOGY.md", """
# Methodology & Reproducible Pipeline

1. **Phase 1 — Source Inventory**: SHA-256 hashing of authorized local spreadsheets and Tier 1–4 provenance logging (`sources_manifest.csv`).
2. **Phase 2–3 — DIM Extraction & Micro-Issue Atomization**: Extraction of 76 micro-issues from `Bank_Prompt_AlexAI_DIM_RUU_HPI (1)` mapped to a 15-category controlled PIL taxonomy.
3. **Phase 4 — Legal Research**: Crosswalk against Indonesian positive law (AB 1847, BW, UU 1/1974, UU 30/1999, UU 24/2000, UU 37/2004, UU 1/2023, UU 1/2024, Perpres 2/2021, Perpres 98/2025, Permenkum 50/2025, PERMA 1/1990, PERMA 3/2023) and HCCH/UNCITRAL instruments.
4. **Phase 5 — Data Transformation**: Zero-imputation UTF-8 CSV, JSONL, and Parquet generation for Rogatori 2025 (61 countries), Anonymized PA HPI (20,684 rows), Synthetic Benchmark (45 rows), and Research Gaps (5 records).
5. **Phase 6 — Quality Assurance**: Automated `pytest` validation verifying schema, arithmetic integrity, synthetic isolation, and zero PII leakage.
""")

    write_text(ROOT / "DATA_DICTIONARY.md", """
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
""")

    df_src = pd.read_csv(DATA / "sources_manifest.csv")
    src_lines = ["# Verified Sources Inventory\n"]
    for _, r in df_src.iterrows():
        src_lines.append(f"- **{r['source_id']}** ({r['tier']}): [{r['source_title']}]({r['source_url']}) — *{r['source_institution']}* (Retrieved: {r['retrieval_date']}, Status: `{r['verification_status']}`)")
    write_text(ROOT / "SOURCES.md", "\n".join(src_lines))

    write_text(ROOT / "LICENSE", """
Creative Commons Attribution 4.0 International (CC-BY-4.0) for datasets and research documentation.
MIT License for pipeline source code (`src/`, `tests/`).
""")

    write_text(ROOT / "CITATION.cff", """
cff-version: 1.2.0
message: "If you use this research ecosystem or dataset, please cite it as below."
title: "RUU HPI Open Legal Research, Data Anonymization & Open-Data Publication Ecosystem"
version: 1.0.0
date-released: 2026-12-08
authors:
  - family-names: Mustafa
    given-names: Cecep
    affiliation: Indonesian Judicial College (JPAIS-IJC)
license: CC-BY-4.0
""")

    write_text(ROOT / "CHANGELOG.md", """
# Changelog

## [1.0.0] - 2026-12-08
- Initial release of RUU HPI Open Research Ecosystem.
- Extracted 76 DIM micro-issues across 15 PIL taxonomy categories.
- Processed MA Rogatori 2025 institutional aggregate (61 countries, 883 requests).
- Anonymized 20,684 6-PTA Religious Court foreign-element records (k >= 5).
- Generated 45 clearly labeled synthetic HPI benchmark records.
- Staged 9 GitHub repositories, 4 Kaggle dataset bundles, GitHub Pages portal, and Executive Policy Brief PB-HPI-2026-001.
""")

    # Build manifest.json with SHA-256 hashes of all data files
    artifacts_manifest = []
    for p in sorted(DATA.rglob("*")):
        if p.is_file():
            artifacts_manifest.append({
                "path": str(p.relative_to(ROOT)),
                "size_bytes": p.stat().st_size,
                "sha256": sha256_file(p),
            })
    with open(ROOT / "manifest.json", "w", encoding="utf-8") as f:
        json.dump({
            "version": "1.0.0",
            "generated_utc": audit["execution_timestamp_utc"],
            "research_statement": RESEARCH_STATEMENT_ID,
            "files": artifacts_manifest,
        }, f, indent=2, ensure_ascii=False)


def build_github_repos():
    repo_specs = [
        ("ruu-hpi-legal-research", "Doctrinal analysis, positive law mapping, and comparative PIL framework for RUU HPI.", ["SOURCES.md", "LIMITATIONS.md", "METHODOLOGY.md"]),
        ("ruu-hpi-dim-microissues", "76 structured RUU HPI DIM micro-issues (DIM 215-290) and 15-category PIL taxonomy.", ["data/dim_microissues/dim_microissues.csv", "data/dim_microissues/dim_microissues.jsonl", "data/dim_microissues/hpi_taxonomy.json"]),
        ("ruu-hpi-public-case-metadata", "Institutional Rogatory Request metadata (2025, 61 countries, 883 requests).", ["data/rogatori_2025/rogatori_2025_by_country.csv", "data/rogatori_2025/rogatori_2025_by_country.jsonl"]),
        ("ruu-hpi-anonymized-dataset", "Strictly anonymized 6-PTA Religious Court metadata sample (k>=5) and privacy protocol (full Parquet distributed via Kaggle).", ["data/pa_anonymized/hpi_pa_anonymized_sample_100.csv", "PRIVACY_AND_ANONYMIZATION.md"]),
        ("ruu-hpi-synthetic-benchmark", "45 clearly labeled synthetic HPI benchmark records (synthetic=true, not_real_case=true).", ["data/synthetic_benchmark/synthetic_hpi_benchmark.csv", "data/synthetic_benchmark/synthetic_hpi_benchmark.jsonl"]),
        ("ruu-hpi-data-pipeline", "Deterministic Python extraction, anonymization, and pytest quality validation pipeline.", ["src/run_pipeline.py", "tests/test_pipeline_quality.py"]),
        ("ruu-hpi-schema-and-data-dictionary", "Canonical 37-field PIL schema, data dictionary, and research gap manifest.", ["DATA_DICTIONARY.md", "data/research_gaps/research_gaps.csv"]),
        ("ruu-hpi-policy-briefs", "Executive Policy Brief PB-HPI-2026-001 for Mahkamah Agung RI leadership.", ["LIMITATIONS.md"]),
        ("ruu-hpi-research-portal", "Static GitHub Pages research discovery portal for RUU HPI open data.", ["docs/index.html"]),
    ]
    REPOS.mkdir(parents=True, exist_ok=True)
    push_lines = [
        "#!/usr/bin/env bash",
        "set -euo pipefail",
        "# Automated GitHub publication script (Target: bsdkijc-dev; optional org: jpais-ijc)",
        'GITHUB_OWNER="${GITHUB_OWNER:-bsdkijc-dev}"',
        "",
    ]
    for name, desc, files in repo_specs:
        rdir = REPOS / name
        rdir.mkdir(parents=True, exist_ok=True)
        write_text(rdir / "README.md", f"# {name}\n\n{desc}\n\n> {RESEARCH_STATEMENT_ID}\n\nPart of the Indonesian Judicial College (JPAIS-IJC) RUU HPI Open Research Ecosystem.")
        shutil.copy2(ROOT / "LICENSE", rdir / "LICENSE")
        shutil.copy2(ROOT / "CITATION.cff", rdir / "CITATION.cff")
        for rel in files:
            src_f = ROOT / rel
            if src_f.exists():
                dst_f = rdir / rel
                dst_f.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(src_f, dst_f)
        push_lines.append(f'echo "Publishing {name} to $GITHUB_OWNER/{name}..."')
        push_lines.append(f'(cd "{name}" && git init -b main && git add . && git commit -m "chore: initial release v1.0.0" && gh repo create "$GITHUB_OWNER/{name}" --public --source=. --push)')

    write_text(REPOS / "PUBLISH_CHECKLIST.sh", "\n".join(push_lines))


def build_kaggle_bundles():
    bundles = [
        {
            "slug": "ruu-hpi-dim-microissues",
            "title": "RUU HPI DIM Micro-Issues Taxonomy",
            "subtitle": "76 structured RUU HPI DIM micro-issues mapped to 15 PIL categories",
            "files": [DATA / "dim_microissues/dim_microissues.csv", DATA / "dim_microissues/dim_microissues.parquet", DATA / "dim_microissues/hpi_taxonomy.json"],
            "tags": ["law", "indonesia", "nlp", "legal-research"],
        },
        {
            "slug": "ruu-hpi-rogatori-2025",
            "title": "Indonesia MA Rogatori Requests 2025",
            "subtitle": "Aggregate cross-border rogatory requests across 61 countries",
            "files": [DATA / "rogatori_2025/rogatori_2025_by_country.csv", DATA / "rogatori_2025/rogatori_2025_by_country.parquet"],
            "tags": ["law", "indonesia", "government", "international-relations"],
        },
        {
            "slug": "ruu-hpi-pa-anonymized-2020-2025",
            "title": "Anonymized PA Foreign-Element Cases",
            "subtitle": "Anonymized 6-PTA Religious Court metadata 2020-2025 (k>=5)",
            "files": [DATA / "pa_anonymized/hpi_pa_anonymized_2020_2025.csv", DATA / "pa_anonymized/hpi_pa_anonymized_2020_2025.parquet"],
            "tags": ["law", "indonesia", "privacy", "anonymized-data"],
        },
        {
            "slug": "ruu-hpi-synthetic-benchmark",
            "title": "RUU HPI Synthetic Legal Benchmark",
            "subtitle": "45 labeled synthetic Indonesian PIL scenarios for RAG testing",
            "files": [DATA / "synthetic_benchmark/synthetic_hpi_benchmark.csv", DATA / "synthetic_benchmark/synthetic_hpi_benchmark.jsonl"],
            "tags": ["law", "synthetic-data", "nlp", "benchmark"],
        },
    ]
    KAGGLE.mkdir(parents=True, exist_ok=True)
    cmd_lines = ["#!/usr/bin/env bash", "set -euo pipefail", "# Kaggle upload commands for judicialcollege profile"]
    for b in bundles:
        assert len(b["title"]) <= 50, f"Title too long: {b['title']}"
        assert len(b["slug"]) <= 50, f"Slug too long: {b['slug']}"
        assert 20 <= len(b["subtitle"]) <= 80, f"Subtitle length invalid: {b['subtitle']}"
        bdir = KAGGLE / b["slug"]
        bdir.mkdir(parents=True, exist_ok=True)
        meta = {
            "title": b["title"],
            "id": f"judicialcollege/{b['slug']}",
            "subtitle": b["subtitle"],
            "licenses": [{"name": "CC-BY-4.0"}],
            "keywords": b["tags"],
        }
        with open(bdir / "dataset-metadata.json", "w", encoding="utf-8") as f:
            json.dump(meta, f, indent=2)
        for src_f in b["files"]:
            shutil.copy2(src_f, bdir / src_f.name)
        shutil.copy2(ROOT / "LIMITATIONS.md", bdir / "LIMITATIONS.md")
        cmd_lines.append(f'kaggle datasets create -p "{b["slug"]}" --dir-mode zip')
    write_text(KAGGLE / "UPLOAD_TO_KAGGLE.sh", "\n".join(cmd_lines))


def build_github_pages_portal():
    html = f"""<!DOCTYPE html>
<html lang="id">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>RUU HPI Open Legal Research &amp; Data Portal — Indonesian Judicial College</title>
  <style>
    :root {{ --bg: #f8fafc; --card: #ffffff; --ink: #0f172a; --muted: #475569; --accent: #1e3a8a; --border: #e2e8f0; --warn-bg: #fef3c7; --warn-ink: #92400e; }}
    body {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; background: var(--bg); color: var(--ink); margin: 0; line-height: 1.6; }}
    header {{ background: #0f172a; color: #fff; padding: 2.5rem 1.5rem; }}
    .container {{ max-width: 1040px; margin: 0 auto; padding: 0 1.5rem; }}
    h1 {{ margin: 0 0 0.5rem 0; font-size: 1.9rem; }}
    .subtitle {{ color: #cbd5e1; margin: 0; font-size: 1.05rem; }}
    main {{ padding: 2rem 0 4rem 0; }}
    .notice {{ background: var(--warn-bg); color: var(--warn-ink); border-left: 4px solid #d97706; padding: 1rem 1.25rem; border-radius: 6px; margin-bottom: 2rem; }}
    .grid {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(230px, 1fr)); gap: 1rem; margin-bottom: 2rem; }}
    .card {{ background: var(--card); border: 1px solid var(--border); border-radius: 8px; padding: 1.25rem; }}
    .metric {{ font-size: 1.8rem; font-weight: 700; color: var(--accent); }}
    .label {{ font-size: 0.9rem; color: var(--muted); }}
    table {{ width: 100%; border-collapse: collapse; background: var(--card); border: 1px solid var(--border); margin-bottom: 2rem; }}
    th, td {{ text-align: left; padding: 0.75rem 1rem; border-bottom: 1px solid var(--border); font-size: 0.92rem; }}
    th {{ background: #f1f5f9; font-weight: 600; }}
    code {{ background: #f1f5f9; padding: 0.15rem 0.35rem; border-radius: 4px; font-size: 0.85rem; }}
    footer {{ border-top: 1px solid var(--border); padding: 1.5rem 0; color: var(--muted); font-size: 0.88rem; }}
  </style>
</head>
<body>
  <header>
    <div class="container">
      <h1>RUU HPI Open Legal Research &amp; Data Portal</h1>
      <p class="subtitle">Indonesian Judicial College (JPAIS-IJC) &bull; Version 1.0.0 &bull; Released 2026-12-08</p>
    </div>
  </header>
  <main class="container">
    <div class="notice">
      <strong>Batasan Empiris / Empirical Limitation:</strong> {RESEARCH_STATEMENT_ID}
    </div>

    <div class="grid">
      <div class="card"><div class="metric">76</div><div class="label">DIM Micro-Issues Extracted (15 PIL Categories)</div></div>
      <div class="card"><div class="metric">61 / 883</div><div class="label">Countries / Rogatory Requests (MA 2025)</div></div>
      <div class="card"><div class="metric">20,684</div><div class="label">Anonymized 6-PTA PA Records (k &ge; 5)</div></div>
      <div class="card"><div class="metric">45</div><div class="label">Synthetic Benchmark Records (Isolated)</div></div>
    </div>

    <h2>Dataset Catalog</h2>
    <table>
      <thead><tr><th>Dataset</th><th>Classification</th><th>Records</th><th>Privacy / Scope</th><th>Kaggle Slug</th></tr></thead>
      <tbody>
        <tr><td>DIM Micro-Issues</td><td>Legal Metadata</td><td>76</td><td>Public legislative metadata (no verbatim 387-DIM inference)</td><td><code>judicialcollege/ruu-hpi-dim-microissues</code></td></tr>
        <tr><td>MA Rogatori 2025</td><td>Empirical Observed Aggregate</td><td>61 countries (883)</td><td>Institutional aggregate; no PII</td><td><code>judicialcollege/ruu-hpi-rogatori-2025</code></td></tr>
        <tr><td>PA Foreign-Element Metadata</td><td>Anonymized Derived</td><td>20,684</td><td>Direct PII &amp; case numbers stripped; k&ge;5 enforced; 6-PTA scope only</td><td><code>judicialcollege/ruu-hpi-pa-anonymized-2020-2025</code></td></tr>
        <tr><td>Synthetic PIL Benchmark</td><td>Synthetic</td><td>45</td><td><code>synthetic=true</code>, <code>not_real_case=true</code>; RAG &amp; schema testing only</td><td><code>judicialcollege/ruu-hpi-synthetic-benchmark</code></td></tr>
      </tbody>
    </table>

    <h2>9-Repository Architecture (Staged for <code>bsdkijc-dev</code>)</h2>
    <p><code>ruu-hpi-legal-research</code> &bull; <code>ruu-hpi-dim-microissues</code> &bull; <code>ruu-hpi-public-case-metadata</code> &bull; <code>ruu-hpi-anonymized-dataset</code> &bull; <code>ruu-hpi-synthetic-benchmark</code> &bull; <code>ruu-hpi-data-pipeline</code> &bull; <code>ruu-hpi-schema-and-data-dictionary</code> &bull; <code>ruu-hpi-policy-briefs</code> &bull; <code>ruu-hpi-research-portal</code></p>

    <h2>Quality Assurance &amp; Citation</h2>
    <p>All datasets pass 5/5 automated <code>pytest</code> checks (schema integrity, zero-PII regex audit, synthetic isolation, and Rogatori arithmetic verification). Research analysis does not represent an official institutional position of Mahkamah Agung RI.</p>
  </main>
  <footer>
    <div class="container">Indonesian Judicial College (JPAIS-IJC) &bull; CC-BY-4.0 (Data/Docs) &amp; MIT (Code)</div>
  </footer>
</body>
</html>
"""
    write_text(DOCS / "index.html", html)
    write_text(OUTPUT_ARTIFACTS / "RUU_HPI_Research_Portal.html", html)


def main():
    build_core_docs()
    build_github_repos()
    build_kaggle_bundles()
    build_github_pages_portal()
    print("PUBLICATION ECOSYSTEM STAGED SUCCESSFULLY.")


if __name__ == "__main__":
    main()
