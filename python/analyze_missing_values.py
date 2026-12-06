
import csv
from pathlib import Path

import pyarrow as pa
import pyarrow.compute as pc
import pyarrow.dataset as ds


# ==========================================
# STEP 1.3 - MISSING VALUES ANALYSIS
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
# HELPER FUNCTIONS
# ==========================================

def count_true(mask):
    """Count True values, ignoring NULLs."""

    mask = pc.fill_null(mask, False)

    result = pc.sum(
        pc.cast(mask, pa.int64())
    ).as_py()

    return int(result or 0)


def export_csv(file_path, rows):

    if not rows:
        print(f"No records to export: {file_path}")
        return

    with open(
        file_path,
        "w",
        newline="",
        encoding="utf-8-sig"
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=list(rows[0].keys())
        )

        writer.writeheader()
        writer.writerows(rows)


# ==========================================
# REPORT COLLECTIONS
# ==========================================

column_reports = []
table_reports = []


# ==========================================
# INSPECT ALL TABLES
# ==========================================

table_dirs = sorted(
    [p for p in DATA_PATH.iterdir() if p.is_dir()]
)

print("\n========== MISSING VALUES ANALYSIS ==========")

for table_dir in table_dirs:

    table_name = table_dir.name

    parquet_files = list(
        table_dir.rglob("*.parquet")
    )

    if not parquet_files:
        continue

    # Read all Parquet files belonging to this table
    dataset = ds.dataset(
        [str(p) for p in parquet_files],
        format="parquet"
    )

    table = dataset.to_table()

    total_rows = table.num_rows
    total_columns = table.num_columns

    table_nulls = 0
    table_empty = 0
    table_whitespace = 0
    table_nan = 0

    columns_with_missing = 0

    print(f"\nTable: {table_name}")

    # --------------------------------------
    # CHECK EACH COLUMN
    # --------------------------------------

    for index, field in enumerate(table.schema):

        column = table.column(index)

        null_count = column.null_count

        empty_count = 0
        whitespace_count = 0
        nan_count = 0

        # Check text columns
        if (
            pa.types.is_string(field.type)
            or pa.types.is_large_string(field.type)
        ):

            empty_mask = pc.equal(column, "")

            empty_mask = pc.fill_null(
                empty_mask, False
            )

            empty_count = count_true(empty_mask)

            trimmed = pc.utf8_trim_whitespace(column)

            blank_mask = pc.equal(trimmed, "")

            blank_mask = pc.fill_null(
                blank_mask, False
            )

            whitespace_mask = pc.and_(
                blank_mask,
                pc.invert(empty_mask)
            )

            whitespace_count = count_true(
                whitespace_mask
            )

        # Check floating-point columns
        if pa.types.is_floating(field.type):

            nan_mask = pc.is_nan(column)

            nan_count = count_true(nan_mask)

        # Total missing candidates
        missing_count = (
            null_count
            + empty_count
            + whitespace_count
            + nan_count
        )

        missing_percentage = (
            missing_count / total_rows * 100
            if total_rows > 0 else 0
        )

        null_percentage = (
            null_count / total_rows * 100
            if total_rows > 0 else 0
        )

        if missing_count > 0:
            columns_with_missing += 1

        table_nulls += null_count
        table_empty += empty_count
        table_whitespace += whitespace_count
        table_nan += nan_count

        column_reports.append({

            "table_name": table_name,
            "column_name": field.name,
            "data_type": str(field.type),

            "total_rows": total_rows,

            "null_count": null_count,
            "null_percentage": round(
                null_percentage, 2
            ),

            "empty_string_count": empty_count,

            "whitespace_only_count": whitespace_count,

            "nan_count": nan_count,

            "total_missing_count": missing_count,

            "missing_percentage": round(
                missing_percentage, 2
            ),

            "non_missing_count": (
                total_rows - missing_count
            )
        })

    # --------------------------------------
    # TABLE LEVEL SUMMARY
    # --------------------------------------

    total_missing = (
        table_nulls
        + table_empty
        + table_whitespace
        + table_nan
    )

    table_reports.append({

        "table_name": table_name,
        "total_rows": total_rows,
        "total_columns": total_columns,

        "columns_with_missing": columns_with_missing,

        "total_null_cells": table_nulls,
        "total_empty_strings": table_empty,
        "total_whitespace_only": table_whitespace,
        "total_nan_values": table_nan,

        "total_missing_cells": total_missing
    })

    print(f"Rows: {total_rows:,}")
    print(f"Columns: {total_columns}")
    print(f"Columns with missing values: {columns_with_missing}")
    print(f"Total missing cells: {total_missing:,}")


# ==========================================
# EXPORT REPORTS
# ==========================================

export_csv(
    REPORT_PATH / "missing_values_by_column.csv",
    column_reports
)

export_csv(
    REPORT_PATH / "missing_values_by_table.csv",
    table_reports
)


# ==========================================
# FINAL SUMMARY
# ==========================================

print("\n========== FINAL SUMMARY ==========")

print(f"Tables inspected: {len(table_reports)}")

print(f"Columns inspected: {len(column_reports)}")

print("\nMissing values by table:")

for row in table_reports:

    print(
        f"{row['table_name']:15} "
        f"Missing cells: "
        f"{row['total_missing_cells']:>8,}"
    )

print("\nReports exported successfully.")

print(REPORT_PATH)
