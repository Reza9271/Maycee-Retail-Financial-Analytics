
import pandas as pd
import mysql.connector

from pathlib import Path
from getpass import getpass
from decimal import Decimal
from datetime import date, datetime


# ==========================================
# 1. CONFIGURATION
# ==========================================

PROJECT_ROOT = Path("C:/Financial_Analytics_Project")

DATA_PATH = (
    PROJECT_ROOT
    / "01_data/raw/maycee-retail-dataset/data"
)

REPORT_PATH = PROJECT_ROOT / "reports/database_design"

REPORT_PATH.mkdir(parents=True, exist_ok=True)

BATCH_SIZE = 2000

TABLE_ORDER = [
    "brands",
    "regions",
    "suppliers",
    "date_dim",
    "customers",
    "promotions",
    "categories",
    "districts",
    "products",
    "stores",
    "transactions",
    "items",
    "returns"
]


# ==========================================
# 2. MYSQL CONNECTION
# ==========================================

password = getpass("Enter MySQL root password: ")

connection = mysql.connector.connect(
    host="127.0.0.1",
    port=3306,
    user="root",
    password=password,
    database="financial_analytics",
    autocommit=False
)

cursor = connection.cursor()

results = []


# ==========================================
# 3. CONVERT VALUES FOR MYSQL
# ==========================================

def convert_value(value, mysql_type):

    if pd.isna(value):
        return None

    if mysql_type == "decimal":
        return Decimal(str(value))

    if mysql_type == "date":
        return date.fromisoformat(str(value))

    if mysql_type == "datetime":
        return datetime.fromisoformat(str(value))

    if mysql_type in (
        "int", "bigint", "tinyint",
        "smallint", "mediumint"
    ):
        return int(value)

    return value


# ==========================================
# 4. IMPORT TABLES
# ==========================================

try:

    print("\n========== MYSQL DATA IMPORT ==========")

    cursor.execute(
        """
        SET SESSION sql_mode =
        'STRICT_ALL_TABLES,NO_ENGINE_SUBSTITUTION'
        """
    )

    connection.start_transaction()

    # Prevent accidental duplicate imports

    for table_name in TABLE_ORDER:

        cursor.execute(
            f"""
            SELECT COUNT(*)
            FROM `financial_analytics`.`{table_name}`
            """
        )

        existing_rows = cursor.fetchone()[0]

        if existing_rows > 0:

            raise ValueError(
                f"Table {table_name} is not empty. "
                "Import stopped to prevent duplicates."
            )


    # Import each table

    for table_name in TABLE_ORDER:

        print(f"\nImporting table: {table_name}")

        table_path = DATA_PATH / table_name

        files = sorted(
            table_path.rglob("*.parquet")
        )

        if not files:
            raise FileNotFoundError(
                f"No Parquet files found: {table_name}"
            )

        df = pd.concat(
            [pd.read_parquet(file) for file in files],
            ignore_index=True
        )

        source_rows = len(df)

        print("Source rows:", source_rows)


        # Read MySQL column information

        cursor.execute(
            """
            SELECT COLUMN_NAME, DATA_TYPE
            FROM information_schema.columns
            WHERE table_schema = %s
              AND table_name = %s
            """,
            ("financial_analytics", table_name)
        )

        column_types = dict(cursor.fetchall())

        if set(df.columns) != set(column_types):

            raise ValueError(
                f"Column mismatch in {table_name}"
            )


        # Categories: insert parents before children

        if table_name == "categories":

            remaining = df.copy()

            inserted_ids = set()

            ordered_parts = []

            while not remaining.empty:

                ready = remaining[
                    remaining["parent_category_id"].isna()
                    |
                    remaining["parent_category_id"].isin(
                        inserted_ids
                    )
                ]

                if ready.empty:

                    raise ValueError(
                        "Invalid category hierarchy."
                    )

                ordered_parts.append(ready)

                inserted_ids.update(
                    ready["category_id"]
                )

                remaining = remaining.drop(ready.index)

            df = pd.concat(
                ordered_parts,
                ignore_index=True
            )


        # Generate INSERT statement

        columns = list(df.columns)

        column_names = ", ".join(
            f"`{column}`" for column in columns
        )

        placeholders = ", ".join(
            ["%s"] * len(columns)
        )

        insert_query = f"""
            INSERT INTO
                `financial_analytics`.`{table_name}`
                ({column_names})
            VALUES ({placeholders})
        """

        inserted_rows = 0


        # Insert records in batches

        for start in range(0, source_rows, BATCH_SIZE):

            batch = df.iloc[
                start:start + BATCH_SIZE
            ]

            records = [

                tuple(
                    convert_value(
                        value,
                        column_types[column]
                    )
                    for column, value
                    in zip(columns, row)
                )

                for row in batch.itertuples(
                    index=False,
                    name=None
                )

            ]

            cursor.executemany(
                insert_query,
                records
            )

            inserted_rows += len(records)

            print(
                f"\rInserted: "
                f"{inserted_rows:,}/{source_rows:,}",
                end="",
                flush=True
            )

        print()


        # Validate destination row count

        cursor.execute(
            f"""
            SELECT COUNT(*)
            FROM `financial_analytics`.`{table_name}`
            """
        )

        mysql_rows = cursor.fetchone()[0]

        if source_rows != mysql_rows:

            raise ValueError(
                f"Row count mismatch: {table_name}"
            )

        results.append({
            "table_name": table_name,
            "source_rows": source_rows,
            "mysql_rows": mysql_rows,
            "difference": mysql_rows - source_rows,
            "status": "MATCH"
        })

        print("Status: SUCCESS")


    # Save all inserted records

    connection.commit()

except Exception as error:

    connection.rollback()

    print("\nIMPORT FAILED")
    print("Error:", error)
    print("Database transaction rolled back.")

    raise

finally:

    cursor.close()
    connection.close()


# ==========================================
# 5. EXPORT IMPORT REPORT
# ==========================================

report = pd.DataFrame(results)

output_file = (
    REPORT_PATH / "mysql_import_summary.csv"
)

report.to_csv(
    output_file,
    index=False,
    encoding="utf-8-sig"
)


# ==========================================
# 6. FINAL SUMMARY
# ==========================================

print("\n========== FINAL SUMMARY ==========")

print(report.to_string(index=False))

print("\nTotal tables imported:", len(report))

print(
    "Total source records:",
    report["source_rows"].sum()
)

print(
    "Total MySQL records:",
    report["mysql_rows"].sum()
)

print(
    "Total difference:",
    report["difference"].sum()
)

print("\nReport saved at:")
print(output_file)

print("\nData import completed successfully.")
