
import pandas as pd
from pathlib import Path


# ==========================================
# STEP 1.7
# FINANCIAL DATA UNDERSTANDING
# ==========================================

PROJECT_ROOT = Path("C:/Financial_Analytics_Project")

DATA_PATH = (
    PROJECT_ROOT
    / "01_data/raw/maycee-retail-dataset/data/items"
)


# ==========================================
# 1. LOAD ITEMS TABLE
# ==========================================

parquet_files = list(DATA_PATH.rglob("*.parquet"))

if not parquet_files:
    raise FileNotFoundError("Items data not found.")

df = pd.concat(
    [pd.read_parquet(file) for file in parquet_files],
    ignore_index=True
)


# ==========================================
# 2. DISPLAY TABLE INFORMATION
# ==========================================

print("\n========== ITEMS TABLE INFORMATION ==========")

print("Total rows:", len(df))
print("Total columns:", len(df.columns))

print("\nColumn names:")

for column in df.columns:
    print("-", column)


# ==========================================
# 3. DISPLAY DATA TYPES
# ==========================================

print("\n========== COLUMN DATA TYPES ==========")

for column in df.columns:

    print(
        f"{column:30} "
        f"{str(df[column].dtype):15} "
        f"NULLs: {df[column].isna().sum():,}"
    )


# ==========================================
# 4. DISPLAY FIRST FIVE RECORDS
# ==========================================

print("\n========== FIRST FIVE RECORDS ==========")

print(df.head(5).to_string(index=False))


# ==========================================
# 5. NUMERIC COLUMN STATISTICS
# ==========================================

print("\n========== NUMERIC COLUMN STATISTICS ==========")

print(
    df.describe(include="number").to_string()
)


# ==========================================
# 6. FINAL SUMMARY
# ==========================================

print("\n======================================")
print("ITEMS FINANCIAL INSPECTION COMPLETED")
print("======================================")
