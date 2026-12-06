
import pandas as pd
from pathlib import Path


# ==========================================
# STEP 1.7.2
# CORRECTED FINANCIAL VALIDATION
# ==========================================

PROJECT_ROOT = Path("C:/Financial_Analytics_Project")

DATA_PATH = (
    PROJECT_ROOT
    / "01_data/raw/maycee-retail-dataset/data/items"
)

REPORT_PATH = (
    PROJECT_ROOT
    / "reports/data_understanding"
)

TOLERANCE = 0.02


# ==========================================
# 1. LOAD DATA
# ==========================================

parquet_files = list(DATA_PATH.rglob("*.parquet"))

df = pd.concat(
    [pd.read_parquet(file) for file in parquet_files],
    ignore_index=True
)

print("\n========== CORRECTED FINANCIAL VALIDATION ==========")

print("Total records:", len(df))


# ==========================================
# 2. CALCULATE FINANCIAL VALUES
# ==========================================

# Gross sales before discount

df["calculated_gross_sales"] = (
    df["quantity"] * df["unit_price"]
)

# Total discount across all units

df["calculated_total_discount"] = (
    df["quantity"] * df["discount_amount"]
)

# Net sales after discount

df["calculated_net_sales"] = (
    df["calculated_gross_sales"]
    - df["calculated_total_discount"]
)

# Total cost

df["calculated_total_cost"] = (
    df["quantity"] * df["cost_unit_price"]
)

# Gross profit

df["calculated_gross_profit"] = (
    df["line_total"]
    - df["calculated_total_cost"]
)


# ==========================================
# 3. VALIDATE LINE TOTAL
# ==========================================

df["line_total_difference"] = (
    df["line_total"]
    - df["calculated_net_sales"]
)

df["line_total_mismatch"] = (
    df["line_total_difference"].abs()
    > TOLERANCE
)


# ==========================================
# 4. VALIDATE GROSS PROFIT
# ==========================================

df["gross_profit_difference"] = (
    df["gross_profit"]
    - df["calculated_gross_profit"]
)

df["gross_profit_mismatch"] = (
    df["gross_profit_difference"].abs()
    > TOLERANCE
)


# ==========================================
# 5. DATA QUALITY CHECKS
# ==========================================

checks = {

    "line_total_mismatch":
        df["line_total_mismatch"],

    "gross_profit_mismatch":
        df["gross_profit_mismatch"],

    "invalid_quantity":
        df["quantity"] <= 0,

    "invalid_unit_price":
        df["unit_price"] <= 0,

    "negative_cost":
        df["cost_unit_price"] < 0,

    "negative_discount":
        df["discount_amount"] < 0,

    "discount_exceeds_unit_price":
        df["discount_amount"]
        > df["unit_price"] + TOLERANCE,

    "negative_line_total":
        df["line_total"] < 0,

    "negative_gross_profit":
        df["gross_profit"] < 0,

    "missing_promotion_with_discount":
        df["promotion_id"].isna()
        & (df["discount_amount"] > 0),

    "promotion_without_discount":
        df["promotion_id"].notna()
        & (df["discount_amount"] == 0)
}


# ==========================================
# 6. GENERATE SUMMARY
# ==========================================

summary = []

for check_name, mask in checks.items():

    affected_rows = int(mask.sum())

    summary.append({

        "check_name": check_name,

        "affected_rows": affected_rows,

        "affected_rate_pct": round(
            affected_rows / len(df) * 100,
            2
        )

    })


summary_df = pd.DataFrame(summary)


# ==========================================
# 7. EXPORT SUMMARY
# ==========================================

summary_file = (
    REPORT_PATH
    / "item_financial_validation_summary_v2.csv"
)

summary_df.to_csv(
    summary_file,
    index=False,
    encoding="utf-8-sig"
)


# ==========================================
# 8. EXPORT ANOMALIES
# ==========================================

all_flags = pd.concat(
    list(checks.values()),
    axis=1
).any(axis=1)

anomalies = df.loc[all_flags].copy()

anomalies_file = (
    REPORT_PATH
    / "item_financial_validation_anomalies_v2.csv"
)

anomalies.to_csv(
    anomalies_file,
    index=False,
    encoding="utf-8-sig"
)


# ==========================================
# 9. FINANCIAL TOTALS
# ==========================================

print("\n========== FINANCIAL TOTALS ==========")

print(
    "Gross Sales:",
    round(df["calculated_gross_sales"].sum(), 2)
)

print(
    "Total Discount:",
    round(df["calculated_total_discount"].sum(), 2)
)

print(
    "Net Sales:",
    round(df["calculated_net_sales"].sum(), 2)
)

print(
    "Total Cost:",
    round(df["calculated_total_cost"].sum(), 2)
)

print(
    "Calculated Gross Profit:",
    round(df["calculated_gross_profit"].sum(), 2)
)


# ==========================================
# 10. DISPLAY VALIDATION RESULTS
# ==========================================

print("\n========== VALIDATION RESULTS ==========")

print(summary_df.to_string(index=False))

print("\n========== FINAL SUMMARY ==========")

print("Total records:", len(df))

print(
    "Records with at least one issue:",
    int(all_flags.sum())
)

print("\nSummary report:")
print(summary_file)

print("\nAnomaly report:")
print(anomalies_file)

print("\nCorrected financial validation completed.")
