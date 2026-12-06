
import pandas as pd
from pathlib import Path


# ==========================================
# STEP 1.8
# TRANSACTIONS DATA UNDERSTANDING
# ==========================================

PROJECT_ROOT = Path("C:/Financial_Analytics_Project")

DATA_PATH = (
    PROJECT_ROOT
    / "01_data/raw/maycee-retail-dataset/data/transactions"
)


# ==========================================
# 1. LOAD TRANSACTIONS TABLE
# ==========================================

parquet_files = list(DATA_PATH.rglob("*.parquet"))

if not parquet_files:
    raise FileNotFoundError("Transactions data not found.")

df = pd.concat(
    [
        pd.read_parquet(file)
        for file in parquet_files
    ],
    ignore_index=True
)


# ==========================================
# 2. BASIC INFORMATION
# ==========================================

print("\n========== TRANSACTIONS INFORMATION ==========")

print("Total rows:", len(df))
print("Total columns:", len(df.columns))


# ==========================================
# 3. COLUMN NAMES
# ==========================================

print("\n========== COLUMN NAMES ==========")

for column in df.columns:
    print("-", column)


# ==========================================
# 4. DATA TYPES AND NULL VALUES
# ==========================================

print("\n========== DATA TYPES AND NULL VALUES ==========")

for column in df.columns:

    print(
        f"{column:30} "
        f"{str(df[column].dtype):15} "
        f"NULLs: {df[column].isna().sum():,}"
    )


# ==========================================
# 5. FIRST FIVE RECORDS
# ==========================================

print("\n========== FIRST FIVE RECORDS ==========")

print(df.head(5).to_string(index=False))


# ==========================================
# 6. NUMERIC STATISTICS
# ==========================================

print("\n========== NUMERIC COLUMN STATISTICS ==========")

print(
    df.describe(include="number").to_string()
)


# ==========================================
# 7. FINAL SUMMARY
# ==========================================

print("\n======================================")
print("TRANSACTIONS INSPECTION COMPLETED")
print("======================================")
