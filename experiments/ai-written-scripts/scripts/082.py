# packages: xgboost scikit-learn numpy
# task: train an XGBoost classifier with early stopping
import numpy as np
import xgboost as xgb
from sklearn.datasets import make_classification
from sklearn.metrics import accuracy_score, roc_auc_score
from sklearn.model_selection import train_test_split

X, y = make_classification(n_samples=2000, n_features=20, n_informative=8, random_state=42)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
X_train, X_val, y_train, y_val = train_test_split(X_train, y_train, test_size=0.2, random_state=42)

model = xgb.XGBClassifier(
    n_estimators=500,
    learning_rate=0.05,
    max_depth=4,
    subsample=0.8,
    colsample_bytree=0.8,
    eval_metric="logloss",
    early_stopping_rounds=20,
    random_state=42,
)
model.fit(X_train, y_train, eval_set=[(X_val, y_val)], verbose=False)

pred = model.predict(X_test)
proba = model.predict_proba(X_test)[:, 1]
print("best iteration:", model.best_iteration)
print("accuracy:", accuracy_score(y_test, pred))
print("auc:", roc_auc_score(y_test, proba))
top = np.argsort(model.feature_importances_)[::-1][:5]
print("top features:", top, model.feature_importances_[top].round(3))

model.save_model("xgb.json")
loaded = xgb.XGBClassifier()
loaded.load_model("xgb.json")
print((loaded.predict(X_test) == pred).all())

dtrain = xgb.DMatrix(X_train, label=y_train)
cv = xgb.cv({"objective": "binary:logistic", "max_depth": 3}, dtrain, num_boost_round=30, nfold=3)
print(cv.tail(3))
