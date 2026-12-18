
import pyarrow.parquet as pq
import sys

filename = sys.argv[1]

# Read Parquet metadata
parquet_file = pq.ParquetFile(filename)
schema = parquet_file.schema_arrow

print("\nFile:", filename)
print("Number of rows:", parquet_file.metadata.num_rows)
print("Number of row groups:", parquet_file.metadata.num_row_groups)
print("Number of columns:", len(schema))

print("\nColumns / Branches:")
print("-" * 80)

for field in schema:
    print(f"{field.name:60s} {field.type}")

print("-" * 80)
