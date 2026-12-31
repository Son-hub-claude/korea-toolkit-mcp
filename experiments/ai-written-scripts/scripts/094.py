# packages: prophet pandas numpy
# task: forecast daily data with Prophet
import logging

import numpy as np
import pandas as pd
from prophet import Prophet
from prophet.serialize import model_from_json, model_to_json

logging.getLogger("cmdstanpy").setLevel(logging.WARNING)

rng = np.random.default_rng(0)
ds = pd.date_range("2022-01-01", periods=730, freq="D")
y = (
    100
    + np.arange(730) * 0.05
    + 10 * np.sin(2 * np.pi * ds.dayofyear / 365.25)
    + np.where(ds.dayofweek >= 5, 8, 0)
    + rng.normal(0, 2, 730)
)
df = pd.DataFrame({"ds": ds, "y": y})

model = Prophet(weekly_seasonality=True, yearly_seasonality=True, daily_seasonality=False,
                changepoint_prior_scale=0.05)
model.add_seasonality(name="monthly", period=30.5, fourier_order=3)
model.fit(df)

future = model.make_future_dataframe(periods=30)
forecast = model.predict(future)
print(forecast[["ds", "yhat", "yhat_lower", "yhat_upper"]].tail(10))

mae = (forecast["yhat"][:730] - df["y"]).abs().mean()
print("in-sample MAE:", round(mae, 2))

with open("prophet.json", "w") as fh:
    fh.write(model_to_json(model))
with open("prophet.json") as fh:
    restored = model_from_json(fh.read())
print(restored.predict(future.tail(3))["yhat"].round(2).tolist())
