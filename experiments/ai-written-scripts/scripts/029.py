# packages: pyarrow
# task: write and query Parquet files
from datetime import date

import pyarrow as pa
import pyarrow.compute as pc
import pyarrow.csv as pacsv
import pyarrow.dataset as ds
import pyarrow.parquet as pq

table = pa.table({
    "city": ["paris", "lyon", "paris", "nice", "lyon"],
    "sales": pa.array([100, 80, 120, 60, 90], type=pa.int64()),
    "day": [date(2024, 1, d) for d in range(1, 6)],
})
print(table.schema)

pq.write_table(table, "sales.parquet", compression="zstd")
loaded = pq.read_table("sales.parquet", columns=["city", "sales"], filters=[("sales", ">", 70)])
print(loaded.to_pydict())

grouped = table.group_by("city").aggregate([("sales", "sum"), ("sales", "mean")])
print(grouped.sort_by([("sales_sum", "descending")]).to_pylist())

doubled = table.append_column("double", pc.multiply(table["sales"], 2))
print(doubled.filter(pc.equal(doubled["city"], "paris")).num_rows)

pq.write_to_dataset(table, root_path="sales_ds", partition_cols=["city"])
dataset = ds.dataset("sales_ds", format="parquet", partitioning="hive")
print(dataset.to_table(filter=ds.field("city") == "lyon").to_pydict())

pacsv.write_csv(table, "sales.csv")
print(pacsv.read_csv("sales.csv").num_rows)
print(pq.ParquetFile("sales.parquet").metadata)
