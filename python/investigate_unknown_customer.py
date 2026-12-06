
import pandas as pd
from pathlib import Path


# ==========================================
# UNKNOWN CUSTOMER INVESTIGATION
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

UNKNOWN_ID = "00000000-0000-0000-0000-000000000000"


# ==========================================
# 1. LOAD TABLES
# ==========================================

def load_table(table_name):

    files = list(
        (DATA_PATH / table_name).rglob("*.parquet")
    )

    return pd.concat(
        [pd.read_parquet(file) for file in files],
        ignore_index=True
    )


customers = load_table("customers")
transactions = load_table("transactions")


# ==========================================
# 2. INSPECT UNKNOWN CUSTOMER RECORD
# ==========================================

print("\n========== UNKNOWN CUSTOMER PROFILE ==========")

unknown_customer = customers[
    customers["customer_id"] == UNKNOWN_ID
]

print("Matching customer records:", len(unknown_customer))

if not unknown_customer.empty:

    print(
        unknown_customer.to_string(index=False)
    )


# ==========================================
# 3. FILTER UNKNOWN TRANSACTIONS
# ==========================================

unknown_transactions = transactions[
    transactions["customer_id"] == UNKNOWN_ID
].copy()


# ==========================================
# 4. FINANCIAL CONTRIBUTION
# ==========================================

unknown_revenue = unknown_transactions["total_amount"].sum()

total_revenue = transactions["total_amount"].sum()

revenue_share = (
    unknown_revenue / total_revenue * 100
)

print("\n========== UNKNOWN CUSTOMER FINANCIAL ANALYSIS ==========")

print("Unknown transactions:", len(unknown_transactions))

print("Unknown customer revenue:", round(unknown_revenue, 2))

print("Total company revenue:", round(total_revenue, 2))

print("Revenue share (%):", round(revenue_share, 2))

print(
    "Average transaction amount:",
    round(unknown_transactions["total_amount"].mean(), 2)
)


# ==========================================
# 5. CHANNEL ANALYSIS
# ==========================================

print("\n========== SALES CHANNEL DISTRIBUTION ==========")

channel_analysis = (
    unknown_transactions
    .groupby("channel")
    .agg(
        transaction_count=("transaction_id", "count"),
        revenue=("total_amount", "sum")
    )
    .reset_index()
)

channel_analysis["revenue"] = (
    channel_analysis["revenue"].round(2)
)

print(channel_analysis.to_string(index=False))


# ==========================================
# 6. PAYMENT METHOD ANALYSIS
# ==========================================

print("\n========== PAYMENT METHOD DISTRIBUTION ==========")

payment_analysis = (
    unknown_transactions
    .groupby("payment_method")
    .agg(
        transaction_count=("transaction_id", "count"),
        revenue=("total_amount", "sum")
    )
    .reset_index()
)

payment_analysis["revenue"] = (
    payment_analysis["revenue"].round(2)
)

print(payment_analysis.to_string(index=False))


# ==========================================
# 7. EXPORT REPORTS
# ==========================================

REPORT_PATH.mkdir(parents=True, exist_ok=True)

unknown_customer.to_csv(
    REPORT_PATH / "unknown_customer_profile.csv",
    index=False,
    encoding="utf-8-sig"
)

channel_analysis.to_csv(
    REPORT_PATH / "unknown_customer_channels.csv",
    index=False,
    encoding="utf-8-sig"
)

payment_analysis.to_csv(
    REPORT_PATH / "unknown_customer_payments.csv",
    index=False,
    encoding="utf-8-sig"
)

print("\nReports exported successfully.")

print("\nUnknown customer investigation completed.")
