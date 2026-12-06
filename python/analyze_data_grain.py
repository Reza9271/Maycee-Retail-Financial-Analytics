
import pandas as pd
from pathlib import Path


# ==========================================
# STEP 1.6 - DATA GRAIN ANALYSIS
# ==========================================

PROJECT_ROOT = Path("C:/Financial_Analytics_Project")

DATA_PATH = (
    PROJECT_ROOT
    / "01_data/raw/maycee-retail-dataset/data"
)


# ==========================================
# 1. LOAD TABLE
# ==========================================

def load_table(table_name):

    table_path = DATA_PATH / table_name

    parquet_files = list(
        table_path.rglob("*.parquet")
    )

    dataframes = [
        pd.read_parquet(file)
        for file in parquet_files
    ]

    return pd.concat(
        dataframes,
        ignore_index=True
    )


# ==========================================
# 2. LOAD TRANSACTIONS AND ITEMS
# ==========================================

transactions = load_table("transactions")

items = load_table("items")

returns = load_table("returns")


# ==========================================
# 3. BASIC TABLE COUNTS
# ==========================================

print("\n========== TABLE GRAIN ==========")

print("Transactions:", len(transactions))

print("Items:", len(items))

print("Returns:", len(returns))


# ==========================================
# 4. TRANSACTION TO ITEMS
# ==========================================

items_per_transaction = (
    items.groupby("transaction_id")
    .size()
)

print("\n========== ITEMS PER TRANSACTION ==========")

print(
    "Transactions with items:",
    items_per_transaction.count()
)

print(
    "Average items per transaction:",
    round(items_per_transaction.mean(), 2)
)

print(
    "Maximum items in one transaction:",
    items_per_transaction.max()
)

print(
    "Transactions with more than one item:",
    (items_per_transaction > 1).sum()
)


# ==========================================
# 5. ITEM TO RETURNS
# ==========================================

returns_per_item = (
    returns.groupby("item_id")
    .size()
)

print("\n========== RETURNS PER ITEM ==========")

print(
    "Distinct returned items:",
    returns_per_item.count()
)

print(
    "Average returns per returned item:",
    round(returns_per_item.mean(), 2)
)

print(
    "Maximum returns for one item:",
    returns_per_item.max()
)

print(
    "Items with multiple return records:",
    (returns_per_item > 1).sum()
)
# ==========================================
# 6. DISTRIBUTION OF ITEMS PER TRANSACTION
# ==========================================

print("\n========== TRANSACTION DISTRIBUTION ==========")

item_distribution = (
    items_per_transaction
    .value_counts()
    .sort_index()
)

print(item_distribution.to_string())


# ==========================================
# 7. DISTRIBUTION OF RETURNS PER ITEM
# ==========================================

print("\n========== RETURN DISTRIBUTION ==========")

return_distribution = (
    returns_per_item
    .value_counts()
    .sort_index()
)

print(return_distribution.to_string())