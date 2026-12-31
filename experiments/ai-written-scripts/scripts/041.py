# packages: scikit-learn numpy joblib
# task: regression with model selection
import joblib
import numpy as np
from sklearn.datasets import make_regression
from sklearn.ensemble import HistGradientBoostingRegressor
from sklearn.linear_model import Lasso, Ridge
from sklearn.metrics import mean_absolute_error, r2_score, root_mean_squared_error
from sklearn.model_selection import GridSearchCV, KFold, cross_validate, train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

X, y = make_regression(n_samples=400, n_features=10, n_informative=6, noise=12, random_state=1)
X_tr, X_te, y_tr, y_te = train_test_split(X, y, test_size=0.25, random_state=1)
cv = KFold(n_splits=5, shuffle=True, random_state=1)

for name, est in [("ridge", Ridge()), ("lasso", Lasso()), ("hgb", HistGradientBoostingRegressor())]:
    scores = cross_validate(make_pipeline(StandardScaler(), est), X_tr, y_tr, cv=cv,
                            scoring=["r2", "neg_mean_absolute_error"])
    print(name, scores["test_r2"].mean().round(3), -scores["test_neg_mean_absolute_error"].mean())

grid = GridSearchCV(make_pipeline(StandardScaler(), Ridge()),
                    {"ridge__alpha": np.logspace(-3, 2, 8)}, cv=cv,
                    scoring="neg_root_mean_squared_error", n_jobs=-1)
grid.fit(X_tr, y_tr)
pred = grid.predict(X_te)
print("best:", grid.best_params_)
print("rmse:", root_mean_squared_error(y_te, pred))
print("mae:", mean_absolute_error(y_te, pred))
print("r2:", r2_score(y_te, pred))
joblib.dump(grid.best_estimator_, "ridge.joblib")
print(joblib.load("ridge.joblib").predict(X_te[:3]))
