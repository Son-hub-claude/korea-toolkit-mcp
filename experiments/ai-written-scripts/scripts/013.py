# packages: pandas numpy
# task: clean a messy CSV dataset
from io import StringIO

import numpy as np
import pandas as pd

raw = """ Name ,Age,Email,Salary,Joined
 alice ,30,ALICE@X.COM,"$50,000",2021-01-05
Bob,,bob@x.com,"$62,000",2020-03-10
bob,,bob@x.com,"$62,000",2020-03-10
Carol,200,carol(at)x.com,n/a,not a date
Dan,45,dan@x.com,"$71,500",2019-07-22
"""

df = pd.read_csv(StringIO(raw), na_values=["n/a"])
df.columns = df.columns.str.strip().str.lower()
df["name"] = df["name"].str.strip().str.title()
df["email"] = df["email"].str.lower()
df = df.drop_duplicates(subset=["email"], keep="first")

df["salary"] = pd.to_numeric(df["salary"].str.replace(r"[$,]", "", regex=True), errors="coerce")
df["joined"] = pd.to_datetime(df["joined"], errors="coerce")
df.loc[~df["age"].between(16, 100), "age"] = np.nan
df["age"] = df["age"].fillna(df["age"].median()).astype(int)
df["salary"] = df["salary"].fillna(df["salary"].mean())
df["valid_email"] = df["email"].str.match(r"^[^@\s]+@[^@\s]+\.\w+$")

print(df.dtypes)
print(df.to_string(index=False))
df.to_csv("clean.csv", index=False)
print("saved", len(df), "rows")
