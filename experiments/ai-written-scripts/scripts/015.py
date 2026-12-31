# packages: pandas numpy
# task: group, pivot and reshape sales data
import numpy as np
import pandas as pd

rng = np.random.default_rng(1)
df = pd.DataFrame({
    "region": rng.choice(["north", "south", "east"], 200),
    "product": rng.choice(["apple", "banana"], 200),
    "quarter": rng.choice(["Q1", "Q2", "Q3", "Q4"], 200),
    "units": rng.integers(1, 50, 200),
    "price": rng.uniform(0.5, 3.0, 200).round(2),
})
df["revenue"] = df["units"] * df["price"]

summary = df.groupby(["region", "product"], as_index=False).agg(
    total=("revenue", "sum"), avg_units=("units", "mean"), orders=("units", "count")
)
print(summary.round(2))

pivot = df.pivot_table(index="region", columns="quarter", values="revenue",
                       aggfunc="sum", margins=True, fill_value=0)
print(pivot.round(1))

long = pivot.drop("All").drop(columns="All").reset_index().melt(
    id_vars="region", var_name="quarter", value_name="revenue")
print(long.head())

wide = df.groupby(["region", "quarter"])["units"].sum().unstack()
print(wide.stack().head())

df["share"] = df["revenue"] / df.groupby("region")["revenue"].transform("sum")
top = df.sort_values("revenue", ascending=False).groupby("region").head(2)
print(top[["region", "revenue", "share"]])
print(pd.crosstab(df["region"], df["product"], normalize="index").round(2))
