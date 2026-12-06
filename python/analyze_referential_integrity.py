
import pandas as pd
from pathlib import Path


# ==========================================
# STEP 1.5
# REFERENTIAL INTEGRITY ANALYSIS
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

ANOMALY_PATH = REPORT_PATH / "foreign_key_anomalies"

REPORT_PATH.mkdir(parents=True, exist_ok=True)
ANOMALY_PATH.mkdir(parents=True, exist_ok=True)


# ==========================================
# 1. DEFINE RELATIONSHIPS
# ==========================================

relationships = [

    ("transactions", "customer_id",
     "customers", "customer_id"),

    ("transactions", "store_id",
     "stores", "store_id"),

    ("transactions", "date_id",
     "date_dim", "date_id"),

    ("items", "transaction_id",
     "transactions", "transaction_id"),

    ("items", "product_id",
     "products", "product_id"),

    ("items", "promotion_id",
     "promotions", "promotion_id"),

    ("returns", "transaction_id",
     "transactions", "transaction_id"),

    ("returns", "item_id",
     "items", "item_id"),

    ("returns", "date_id",
     "date_dim", "date_id"),

    ("products", "category_id",
     "categories", "category_id"),

    ("products", "brand_id",
     "brands", "brand_id"),

    ("products", "supplier_id",
     "suppliers", "supplier_id"),

    ("stores", "district_id",
     "districts", "district_id"),

    ("districts", "region_id",
     "regions", "region_id"),

    ("categories", "parent_category_id",
     "categories", "category_id")
]


# ==========================================
# 2. LOAD TABLES
# ==========================================

table_cache = {}


def load_table(table_name):

    if table_name in table_cache:
        return table_cache[table_name]

    table_path = DATA_PATH / table_name

    parquet_files = sorted(
        table_path.rglob("*.parquet")
    )

    if not parquet_files:

        raise FileNotFoundError(
            f"No Parquet files found: {table_name}"
        )

    dataframes = [

        pd.read_parquet(file)

        for file in parquet_files

    ]

    df = pd.concat(
        dataframes,
        ignore_index=True
    )

    table_cache[table_name] = df

    return df


# ==========================================
# 3. PREPARE REPORTS
# ==========================================

summary_reports = []
anomaly_reports = []

print("\n======================================")
print("REFERENTIAL INTEGRITY ANALYSIS")
print("======================================")


# ==========================================
# 4. CHECK EACH RELATIONSHIP
# ==========================================

