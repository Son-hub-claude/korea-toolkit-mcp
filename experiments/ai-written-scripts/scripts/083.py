# packages: lightgbm scikit-learn numpy
# task: LightGBM regression
import lightgbm as lgb
import numpy as np
from sklearn.datasets import make_regression
from sklearn.metrics import mean_squared_error
from sklearn.model_selection import train_test_split

X, y = make_regression(n_samples=1500, n_features=15, noise=10, random_state=0)
X_train, X_test, y_train, y_test = train_test_split(X, y, random_state=0)

train_data = lgb.Dataset(X_train, label=y_train)
valid_data = lgb.Dataset(X_test, label=y_test, reference=train_data)

params = {
    "objective": "regression",
    "metric": "rmse",
    "learning_rate": 0.05,
    "num_leaves": 31,
    "feature_fraction": 0.9,
    "verbosity": -1,
}
history = {}
booster = lgb.train(
    params,
    train_data,
    num_boost_round=400,
    valid_sets=[valid_data],
    callbacks=[lgb.early_stopping(20), lgb.log_evaluation(50), lgb.record_evaluation(history)],
)
pred = booster.predict(X_test, num_iteration=booster.best_iteration)
print("rmse:", np.sqrt(mean_squared_error(y_test, pred)))
print("importance:", booster.feature_importance(importance_type="gain").round(0))
booster.save_model("lgb.txt")
print(lgb.Booster(model_file="lgb.txt").predict(X_test[:3]))

sk = lgb.LGBMRegressor(n_estimators=100, verbose=-1).fit(X_train, y_train)
print("sklearn r2:", sk.score(X_test, y_test))
