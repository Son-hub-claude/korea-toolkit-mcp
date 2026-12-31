# packages: polars
# task: data analysis with Polars
from datetime import date

import polars as pl

df = pl.DataFrame({
    "name": ["ann", "bob", "cat", "dan", "eve", "fay"],
    "team": ["a", "b", "a", "b", "a", "c"],
    "salary": [100, 90, 120, None, 95, 110],
    "hired": [date(2020, 1, 1), date(2019, 5, 3), date(2021, 7, 9),
              date(2018, 2, 2), date(2022, 3, 3), date(2020, 8, 8)],
})

df = df.with_columns(
    pl.col("salary").fill_null(pl.col("salary").median()),
    pl.col("hired").dt.year().alias("year"),
    pl.col("name").str.to_titlecase(),
)

summary = (
    df.group_by("team")
    .agg(pl.len().alias("n"), pl.col("salary").mean().alias("avg"), pl.col("name").sort())
    .sort("avg", descending=True)
)
print(summary)

ranked = df.with_columns(
    rank=pl.col("salary").rank(descending=True).over("team"),
    level=pl.when(pl.col("salary") > 100).then(pl.lit("high")).otherwise(pl.lit("normal")),
)
print(ranked)

lazy = df.lazy().filter(pl.col("year") >= 2020).select("name", "salary")
print(lazy.explain())
print(lazy.collect())

managers = pl.DataFrame({"team": ["a", "b"], "manager": ["mo", "ny"]})
print(df.join(managers, on="team", how="left"))
print(df.pivot(on="team", index="year", values="salary", aggregate_function="sum"))
df.write_csv("staff.csv")
print(pl.read_csv("staff.csv", try_parse_dates=True).describe())