for (
    child_table,
    foreign_key,
    parent_table,
    primary_key

) in relationships:

    print(
        f"\nChecking: "
        f"{child_table}.{foreign_key} -> "
        f"{parent_table}.{primary_key}"
    )

    child_df = load_table(child_table)

    parent_df = load_table(parent_table)

    # Check required columns

    if foreign_key not in child_df.columns:

        raise KeyError(
            f"Column not found: "
            f"{child_table}.{foreign_key}"
        )

    if primary_key not in parent_df.columns:

        raise KeyError(
            f"Column not found: "
            f"{parent_table}.{primary_key}"
        )

    # --------------------------------------
    # 5. EXTRACT FOREIGN AND PRIMARY KEYS
    # --------------------------------------

    foreign_values = child_df[foreign_key]

    parent_values = parent_df[primary_key].dropna()

    parent_keys = set(parent_values.tolist())

    total_rows = len(child_df)

    # --------------------------------------
    # 6. IDENTIFY NULL FOREIGN KEYS
    # --------------------------------------

    null_mask = foreign_values.isna()

    null_count = int(null_mask.sum())

    non_null_mask = ~null_mask

    non_null_count = int(non_null_mask.sum())

    # --------------------------------------
    # 7. IDENTIFY ORPHAN RECORDS
    # --------------------------------------

    orphan_mask = (
        non_null_mask
        & ~foreign_values.isin(parent_keys)
    )

    orphan_count = int(orphan_mask.sum())

    orphan_values = foreign_values[orphan_mask]

    distinct_orphan_values = int(
        orphan_values.nunique()
    )

    # --------------------------------------
    # 8. CALCULATE PERCENTAGES
    # --------------------------------------

    null_rate = (
        null_count / total_rows * 100
        if total_rows > 0 else 0
    )

    orphan_rate = (
        orphan_count / non_null_count * 100
        if non_null_count > 0 else 0
    )

    orphan_total_rate = (
        orphan_count / total_rows * 100
        if total_rows > 0 else 0
    )

    # --------------------------------------
    # 9. SAVE SUMMARY
    # --------------------------------------

    summary_reports.append({

        "child_table": child_table,

        "foreign_key": foreign_key,

        "parent_table": parent_table,

        "primary_key": primary_key,

        "total_child_rows": total_rows,

        "null_foreign_keys": null_count,

        "null_rate_pct": round(
            null_rate, 2
        ),

        "non_null_foreign_keys": non_null_count,

        "orphan_rows": orphan_count,

        "distinct_orphan_values": distinct_orphan_values,

        "orphan_rate_pct": round(
            orphan_rate, 2
        ),

        "orphan_rate_all_rows_pct": round(
            orphan_total_rate, 2
        ),

        "referential_integrity_passed": (
            orphan_count == 0
        )
    })

    # --------------------------------------
    # 10. EXPORT ORPHAN RECORDS
    # --------------------------------------

    if orphan_count > 0:

        anomaly_df = child_df.loc[
            orphan_mask
        ].copy()

        anomaly_df["child_table"] = child_table

        anomaly_df["foreign_key"] = foreign_key

        anomaly_df["parent_table"] = parent_table

        anomaly_reports.append(anomaly_df)

        output_file = (
            ANOMALY_PATH
            / f"{child_table}_{foreign_key}_orphans.csv"
        )

        anomaly_df.to_csv(
            output_file,
            index=False,
            encoding="utf-8-sig"
        )

        print("Orphan records exported:", output_file)

    # --------------------------------------
    # 11. DISPLAY RESULTS
    # --------------------------------------

    print("Total child rows:", total_rows)

    print("NULL foreign keys:", null_count)

    print("Non-NULL foreign keys:", non_null_count)

    print("Orphan rows:", orphan_count)

    print("Distinct orphan values:", distinct_orphan_values)

    print("Orphan rate:", round(orphan_rate, 2), "%")

    print(
        "Integrity passed:",
        orphan_count == 0
    )


# ==========================================
# 12. EXPORT SUMMARY REPORT
# ==========================================

summary_df = pd.DataFrame(summary_reports)

summary_file = (
    REPORT_PATH
    / "referential_integrity_summary.csv"
)

summary_df.to_csv(
    summary_file,
    index=False,
    encoding="utf-8-sig"
)


# ==========================================
# 13. EXPORT ALL ANOMALIES
# ==========================================

anomalies_file = (
    REPORT_PATH
    / "referential_integrity_anomalies.csv"
)

if anomaly_reports:

    all_anomalies = pd.concat(
        anomaly_reports,
        ignore_index=True
    )

    all_anomalies.to_csv(
        anomalies_file,
        index=False,
        encoding="utf-8-sig"
    )

else:

    pd.DataFrame(
        columns=[
            "child_table",
            "foreign_key",
            "parent_table"
        ]
    ).to_csv(
        anomalies_file,
        index=False,
        encoding="utf-8-sig"
    )


# ==========================================
# 14. FINAL SUMMARY
# ==========================================

print("\n======================================")
print("FINAL REFERENTIAL INTEGRITY SUMMARY")
print("======================================")

print("Relationships inspected:", len(summary_df))

print(
    "Passed relationships:",
    int(summary_df[
        "referential_integrity_passed"
    ].sum())
)

print(
    "Failed relationships:",
    int((~summary_df[
        "referential_integrity_passed"
    ]).sum())
)

print(
    "Total orphan rows:",
    int(summary_df["orphan_rows"].sum())
)

print(
    "Total NULL foreign keys:",
    int(summary_df["null_foreign_keys"].sum())
)

print("\nSummary report:")
print(summary_file)

print("\nAnomaly report:")
print(anomalies_file)

print("\nAnalysis completed successfully.")
