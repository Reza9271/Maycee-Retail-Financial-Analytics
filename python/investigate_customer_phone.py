
import csv
from pathlib import Path
from datetime import date

import pyarrow.parquet as pq


# ==========================================
# STEP 1.3.1
# CUSTOMER PHONE MISSING INVESTIGATION
# ==========================================

PROJECT_ROOT = Path("C:/Financial_Analytics_Project")

CUSTOMER_PATH = (
    PROJECT_ROOT
    / "01_data/raw/maycee-retail-dataset/data/customers"
)

REPORT_PATH = (
    PROJECT_ROOT
    / "reports/data_understanding"
)

REPORT_PATH.mkdir(parents=True, exist_ok=True)


# ==========================================
# 1. DEFINE OUTAGE PERIOD
# ==========================================

OUTAGE_START = date(2018, 7, 1)
OUTAGE_END = date(2018, 9, 30)


# ==========================================
# 2. LOAD CUSTOMER DATA
# ==========================================

parquet_files = list(
    CUSTOMER_PATH.rglob("*.parquet")
)

if not parquet_files:
    raise FileNotFoundError(
        "Customers Parquet file not found."
    )

table = pq.read_table(parquet_files)

phone_values = table["phone"].to_pylist()

created_values = table["created_at"].to_pylist()

total_customers = len(phone_values)


# ==========================================
# 3. INITIALIZE COUNTERS
# ==========================================

missing_phone_total = 0

outage_customers = 0
outage_missing_phone = 0
outage_phone_available = 0

outside_customers = 0
outside_missing_phone = 0
outside_phone_available = 0

unknown_date_customers = 0
unknown_date_missing_phone = 0


# ==========================================
# 4. ANALYZE EACH CUSTOMER
# ==========================================

for phone, created_at in zip(
    phone_values,
    created_values
):

    phone_missing = phone is None

    if phone_missing:
        missing_phone_total += 1

    # Handle missing registration dates
    if created_at is None:

        unknown_date_customers += 1

        if phone_missing:
            unknown_date_missing_phone += 1

        continue

    # Parse registration date
    try:

        registration_date = date.fromisoformat(
            str(created_at).strip()[:10]
        )

    except ValueError:

        print(
            "Unrecognized date format:",
            created_at
        )

        continue

    # Check whether customer registered
    # during the documented outage

    if OUTAGE_START <= registration_date <= OUTAGE_END:

        outage_customers += 1

        if phone_missing:
            outage_missing_phone += 1
        else:
            outage_phone_available += 1

    else:

        outside_customers += 1

        if phone_missing:
            outside_missing_phone += 1
        else:
            outside_phone_available += 1


# ==========================================
# 5. CALCULATE MISSING RATES
# ==========================================

def calculate_rate(missing, total):

    if total == 0:
        return 0

    return round(missing / total * 100, 2)


overall_rate = calculate_rate(
    missing_phone_total,
    total_customers
)

outage_rate = calculate_rate(
    outage_missing_phone,
    outage_customers
)

outside_rate = calculate_rate(
    outside_missing_phone,
    outside_customers
)


# ==========================================
# 6. DISPLAY RESULTS
# ==========================================

print("\n================================")
print("CUSTOMER PHONE INVESTIGATION")
print("================================")

print("\nOVERALL CUSTOMERS")

print("Total customers:", total_customers)

print("Missing phones:", missing_phone_total)

print("Missing rate:", overall_rate, "%")


print("\nDURING OUTAGE PERIOD")

print("Total customers:", outage_customers)

print("Missing phones:", outage_missing_phone)

print("Available phones:", outage_phone_available)

print("Missing rate:", outage_rate, "%")


print("\nOUTSIDE OUTAGE PERIOD")

print("Total customers:", outside_customers)

print("Missing phones:", outside_missing_phone)

print("Available phones:", outside_phone_available)

print("Missing rate:", outside_rate, "%")


print("\nUNKNOWN REGISTRATION DATE")

print("Customers:", unknown_date_customers)

print("Missing phones:", unknown_date_missing_phone)


# ==========================================
# 7. EXPORT SUMMARY REPORT
# ==========================================

summary = [

    {
        "group": "Overall",
        "total_customers": total_customers,
        "missing_phone": missing_phone_total,
        "available_phone": (
            total_customers - missing_phone_total
        ),
        "missing_rate": overall_rate
    },

    {
        "group": "During outage",
        "total_customers": outage_customers,
        "missing_phone": outage_missing_phone,
        "available_phone": outage_phone_available,
        "missing_rate": outage_rate
    },

    {
        "group": "Outside outage",
        "total_customers": outside_customers,
        "missing_phone": outside_missing_phone,
        "available_phone": outside_phone_available,
        "missing_rate": outside_rate
    },

    {
        "group": "Unknown registration date",
        "total_customers": unknown_date_customers,
        "missing_phone": unknown_date_missing_phone,
        "available_phone": (
            unknown_date_customers
            - unknown_date_missing_phone
        ),
        "missing_rate": calculate_rate(
            unknown_date_missing_phone,
            unknown_date_customers
        )
    }
]

output_file = (
    REPORT_PATH
    / "customer_phone_investigation.csv"
)

with open(
    output_file,
    "w",
    newline="",
    encoding="utf-8-sig"
) as file:

    writer = csv.DictWriter(
        file,
        fieldnames=summary[0].keys()
    )

    writer.writeheader()
    writer.writerows(summary)


# ==========================================
# 8. FINAL CHECKS
# ==========================================

print("\n================================")
print("FINAL VALIDATION")
print("================================")

print(
    "Customer groups total:",
    outage_customers
    + outside_customers
    + unknown_date_customers
)

print(
    "Phone missing total:",
    outage_missing_phone
    + outside_missing_phone
    + unknown_date_missing_phone
)

print("\nReport saved at:")

print(output_file)
