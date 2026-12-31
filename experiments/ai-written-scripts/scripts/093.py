# packages: statsmodels pandas numpy
# task: regression and ARIMA forecasting
import numpy as np
import pandas as pd
import statsmodels.api as sm
import statsmodels.formula.api as smf
from statsmodels.tsa.arima.model import ARIMA
from statsmodels.tsa.seasonal import seasonal_decompose
from statsmodels.tsa.stattools import adfuller

rng = np.random.default_rng(0)
df = pd.DataFrame({"ads": rng.uniform(0, 100, 200), "price": rng.uniform(5, 15, 200)})
df["sales"] = 50 + 0.8 * df["ads"] - 3 * df["price"] + rng.normal(0, 5, 200)

model = smf.ols("sales ~ ads + price", data=df).fit()
print(model.summary())
print(model.params)

X = sm.add_constant(df[["ads"]])
print(sm.OLS(df["sales"], X).fit().rsquared)

idx = pd.date_range("2018-01-01", periods=72, freq="MS")
series = pd.Series(np.linspace(10, 40, 72) + 5 * np.sin(np.arange(72) * np.pi / 6) + rng.normal(0, 1, 72), idx)

print("ADF p-value:", adfuller(series)[1])
decomp = seasonal_decompose(series, model="additive", period=12)
print(decomp.seasonal.head(12).round(2))

fit = ARIMA(series, order=(1, 1, 1), seasonal_order=(1, 0, 0, 12)).fit()
forecast = fit.get_forecast(steps=6)
print(forecast.predicted_mean.round(2))
print(forecast.conf_int().round(2))
print("AIC:", fit.aic)
