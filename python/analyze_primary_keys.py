
import pandas as pd
from pathlib import Path


# ==========================================
# STEP 1.4.1
# PRIMARY KEY UNIQUENESS ANALYSIS
# ==========================================

PROJECT_ROOT = Path("C:/Financial_Analytics_Project")

DATA_PATH = (
    PROJECT_ROOT
    / "01_data/raw/maycee-retail-dataset/data"
)

REPORT_PATH = (
    PROJECT_ROOT
    / "reports/data_understanding"
)

REPORT_PATH.mkdir(parents=True, exist_ok=True)


# ==========================================
# 1. DEFINE CANDIDATE PRIMARY KEYS
# ==========================================

primary_keys = {

    "brands": "brand_id",

    "categories": "category_id",

    "customers": "customer_id",

    "date_dim": "date_id",

    "districts": "district_id",

    "items": "item_id",

    "products": "product_id",

    "promotions": "promotion_id",

    "regions": "region_id",

    "returns": "return_id",

    "stores": "store_id",

    "suppliers": "supplier_id",

    "transactions": "transaction_id"
}


# ==========================================
# 2. PREPARE REPORTS
# ==========================================

summary_reports = []
anomaly_reports = []


print("\n======================================")
print("PRIMARY KEY UNIQUENESS ANALYSIS")
print("======================================")


# ==========================================
# 3. INSPECT EACH TABLE
# ==========================================

for table_name, key_column in primary_keys.items():

    print(f"\nInspecting table: {table_name}")

    table_path = DATA_PATH / table_name

    parquet_files = sorted(
        table_path.rglob("*.parquet")
    )

    if not parquet_files:

        print("WARNING: No Parquet files found.")
        continue

    # Load table
    dataframes = [

        pd.read_parquet(file)

        for file in parquet_files

    ]

    df = pd.concat(
        dataframes,
        ignore_index=True
    )

    # Check key column
    if key_column not in df.columns:

        print(f"ERROR: {key_column} not found.")

        continue

    key_series = df[key_column]

    total_rows = len(df)

    # --------------------------------------
    # 4. CHECK NULL PRIMARY KEYS
    # --------------------------------------

    null_mask = key_series.isna()

    null_count = int(null_mask.sum())

    # --------------------------------------
    # 5. CHECK DUPLICATE PRIMARY KEYS
    # --------------------------------------

    duplicate_mask = (
        key_series.notna()
        & key_series.duplicated(keep=False)
    )

    duplicate_rows = int(
        duplicate_mask.sum()
    )

    # Number of repeated occurrences
    # after keeping the first occurrence

    duplicate_occurrences = int(
        key_series.dropna().duplicated(
            keep="first"
        ).sum()
    )

    # Number of distinct duplicated key values

    key_counts = key_series.dropna().value_counts()

    duplicate_groups = int(
        (key_counts > 1).sum()
    )

    # --------------------------------------
    # 6. CHECK UNIQUENESS
    # --------------------------------------

    unique_values = int(
        key_series.nunique(dropna=True)
    )

    is_unique = (
        null_count == 0
        and duplicate_groups == 0
    )

    # --------------------------------------
    # 7. CALCULATE RATES
    # --------------------------------------

    null_rate = (
        null_count / total_rows * 100
        if total_rows > 0 else 0
    )

    duplicate_rate = (
        duplicate_rows / total_rows * 100
        if total_rows > 0 else 0
    )

    # --------------------------------------
    # 8. STORE SUMMARY
    # --------------------------------------

    summary_reports.append({

        "table_name": table_name,

        "candidate_primary_key": key_column,

        "total_rows": total_rows,

        "unique_key_values": unique_values,

        "null_key_count": null_count,

        "null_key_rate_pct": round(
            null_rate, 2
        ),

        "duplicate_key_occurrences": (
            duplicate_occurrences
        ),

        "rows_in_duplicate_groups": (
            duplicate_rows
        ),

        "duplicate_key_groups": (
            duplicate_groups
        ),

        "duplicate_key_rate_pct": round(
            duplicate_rate, 2
        ),

        "is_unique_and_non_null": is_unique
    })

    # --------------------------------------
    # 9. EXPORT ANOMALOUS RECORDS
    # --------------------------------------

    if null_count > 0 or duplicate_rows > 0:

        problem_mask = (
            null_mask | duplicate_mask
        )

        problem_records = df.loc[
            problem_mask
        ].copy()

        problem_records["source_table"] = table_name

        problem_records["key_column"] = key_column

        problem_records["issue_type"] = [
            "Missing Primary Key" if is_null
            else "Duplicate Primary Key"
            for is_null in null_mask.loc[
                problem_mask
            ]
        ]

        anomaly_reports.append(
            problem_records
        )

    # --------------------------------------
    # 10. DISPLAY RESULTS
    # --------------------------------------

    print("Primary key:", key_column)

    print("Total rows:", total_rows)

    print("Unique key values:", unique_values)

    print("NULL keys:", null_count)

    print("Duplicate key occurrences:",
          duplicate_occurrences)

    print("Duplicate key groups:",
          duplicate_groups)

    print("Rows in duplicate groups:",
          duplicate_rows)

    print("Is unique and non-null:", is_unique)


# ==========================================
# 11. EXPORT SUMMARY
# ==========================================

summary_df = pd.DataFrame(summary_reports)

summary_file = (
    REPORT_PATH
    / "primary_key_validation.csv"
)

summary_df.to_csv(
    summary_file,
    index=False,
    encoding="utf-8-sig"
)


# ==========================================
# 12. EXPORT ANOMALIES
# ==========================================

anomalies_file = (
    REPORT_PATH
    / "primary_key_anomalies.csv"
)

if anomaly_reports:

    anomalies_df = pd.concat(
        anomaly_reports,
        ignore_index=True
    )

    anomalies_df.to_csv(
        anomalies_file,
        index=False,
        encoding="utf-8-sig"
    )

else:

    pd.DataFrame().to_csv(
        anomalies_file,
        index=False,
        encoding="utf-8-sig"
    )


# ==========================================
# 13. FINAL SUMMARY
# ==========================================

print("\n======================================")
print("FINAL PRIMARY KEY VALIDATION")
print("======================================")

print("Tables inspected:", len(summary_df))

print(
    "Valid candidate keys:",
    int(summary_df[
        "is_unique_and_non_null"
    ].sum())
)

print(
    "Invalid candidate keys:",
    int((~summary_df[
        "is_unique_and_non_null"
    ]).sum())
)

print("\nSummary report:")
print(summary_file)

print("\nAnomaly report:")
print(anomalies_file)

print("\nAnalysis completed successfully.")
