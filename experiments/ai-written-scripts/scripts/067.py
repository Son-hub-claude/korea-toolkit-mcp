# packages: duckdb pandas
# task: analytics queries with DuckDB
import duckdb
import pandas as pd

con = duckdb.connect()
con.execute("CREATE TABLE sales (day DATE, region VARCHAR, amount DOUBLE)")
con.execute("""
INSERT INTO sales
SELECT DATE '2024-01-01' + CAST(i AS INTEGER), ['north','south','east'][1 + i % 3], (i * 37 % 100) + 10
FROM range(90) t(i)
""")

print(con.sql("SELECT region, SUM(amount) total, AVG(amount) avg FROM sales GROUP BY ALL ORDER BY total DESC"))

top = con.execute("""
    SELECT region, day, amount FROM sales
    QUALIFY row_number() OVER (PARTITION BY region ORDER BY amount DESC) <= 2
""").fetchall()
print(top)

regions = pd.DataFrame({"region": ["north", "south", "east"], "manager": ["ann", "bo", "cy"]})
joined = con.sql("SELECT * FROM sales JOIN regions USING (region)").df()
print(joined.head())

con.execute("COPY sales TO 'sales.parquet' (FORMAT parquet)")
print(con.sql("SELECT COUNT(*) FROM 'sales.parquet'").fetchone()[0])

monthly = con.sql("SELECT date_trunc('month', day) AS m, SUM(amount) s FROM sales GROUP BY m ORDER BY m")
print(monthly.fetchdf())

print(con.execute("SELECT * FROM sales WHERE region = ? AND amount > ? LIMIT 3", ["east", 50]).fetchall())
rel = con.table("sales").filter("amount > 80").aggregate("region, count(*) AS n")
print(rel.order("n DESC").fetchall())
con.close()
