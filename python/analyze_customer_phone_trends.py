
import csv
from pathlib import Path
from collections import defaultdict
from datetime import date

import pyarrow.parquet as pq
import matplotlib.pyplot as plt


# ==========================================
# STEP 1.3.2
# MONTHLY MISSING VALUES ANALYSIS
# ==========================================

PROJECT_ROOT = Path("C:/Financial_Analytics_Project")

DATA_PATH = (
    PROJECT_ROOT
    / "01_data/raw/maycee-retail-dataset/data/customers"
)

REPORT_PATH = (
    PROJECT_ROOT
    / "reports/data_understanding"
)

REPORT_PATH.mkdir(parents=True, exist_ok=True)


# ==========================================
# 1. LOAD CUSTOMER DATA
# ==========================================

parquet_files = list(DATA_PATH.rglob("*.parquet"))

if not parquet_files:
    raise FileNotFoundError("Customer data not found.")

table = pq.read_table(parquet_files)

phones = table["phone"].to_pylist()
dates = table["created_at"].to_pylist()

print("\n========== CUSTOMER PHONE TRENDS ==========")

print("Total customers:", len(phones))


# ==========================================
# 2. INITIALIZE GROUPS
# ==========================================

monthly_data = defaultdict(
    lambda: {"total": 0, "missing": 0}
)

yearly_data = defaultdict(
    lambda: {"total": 0, "missing": 0}
)

unknown_date = {"total": 0, "missing": 0}

invalid_date = {"total": 0, "missing": 0}


# ==========================================
# 3. GROUP CUSTOMERS BY MONTH AND YEAR
# ==========================================

for phone, created_at in zip(phones, dates):

    phone_missing = phone is None

    # Check missing registration date
    if created_at is None:

        unknown_date["total"] += 1

        if phone_missing:
            unknown_date["missing"] += 1

        continue

    # Convert registration date
    try:

        registration_date = date.fromisoformat(
            str(created_at).strip()[:10]
        )

    except ValueError:

        invalid_date["total"] += 1

        if phone_missing:
            invalid_date["missing"] += 1

        continue

    year = registration_date.year
    month = registration_date.month

    month_key = (year, month)

    # Monthly aggregation
    monthly_data[month_key]["total"] += 1

    if phone_missing:
        monthly_data[month_key]["missing"] += 1

    # Yearly aggregation
    yearly_data[year]["total"] += 1

    if phone_missing:
        yearly_data[year]["missing"] += 1


# ==========================================
# 4. CALCULATE MISSING RATES
# ==========================================

def calculate_rate(missing, total):

    if total == 0:
        return 0

    return round(missing / total * 100, 2)


# ==========================================
# 5. PREPARE MONTHLY REPORT
# ==========================================

monthly_report = []

for (year, month), values in sorted(monthly_data.items()):

    total = values["total"]
    missing = values["missing"]

    monthly_report.append({

        "year": year,
        "month": month,

        "period": f"{year}-{month:02d}",

        "total_customers": total,

        "missing_phone": missing,

        "available_phone": total - missing,

        "missing_rate_pct": calculate_rate(
            missing, total
        )
    })


# ==========================================
# 6. PREPARE YEARLY REPORT
# ==========================================

yearly_report = []

for year, values in sorted(yearly_data.items()):

    total = values["total"]
    missing = values["missing"]

    yearly_report.append({

        "year": year,

        "total_customers": total,

        "missing_phone": missing,

        "available_phone": total - missing,

        "missing_rate_pct": calculate_rate(
            missing, total
        )
    })


# ==========================================
# 7. EXPORT CSV REPORTS
# ==========================================

def export_csv(path, rows):

    if not rows:
        return

    with open(
        path,
        "w",
        newline="",
        encoding="utf-8-sig"
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=rows[0].keys()
        )

        writer.writeheader()
        writer.writerows(rows)


export_csv(
    REPORT_PATH / "customer_phone_monthly.csv",
    monthly_report
)

export_csv(
    REPORT_PATH / "customer_phone_yearly.csv",
    yearly_report
)


# ==========================================
# 8. DISPLAY MONTHLY RESULTS
# ==========================================

print("\n========== MONTHLY RESULTS ==========")

for row in monthly_report:

    print(
        f"{row['period']} | "
        f"Customers: {row['total_customers']:4} | "
        f"Missing: {row['missing_phone']:4} | "
        f"Rate: {row['missing_rate_pct']:6.2f}%"
    )


# ==========================================
# 9. DISPLAY YEARLY RESULTS
# ==========================================

print("\n========== YEARLY RESULTS ==========")

for row in yearly_report:

    print(
        f"{row['year']} | "
        f"Customers: {row['total_customers']:4} | "
        f"Missing: {row['missing_phone']:4} | "
        f"Rate: {row['missing_rate_pct']:6.2f}%"
    )


# ==========================================
# 10. UNKNOWN AND INVALID DATES
# ==========================================

print("\n========== DATE QUALITY ==========")

print("Unknown dates:", unknown_date["total"])
print("Missing phones with unknown dates:",
      unknown_date["missing"])

print("Invalid dates:", invalid_date["total"])
print("Missing phones with invalid dates:",
      invalid_date["missing"])


# ==========================================
# 11. CREATE MONTHLY TREND CHART
# ==========================================

if monthly_report:

    periods = [
        row["period"] for row in monthly_report
    ]

    rates = [
        row["missing_rate_pct"] for row in monthly_report
    ]

    x_positions = list(range(len(periods)))

    plt.figure(figsize=(15, 6))

    # Highlight documented outage months
    outage_positions = [
        i for i, row in enumerate(monthly_report)
        if row["year"] == 2018
        and 7 <= row["month"] <= 9
    ]

    if outage_positions:

        plt.axvspan(
            min(outage_positions) - 0.5,
            max(outage_positions) + 0.5,
            alpha=0.15,
            label="Documented outage period"
        )

    plt.plot(
        x_positions,
        rates,
        marker="o",
        linewidth=2
    )

    plt.title(
        "Monthly Missing Phone Rate - Customers",
        fontsize=14
    )

    plt.xlabel("Registration Month")
    plt.ylabel("Missing Phone Rate (%)")

    plt.xticks(
        x_positions,
        periods,
        rotation=60
    )

    plt.ylim(0, 105)

    plt.grid(True, alpha=0.3)

    plt.legend()

    plt.tight_layout()

    chart_path = (
        REPORT_PATH
        / "customer_phone_monthly_trend.png"
    )

    plt.savefig(
        chart_path,
        dpi=200,
        bbox_inches="tight"
    )

    plt.close()

    print("\nChart saved:", chart_path)


# ==========================================
# 12. FINAL VALIDATION
# ==========================================

monthly_total = sum(
    row["total_customers"] for row in monthly_report
)

monthly_missing = sum(
    row["missing_phone"] for row in monthly_report
)

print("\n========== FINAL VALIDATION ==========")

print(
    "Total customers:",
    monthly_total
    + unknown_date["total"]
    + invalid_date["total"]
)

print(
    "Total missing phones:",
    monthly_missing
    + unknown_date["missing"]
    + invalid_date["missing"]
)

print("\nReports exported successfully.")

print(REPORT_PATH)
