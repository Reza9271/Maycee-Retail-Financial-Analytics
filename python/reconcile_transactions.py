
import pandas as pd
from pathlib import Path


# ==========================================
# STEP 1.8.1
# TRANSACTION FINANCIAL RECONCILIATION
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

TOLERANCE = 0.02


# ==========================================
# 1. LOAD DATA
# ==========================================

def load_table(table_name):

    table_path = DATA_PATH / table_name

    files = list(
        table_path.rglob("*.parquet")
    )

    if not files:
        raise FileNotFoundError(table_name)

    return pd.concat(
        [pd.read_parquet(file) for file in files],
        ignore_index=True
    )


transactions = load_table("transactions")
items = load_table("items")
customers = load_table("customers")


print("\n========== DATA LOADED ==========")

print("Transactions:", len(transactions))
print("Items:", len(items))
print("Customers:", len(customers))


# ==========================================
# 2. CHECK UNKNOWN CUSTOMER ID
# ==========================================

UNKNOWN_CUSTOMER_ID = (
    "00000000-0000-0000-0000-000000000000"
)

unknown_mask = (
    transactions["customer_id"]
    == UNKNOWN_CUSTOMER_ID
)

unknown_count = int(unknown_mask.sum())

unknown_customer_exists = (
    UNKNOWN_CUSTOMER_ID
    in set(customers["customer_id"])
)

print("\n========== UNKNOWN CUSTOMER ANALYSIS ==========")

print("Transactions with zero UUID:", unknown_count)

print(
    "Zero UUID exists in customers:",
    unknown_customer_exists
)

print(
    "Percentage of transactions:",
    round(unknown_count / len(transactions) * 100, 2),
    "%"
)


# ==========================================
# 3. AGGREGATE ITEMS BY TRANSACTION
# ==========================================

items["gross_sales"] = (
    items["quantity"] * items["unit_price"]
)

items["total_discount"] = (
    items["quantity"] * items["discount_amount"]
)

item_summary = (

    items.groupby("transaction_id")

    .agg(

        item_rows=("item_id", "count"),

        total_units=("quantity", "sum"),

        items_net_sales=("line_total", "sum"),

        items_gross_sales=("gross_sales", "sum"),

        items_discount=("total_discount", "sum"),

        items_gross_profit=("gross_profit", "sum")

    )

    .reset_index()

)


print("\n========== ITEMS AGGREGATION ==========")

print("Aggregated transactions:", len(item_summary))


# ==========================================
# 4. JOIN WITH TRANSACTIONS
# ==========================================

reconciliation = transactions.merge(

    item_summary,

    on="transaction_id",

    how="left",

    validate="one_to_one",

    indicator=True

)


# ==========================================
# 5. CHECK MISSING ITEM RECORDS
# ==========================================

missing_items = (
    reconciliation["_merge"] == "left_only"
)

print("\n========== ITEM COVERAGE ==========")

print(
    "Transactions without items:",
    int(missing_items.sum())
)


# ==========================================
# 6. CALCULATE DIFFERENCE
# ==========================================

reconciliation["difference"] = (

    reconciliation["total_amount"]

    - reconciliation["items_net_sales"]

)


reconciliation["absolute_difference"] = (
    reconciliation["difference"].abs()
)


reconciliation["reconciliation_status"] = (

    reconciliation["absolute_difference"]
    <= TOLERANCE

)


# ==========================================
# 7. CALCULATE SUMMARY
# ==========================================

matched_count = int(
    reconciliation["reconciliation_status"].sum()
)

mismatch_count = (
    len(reconciliation) - matched_count
)

summary = {

    "total_transactions": len(reconciliation),

    "matched_transactions": matched_count,

    "mismatched_transactions": mismatch_count,

    "match_rate_pct": round(
        matched_count / len(reconciliation) * 100,
        2
    ),

    "total_transaction_amount": round(
        reconciliation["total_amount"].sum(), 2
    ),

    "total_items_net_sales": round(
        reconciliation["items_net_sales"].sum(), 2
    ),

    "overall_difference": round(
        reconciliation["difference"].sum(), 2
    ),

    "maximum_absolute_difference": round(
        reconciliation["absolute_difference"].max(), 2
    ),

    "average_absolute_difference": round(
        reconciliation["absolute_difference"].mean(), 4
    )

}


# ==========================================
# 8. EXPORT REPORTS
# ==========================================

summary_df = pd.DataFrame(
    [summary]
)

summary_file = (
    REPORT_PATH
    / "transaction_reconciliation_summary.csv"
)

summary_df.to_csv(
    summary_file,
    index=False,
    encoding="utf-8-sig"
)


detail_file = (
    REPORT_PATH
    / "transaction_reconciliation_details.csv"
)

reconciliation.to_csv(
    detail_file,
    index=False,
    encoding="utf-8-sig"
)


anomaly_file = (
    REPORT_PATH
    / "transaction_reconciliation_anomalies.csv"
)

anomalies = reconciliation.loc[
    ~reconciliation["reconciliation_status"]
].copy()

anomalies.to_csv(
    anomaly_file,
    index=False,
    encoding="utf-8-sig"
)


# ==========================================
# 9. DISPLAY RESULTS
# ==========================================

print("\n========== RECONCILIATION RESULTS ==========")

for key, value in summary.items():

    print(f"{key}: {value}")


print("\n========== FINAL SUMMARY ==========")

print("Matched:", matched_count)

print("Mismatched:", mismatch_count)

print("Summary report:", summary_file)

print("Details report:", detail_file)

print("Anomalies report:", anomaly_file)

print("\nReconciliation completed.")
