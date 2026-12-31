# packages: scikit-learn pandas numpy
# task: classification pipeline with preprocessing
import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestClassifier
from sklearn.impute import SimpleImputer
from sklearn.metrics import classification_report, confusion_matrix, roc_auc_score
from sklearn.model_selection import cross_val_score, train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

rng = np.random.default_rng(0)
n = 500
X = pd.DataFrame({"age": rng.integers(18, 70, n).astype(float),
                  "income": rng.normal(50, 15, n),
                  "city": rng.choice(["a", "b", "c"], n)})
y = ((X["income"] + X["age"] * 0.5 + rng.normal(0, 8, n)) > 72).astype(int)
X.loc[rng.choice(n, 30, replace=False), "age"] = np.nan

numeric = Pipeline([("impute", SimpleImputer(strategy="median")), ("scale", StandardScaler())])
pre = ColumnTransformer([
    ("num", numeric, ["age", "income"]),
    ("cat", OneHotEncoder(handle_unknown="ignore", sparse_output=False), ["city"]),
])
model = Pipeline([("pre", pre), ("clf", RandomForestClassifier(n_estimators=100, random_state=0))])

X_train, X_test, y_train, y_test = train_test_split(X, y, stratify=y, random_state=0)
model.fit(X_train, y_train)
pred = model.predict(X_test)
print(classification_report(y_test, pred))
print(confusion_matrix(y_test, pred))
print("auc:", roc_auc_score(y_test, model.predict_proba(X_test)[:, 1]))
print("cv:", cross_val_score(model, X, y, cv=5).mean())
print(model.named_steps["pre"].get_feature_names_out())
