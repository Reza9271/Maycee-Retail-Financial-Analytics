
import pandas as pd
import mysql.connector

from pathlib import Path
from getpass import getpass

# ==========================================
# 1. CONFIGURATION
# ==========================================

DATA_PATH = Path(
    "C:/Financial_Analytics_Project/"
    "01_data/raw/maycee-retail-dataset/data"
)

password = getpass("Enter MySQL root password: ")

connection = mysql.connector.connect(
    host="127.0.0.1",
    port=3306,
    user="root",
    password=password,
    database="financial_analytics"
)

cursor = connection.cursor()

print("\n========== SCHEMA VALIDATION ==========")

matched_tables = 0
total_tables = 0

# ==========================================
# 2. COMPARE PARQUET AND MYSQL
# ==========================================

for table_dir in sorted(DATA_PATH.iterdir()):

    if not table_dir.is_dir():
        continue

    table_name = table_dir.name

    files = sorted(table_dir.rglob("*.parquet"))

    if not files:
        continue

    total_tables += 1

    df = pd.read_parquet(files[0])

    parquet_columns = set(df.columns)

    cursor.execute(
        """
        SELECT COLUMN_NAME
        FROM information_schema.columns
        WHERE table_schema = %s
        AND table_name = %s
        """,
        ("financial_analytics", table_name)
    )

    mysql_columns = {
        row[0] for row in cursor.fetchall()
    }

    missing_in_mysql = parquet_columns - mysql_columns

    extra_in_mysql = mysql_columns - parquet_columns

    print(f"\nTable: {table_name}")
    print("Parquet columns:", len(parquet_columns))
    print("MySQL columns:", len(mysql_columns))

    if not missing_in_mysql and not extra_in_mysql:

        print("Status: MATCH")
        matched_tables += 1

    else:

        print("Status: MISMATCH")

        print(
            "Missing in MySQL:",
            sorted(missing_in_mysql)
        )

        print(
            "Extra in MySQL:",
            sorted(extra_in_mysql)
        )

# ==========================================
# 3. FINAL SUMMARY
# ==========================================

print("\n========== FINAL SUMMARY ==========")

print("Total tables:", total_tables)
print("Matched tables:", matched_tables)
print("Mismatched tables:", total_tables - matched_tables)

cursor.close()
connection.close()

print("\nSchema validation completed.")
