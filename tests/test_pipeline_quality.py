import json
import re
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"


def test_dim_microissues_schema_and_uniqueness():
    df = pd.read_csv(DATA / "dim_microissues/dim_microissues.csv")
    assert len(df) == 76
    assert df["record_id"].is_unique
    assert (df["dataset_type"] == "legal_metadata").all()
    assert (df["synthetic"] == False).all()
    assert df["source_url"].astype(str).str.match(r"^(https://|restricted://)").all()
    assert not df["source_url"].astype(str).str.contains("docs.google.com").any()


def test_rogatori_2025_integrity():
    df = pd.read_csv(DATA / "rogatori_2025/rogatori_2025_by_country.csv")
    assert len(df) == 61
    assert df["record_id"].is_unique
    assert (df["dataset_type"] == "empirical_observed_aggregate").all()
    pa_sum = df["pa_panggilan"].fillna(0) + df["pa_pemberitahuan"].fillna(0)
    pu_sum = df["pu_panggilan"].fillna(0) + df["pu_pemberitahuan"].fillna(0)
    assert (df["pa_total"].fillna(0) == pa_sum).all()
    assert (df["pu_total"].fillna(0) == pu_sum).all()
    assert (df["grand_total"].fillna(0) == df["pa_total"].fillna(0) + df["pu_total"].fillna(0)).all()
    assert int(df["grand_total"].sum()) == 883


def test_pa_anonymized_zero_pii_leakage():
    df = pd.read_csv(DATA / "pa_anonymized/hpi_pa_anonymized_2020_2025.csv.gz")
    assert len(df) == 20565
    assert df["record_id"].is_unique
    assert (df["dataset_type"] == "anonymized_derived").all()
    assert (df["synthetic"] == False).all()
    # Ensure no PII columns exist
    forbidden_cols = {"Nama", "Alamat", "Tempat Lahir", "Nomor Perkara", "Paspor"}
    assert not forbidden_cols.intersection(set(df.columns))
    # Regex scan on string columns for PII leakage
    pii_pattern = re.compile(r"(/Pdt\.G/|/Pdt\.P/|Paspor|RT\.\s*\d+|Jl\.\s+[A-Z]|\bBinti\b|\bBin\b)", re.IGNORECASE)
    for col in ["pta_region", "case_type", "plaintiff_nationality_group", "defendant_nationality_group"]:
        matches = df[col].astype(str).apply(lambda s: bool(pii_pattern.search(s)))
        assert not matches.any(), f"Potential PII pattern found in column {col}"


def test_pa_k_anonymity_including_nationality():
    df = pd.read_csv(DATA / "pa_anonymized/hpi_pa_anonymized_2020_2025.csv.gz")
    qi = ["pta_region", "decision_year", "case_type", "cross_border_element",
          "plaintiff_nationality_group", "defendant_nationality_group"]
    sizes = df.groupby(qi, dropna=False)["record_id"].transform("count")
    assert int(sizes.min()) >= 5
    assert (df["qi_k_group_size"] == sizes).all()
    allowed = {"Indonesia", "Foreign", "Generalized"}
    assert set(df["plaintiff_nationality_group"]) <= allowed
    assert set(df["defendant_nationality_group"]) <= allowed


def test_synthetic_benchmark_isolation():
    df = pd.read_csv(DATA / "synthetic_benchmark/synthetic_hpi_benchmark.csv")
    assert len(df) == 45
    assert df["record_id"].is_unique
    assert (df["dataset_type"] == "synthetic").all()
    assert (df["synthetic"] == True).all()
    assert (df["not_real_case"] == True).all()


def test_research_gaps_and_audit_log():
    df = pd.read_csv(DATA / "research_gaps/research_gaps.csv")
    assert len(df) == 5
    with open(ROOT / "audit/execution_audit_log.json", "r", encoding="utf-8") as f:
        log = json.load(f)
    assert "RUU HPI saat ini belum memuat data kuantitatif perkara" in log["research_statement"]
