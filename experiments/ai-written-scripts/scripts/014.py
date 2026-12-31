# packages: pandas numpy
# task: time series resampling and rolling averages
import numpy as np
import pandas as pd

rng = np.random.default_rng(0)
idx = pd.date_range("2024-01-01", periods=24 * 120, freq="h")
ts = pd.Series(
    100 + np.sin(np.arange(len(idx)) * 2 * np.pi / 24) * 10 + rng.normal(0, 3, len(idx)),
    index=idx,
    name="load",
)

daily = ts.resample("D").agg(["mean", "min", "max"])
monthly = ts.resample("ME").sum()
weekly = ts.resample("W").mean()

daily["rolling7"] = daily["mean"].rolling(7, min_periods=1).mean()
daily["ewm"] = daily["mean"].ewm(span=10).mean()
daily["change"] = daily["mean"].pct_change()

gappy = ts.copy()
gappy.iloc[50:60] = np.nan
filled = gappy.interpolate(method="time")

local = ts.tz_localize("UTC").tz_convert("Europe/Paris")
by_hour = ts.groupby(ts.index.hour).mean()

print(daily.head(10).round(2))
print(monthly.round(0))
print(weekly.head())
print("missing after fill:", filled.isna().sum())
print(local.head(3))
print("peak hour:", by_hour.idxmax())
