
from pathlib import Path
import pyarrow.parquet as pq

base_path = Path(
    r"C:\Financial_Analytics_Project\01_data\raw\maycee-retail-dataset\data"
)

mysql_counts = {
    "brands": 37,
    "categories": 36,
    "customers": 3157,
    "date_dim": 1095,
    "districts": 35,
    "items": 420016,
    "products": 342,
    "promotions": 45,
    "regions": 8,
    "returns": 8762,
    "stores": 16,
    "suppliers": 20,
    "transactions": 164968
}

print(f"{'Table':<16}{'Parquet':>12}{'MySQL':>12}{'Difference':>12}{'Status':>12}")
print("-" * 64)

for table_name, mysql_count in mysql_counts.items():

    table_path = base_path / table_name
    parquet_files = list(table_path.rglob("*.parquet"))

    if not parquet_files:
        print(f"{table_name:<16} SOURCE NOT FOUND")
        continue

    parquet_count = sum(
        pq.ParquetFile(file).metadata.num_rows
        for file in parquet_files
    )

    difference = mysql_count - parquet_count

    status = "PASS" if difference == 0 else "FAIL"

    print(
        f"{table_name:<16}"
        f"{parquet_count:>12}"
        f"{mysql_count:>12}"
        f"{difference:>12}"
        f"{status:>12}"
    )
