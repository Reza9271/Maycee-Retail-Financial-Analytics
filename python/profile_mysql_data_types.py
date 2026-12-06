
import pandas as pd
from pathlib import Path
from decimal import Decimal


# ==========================================
# STEP 2.2
# DATA TYPE AND LENGTH PROFILING
# ==========================================

PROJECT_ROOT = Path("C:/Financial_Analytics_Project")

DATA_PATH = (
    PROJECT_ROOT
    / "01_data/raw/maycee-retail-dataset/data"
)

REPORT_PATH = (
    PROJECT_ROOT
    / "reports/database_design"
)

REPORT_PATH.mkdir(parents=True, exist_ok=True)


# ==========================================
# 1. PREPARE REPORT
# ==========================================

results = []

table_dirs = sorted(
    p for p in DATA_PATH.iterdir()
    if p.is_dir()
)

print("\n========== DATA TYPE PROFILING ==========")


# ==========================================
# 2. LOAD EACH TABLE
# ==========================================

for table_dir in table_dirs:

    table_name = table_dir.name

    files = sorted(
        table_dir.rglob("*.parquet")
    )

    if not files:
        continue

    df = pd.concat(
        [pd.read_parquet(file) for file in files],
        ignore_index=True
    )

    print(f"\nInspecting table: {table_name}")


    # ======================================
    # 3. PROFILE EACH COLUMN
    # ======================================

    for column in df.columns:

        series = df[column]

        non_null = series.dropna()

        data_type = str(series.dtype)

        max_length = None
        min_value = None
        max_value = None
        max_decimal_places = None
        sample_value = None

        suggested_type = "REVIEW"

        date_parse_failures = None


        # ==================================
        # 4. BOOLEAN COLUMNS
        # ==================================

        if pd.api.types.is_bool_dtype(series):

            suggested_type = "BOOLEAN"


        # ==================================
        # 5. INTEGER COLUMNS
        # ==================================

        elif pd.api.types.is_integer_dtype(series):

            if not non_null.empty:

                min_value = int(non_null.min())
                max_value = int(non_null.max())

                if (
                    min_value >= -2147483648
                    and max_value <= 2147483647
                ):

                    suggested_type = "INT"

                else:

                    suggested_type = "BIGINT"


        # ==================================
        # 6. FLOATING POINT COLUMNS
        # ==================================

        elif pd.api.types.is_float_dtype(series):

            if not non_null.empty:

                min_value = float(non_null.min())
                max_value = float(non_null.max())

                max_decimal_places = max(
                    max(
                        0,
                        -Decimal(str(value))
                        .normalize()
                        .as_tuple()
                        .exponent
                    )
                    for value in non_null
                    if pd.notna(value)
                )

            suggested_type = "DECIMAL - REVIEW PRECISION"


        # ==================================
        # 7. TEXT COLUMNS
        # ==================================

        elif (
            pd.api.types.is_string_dtype(series)
            or pd.api.types.is_object_dtype(series)
        ):

            text_values = non_null.astype(str)

            if not text_values.empty:

                max_length = int(
                    text_values.str.len().max()
                )

                # Check UUID format
                uuid_pattern = (
                    r"[0-9a-fA-F]{8}-"
                    r"[0-9a-fA-F]{4}-"
                    r"[0-9a-fA-F]{4}-"
                    r"[0-9a-fA-F]{4}-"
                    r"[0-9a-fA-F]{12}"
                )

                is_uuid = (
                    text_values
                    .str.fullmatch(uuid_pattern)
                    .all()
                )

                # Identify possible date columns
                date_candidate = (
                    "date" in column.lower()
                    or column.lower().endswith("_at")
                )

                if is_uuid:

                    suggested_type = "CHAR(36)"

                elif date_candidate:

                    parsed = pd.to_datetime(
                        text_values,
                        format="ISO8601",
                        errors="coerce"
                    )

                    date_parse_failures = int(
                        parsed.isna().sum()
                    )

                    if date_parse_failures == 0:

                        date_only = (
                            text_values
                            .str.fullmatch(
                                r"\d{4}-\d{2}-\d{2}"
                            )
                            .all()
                        )

                        if date_only:

                            suggested_type = "DATE"

                        else:

                            suggested_type = "DATETIME - REVIEW"

                    else:

                        suggested_type = "DATE FORMAT - REVIEW"

                elif max_length <= 50:

                    suggested_type = "VARCHAR(50)"

                elif max_length <= 100:

                    suggested_type = "VARCHAR(100)"

                elif max_length <= 255:

                    suggested_type = "VARCHAR(255)"

                else:

                    suggested_type = "TEXT"


        # ==================================
        # 8. SAVE COLUMN PROFILE
        # ==================================

        results.append({

            "table_name": table_name,

            "column_name": column,

            "current_data_type": data_type,

            "total_rows": len(series),

            "null_count": int(series.isna().sum()),

            "unique_values": int(
                series.nunique(dropna=True)
            ),

            "max_text_length": max_length,

            "minimum_value": min_value,

            "maximum_value": max_value,

            "observed_decimal_places":
                max_decimal_places,

            "date_parse_failures":
                date_parse_failures,

            "suggested_mysql_type":
                suggested_type

        })

        print(
            f"{column:25} "
            f"{data_type:12} "
            f"-> {suggested_type}"
        )


# ==========================================
# 9. EXPORT REPORT
# ==========================================

report = pd.DataFrame(results)

output_file = (
    REPORT_PATH
    / "mysql_data_type_profile.csv"
)

report.to_csv(
    output_file,
    index=False,
    encoding="utf-8-sig"
)


# ==========================================
# 10. FINAL SUMMARY
# ==========================================

print("\n========== FINAL SUMMARY ==========")

print(
    "Tables profiled:",
    report["table_name"].nunique()
)

print("Columns profiled:", len(report))

print("\nSuggested MySQL data types:")

print(
    report["suggested_mysql_type"]
    .value_counts()
    .to_string()
)

print("\nReport saved at:")

print(output_file)

print("\nData type profiling completed.")
