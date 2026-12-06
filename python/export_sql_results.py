
from pathlib import Path
from getpass import getpass

import pymysql
import sqlparse
import re

from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill


# ==========================================
# 1. PROJECT DIRECTORIES
# ==========================================

BASE_DIR = Path(__file__).resolve().parents[1]

SQL_DIR = BASE_DIR / "sql"
EXCEL_DIR = BASE_DIR / "excel"

EXCEL_DIR.mkdir(parents=True, exist_ok=True)


# ==========================================
# 2. SELECT SQL FILES
# ==========================================

sql_files = [
    "08_regional_performance.sql",
    "09_channel_analysis.sql",
    "11_returns_analysis.sql"
]


# ==========================================
# 3. DEFINE EXCEL OUTPUT FILE
# ==========================================

output_file = (
    EXCEL_DIR / "Regional_Channel_Returns_Analysis.xlsx"
)


# ==========================================
# 4. CHECK SQL FILES
# ==========================================

for file_name in sql_files:

    if not (SQL_DIR / file_name).is_file():

        raise FileNotFoundError(
            f"SQL file not found: {SQL_DIR / file_name}"
        )


# ==========================================
# 5. MYSQL CONNECTION
# ==========================================

print("Connecting to MySQL...")

connection = pymysql.connect(
    host="localhost",
    port=3306,
    user=input("MySQL username: "),
    password=getpass("MySQL password: "),
    database="financial_analytics"
)

print("MySQL connection successful!")


# ==========================================
# 6. CREATE EXCEL WORKBOOK
# ==========================================

workbook = Workbook()

workbook.remove(workbook.active)

workbook.properties.title = (
    "Regional, Channel and Returns Analysis"
)

workbook.properties.description = (
    "Maycee Retail - Synthetic Data"
)

total_queries = 0


# ==========================================
# 7. EXECUTE SQL FILES
# ==========================================

try:

    with connection.cursor() as cursor:

        cursor.execute("START TRANSACTION READ ONLY")

        for file_name in sql_files:

            sql_file = SQL_DIR / file_name

            print(f"\nProcessing: {file_name}")
            print("-" * 50)

            sql_content = sql_file.read_text(
                encoding="utf-8-sig"
            )

            queries = sqlparse.split(sql_content)

            prefix = sql_file.stem.split("_")[0]

            for index, query in enumerate(
                queries, start=1
            ):

                if not query.strip():
                    continue

                statement = sqlparse.parse(query)[0]

                if statement.get_type() != "SELECT":
                    continue


                # Execute SQL query

                cursor.execute(query)

                if cursor.description is None:
                    continue

                columns = [
                    column[0]
                    for column in cursor.description
                ]

                rows = cursor.fetchall()


                # ==================================
                # 8. GENERATE WORKSHEET NAME
                # ==================================

                match = re.match(
                    r"\s*--\s*(.+)", query
                )

                title = (
                    match.group(1).strip()
                    if match
                    else "Query"
                )

                sheet_name = f"{prefix}_{index}_{title}"

                sheet_name = re.sub(
                    r'[\\/*?:\[\]]', "_", sheet_name
                )[:31]


                # ==================================
                # 9. CREATE WORKSHEET
                # ==================================

                worksheet = workbook.create_sheet(
                    title=sheet_name
                )

                worksheet.append(columns)

                for row in rows:
                    worksheet.append(row)


                # ==================================
                # 10. FORMAT HEADERS
                # ==================================

                for cell in worksheet[1]:

                    cell.font = Font(
                        bold=True,
                        color="FFFFFF"
                    )

                    cell.fill = PatternFill(
                        fill_type="solid",
                        fgColor="17365D"
                    )


                # ==================================
                # 11. FREEZE HEADERS AND ADD FILTERS
                # ==================================

                worksheet.freeze_panes = "A2"

                worksheet.auto_filter.ref = (
                    worksheet.dimensions
                )


                # ==================================
                # 12. ADJUST COLUMN WIDTHS
                # ==================================

                for column in worksheet.columns:

                    max_length = max(
                        len(str(cell.value))
                        if cell.value is not None
                        else 0
                        for cell in column
                    )

                    worksheet.column_dimensions[
                        column[0].column_letter
                    ].width = min(max_length + 3, 45)


                # ==================================
                # 13. SET WORKSHEET TAB COLORS
                # ==================================

                tab_colors = {
                    "08": "4472C4",
                    "09": "70AD47",
                    "11": "ED7D31"
                }

                worksheet.sheet_properties.tabColor = (
                    tab_colors.get(prefix, "808080")
                )

                total_queries += 1

                print(
                    f"Exported: {worksheet.title} "
                    f"({len(rows)} rows)"
                )


    # ==========================================
    # 14. SAVE EXCEL WORKBOOK
    # ==========================================

    if total_queries == 0:

        raise ValueError(
            "No SELECT results found."
        )

    workbook.save(output_file)


    # ==========================================
    # 15. PRINT FINAL SUMMARY
    # ==========================================

    print("\n" + "=" * 50)

    print("Export completed successfully!")

    print(f"SQL files processed: {len(sql_files)}")

    print(f"Total queries exported: {total_queries}")

    print(f"Total Excel sheets: {len(workbook.sheetnames)}")

    print(f"Output: {output_file}")

    print("=" * 50)


finally:

    connection.close()

    print("MySQL connection closed.")
