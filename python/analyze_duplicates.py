
import pandas as pd
from pathlib import Path


# ==========================================
# STEP 1.4 - FULL ROW DUPLICATE ANALYSIS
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

DUPLICATE_PATH = REPORT_PATH / "duplicate_records"

REPORT_PATH.mkdir(parents=True, exist_ok=True)
DUPLICATE_PATH.mkdir(parents=True, exist_ok=True)


# ==========================================
# 1. PREPARE REPORT
# ==========================================

summary_reports = []

table_dirs = sorted(
    [p for p in DATA_PATH.iterdir() if p.is_dir()]
)

print("\n======================================")
print("FULL ROW DUPLICATE ANALYSIS")
print("======================================")


# ==========================================
# 2. INSPECT EACH TABLE
# ==========================================

for table_dir in table_dirs:

    table_name = table_dir.name

    parquet_files = sorted(
        table_dir.rglob("*.parquet")
    )

    if not parquet_files:

        print(f"WARNING: No files found in {table_name}")
        continue

    print(f"\nInspecting: {table_name}")

    # Read all Parquet files
    dataframes = [
        pd.read_parquet(file)
        for file in parquet_files
    ]

    # Combine files if a table has multiple files
    if len(dataframes) == 1:

        df = dataframes[0]

    else:

        df = pd.concat(
            dataframes,
            ignore_index=True
        )

    total_rows = len(df)
    total_columns = len(df.columns)

    # --------------------------------------
    # 3. IDENTIFY DUPLICATE ROWS
    # --------------------------------------

    # Counts duplicate occurrences after
    # keeping the first occurrence

    duplicate_mask = df.duplicated(
        keep="first"
    )

    duplicate_rows = int(
        duplicate_mask.sum()
    )

    # Identifies every row belonging
    # to a duplicate group

    duplicate_group_mask = df.duplicated(
        keep=False
    )

    affected_rows = int(
        duplicate_group_mask.sum()
    )

    # Number of distinct duplicated
    # full-row patterns

    duplicate_groups = int(
        df.loc[
            duplicate_group_mask
        ].drop_duplicates().shape[0]
    )

    # --------------------------------------
    # 4. CALCULATE DUPLICATE PERCENTAGES
    # --------------------------------------

    duplicate_rate = (
        duplicate_rows / total_rows * 100
        if total_rows > 0 else 0
    )

    affected_rate = (
        affected_rows / total_rows * 100
        if total_rows > 0 else 0
    )

    # --------------------------------------
    # 5. SAVE DUPLICATE RECORDS
    # --------------------------------------

    if affected_rows > 0:

        duplicate_records = df.loc[
            duplicate_group_mask
        ].copy()

        duplicate_records["source_table"] = table_name

        output_file = (
            DUPLICATE_PATH
            / f"{table_name}_duplicates.csv"
        )

        duplicate_records.to_csv(
            output_file,
            index=False,
            encoding="utf-8-sig"
        )

        print("Duplicate records exported:", output_file)

    # --------------------------------------
    # 6. SAVE TABLE SUMMARY
    # --------------------------------------

    summary_reports.append({

        "table_name": table_name,

        "total_rows": total_rows,

        "total_columns": total_columns,

        "duplicate_rows": duplicate_rows,

        "rows_in_duplicate_groups": affected_rows,

        "duplicate_groups": duplicate_groups,

        "duplicate_rate_pct": round(
            duplicate_rate, 2
        ),

        "affected_rows_rate_pct": round(
            affected_rate, 2
        )
    })

    print(f"Total rows: {total_rows:,}")
    print(f"Duplicate rows: {duplicate_rows:,}")
    print(f"Rows in duplicate groups: {affected_rows:,}")
    print(f"Duplicate groups: {duplicate_groups:,}")
    print(f"Duplicate rate: {duplicate_rate:.2f}%")


# ==========================================
# 7. EXPORT SUMMARY REPORT
# ==========================================

summary_df = pd.DataFrame(summary_reports)

summary_file = (
    REPORT_PATH
    / "duplicate_analysis_summary.csv"
)

summary_df.to_csv(
    summary_file,
    index=False,
    encoding="utf-8-sig"
)


# ==========================================
# 8. FINAL SUMMARY
# ==========================================

print("\n======================================")
print("FINAL DUPLICATE ANALYSIS")
print("======================================")

total_duplicates = summary_df[
    "duplicate_rows"
].sum()

total_affected = summary_df[
    "rows_in_duplicate_groups"
].sum()

print("Tables inspected:", len(summary_df))

print("Total duplicate occurrences:", total_duplicates)

print("Total rows in duplicate groups:", total_affected)

print("\nSummary report saved:")
print(summary_file)

print("\nDuplicate records folder:")
print(DUPLICATE_PATH)

print("\nAnalysis completed successfully.")
