"""RUU HPI PA anonymized dataset v1.1.0: k-anonymity with nationality as a quasi-identifier.

Input : data/pa_anonymized/hpi_pa_anonymized_2020_2025.csv (v1.0.0 release)
Output: same path (v1.1.0), plus sample_100 and parquet.

v1.0.0 enforced k>=5 on (pta_region, decision_year, case_type, cross_border_element) only.
Plaintiff and defendant nationality are also quasi-identifiers: with them, 226 records sat in
groups of 1-4. This script:
  1. recodes every specific foreign nationality to 'Foreign' (global recoding);
  2. generalizes case_type to 'Other_Civil_Generalized' for records still in groups < 5;
  3. suppresses (removes) records still in groups < 5;
  4. recomputes qi_k_group_size and sets privacy_risk / anonymization_method / dataset_version.
"""
import json, sys
import pandas as pd

K = 5
QI = ["pta_region", "decision_year", "case_type", "cross_border_element",
      "plaintiff_nationality_group", "defendant_nationality_group"]
SRC = "data/pa_anonymized/hpi_pa_anonymized_2020_2025.csv"

def sizes(d):
    return d.groupby(QI)["record_id"].transform("size")

df = pd.read_csv(SRC)
n0 = len(df)
log = {"input_records": n0, "small_before": int((sizes(df) < K).sum())}

for c in ["plaintiff_nationality_group", "defendant_nationality_group"]:
    df[c] = df[c].where(df[c].isin(["Indonesia", "Generalized"]), "Foreign")
log["small_after_nationality_recode"] = int((sizes(df) < K).sum())

m = sizes(df) < K
df.loc[m, "case_type"] = "Other_Civil_Generalized"
log["case_type_generalized"] = int(m.sum())
log["small_after_case_type"] = int((sizes(df) < K).sum())

m = sizes(df) < K
log["suppressed_records"] = int(m.sum())
df = df[~m].copy()

df["qi_k_group_size"] = sizes(df)
assert df["qi_k_group_size"].min() >= K
df["privacy_risk"] = "LOW_K5_VERIFIED_INCL_NATIONALITY"
df["anonymization_method"] = "DIRECT_PII_REMOVAL_CASE_NO_STRIP_PTA_GENERALIZATION_NATIONALITY_RECODE_K5_SUPPRESSION"
df["dataset_version"] = "1.1.0"
df["limitations"] = ("6-PTA regional administrative compilation (2020-2025), NOT a nationwide census of Indonesian courts. "
                     "All direct PII, addresses, IDs and case numbers stripped; foreign nationalities recoded to 'Foreign'; "
                     f"k>=5 on {', '.join(QI)}; {log['suppressed_records']} records suppressed.")
log["output_records"] = len(df)
log["min_k"] = int(df["qi_k_group_size"].min())

df.to_csv(SRC, index=False)
try:
    df.to_parquet(SRC.replace(".csv", ".parquet"), index=False)
except ImportError:
    import os
    pq = SRC.replace(".csv", ".parquet")
    if os.path.exists(pq):
        os.remove(pq)  # never ship a stale v1.0.0 parquet next to the v1.1.0 CSV
    print("pyarrow not available: parquet not written")
df.sample(n=100, random_state=20261208).sort_values("record_id").to_csv(
    "data/pa_anonymized/hpi_pa_anonymized_sample_100.csv", index=False)
json.dump(log, open("audit/reanonymization_v1_1_log.json", "w"), indent=2)
print(json.dumps(log, indent=2))
