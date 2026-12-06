
import csv
import sys
from pathlib import Path
import pyarrow.parquet as pq

# ==========================================
# STEP 1.2 - SCHEMA INSPECTION
# ==========================================

data_root = Path(sys.argv[1])
report_dir = Path(sys.argv[2])

report_dir.mkdir(parents=True, exist_ok=True)

table_reports = []
column_reports = []

table_dirs = sorted(
    [p for p in data_root.iterdir() if p.is_dir()]
)

print("\n========== SCHEMA INSPECTION ==========")

for table_dir in table_dirs:

    table_name = table_dir.name

    parquet_files = sorted(
        table_dir.rglob("*.parquet")
    )

    if not parquet_files:
        print(f"WARNING: No files in {table_name}")
        continue

    total_rows = 0
    first_schema = None
    schema_consistent = True

    for file_path in parquet_files:

        parquet_file = pq.ParquetFile(file_path)

        total_rows += parquet_file.metadata.num_rows

        current_schema = parquet_file.schema_arrow

        if first_schema is None:
            first_schema = current_schema

        elif not current_schema.equals(
            first_schema,
            check_metadata=False
        ):
            schema_consistent = False

    column_count = len(first_schema)

    table_reports.append({
        "table_name": table_name,
        "row_count": total_rows,
        "column_count": column_count,
        "parquet_file_count": len(parquet_files),
        "schema_consistent": schema_consistent
    })

    print(f"\nTable: {table_name}")
    print(f"Rows: {total_rows:,}")
    print(f"Columns: {column_count}")
    print(f"Files: {len(parquet_files)}")
    print(f"Schema consistent: {schema_consistent}")

    for position, field in enumerate(first_schema):

        column_reports.append({
            "table_name": table_name,
            "column_position": position + 1,
            "column_name": field.name,
            "data_type": str(field.type),
            "nullable": field.nullable
        })


# ==========================================
# EXPORT CSV REPORTS
# ==========================================

def export_csv(file_path, rows):

    if not rows:
        print(f"No data to export: {file_path}")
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


export_csv(
    report_dir / "table_overview.csv",
    table_reports
)

export_csv(
    report_dir / "column_schema.csv",
    column_reports
)


# ==========================================
# FINAL SUMMARY
# ==========================================

print("\n========== FINAL SUMMARY ==========")

print(f"Tables inspected: {len(table_reports)}")
print(f"Total columns: {len(column_reports)}")

for row in table_reports:

    print(
        f"{row['table_name']:15} "
        f"Rows: {row['row_count']:>9,} "
        f"Columns: {row['column_count']:>3}"
    )

print("\nReports successfully exported.")
print(report_dir)
