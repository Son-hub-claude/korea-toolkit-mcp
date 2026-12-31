# packages: optuna scikit-learn
# task: hyperparameter tuning with Optuna
import optuna
from sklearn.datasets import make_classification
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import cross_val_score
from sklearn.svm import SVC

X, y = make_classification(n_samples=300, n_features=12, random_state=0)


def objective(trial):
    name = trial.suggest_categorical("model", ["rf", "svc"])
    if name == "rf":
        clf = RandomForestClassifier(
            n_estimators=trial.suggest_int("n_estimators", 20, 100, step=20),
            max_depth=trial.suggest_int("max_depth", 2, 10),
            random_state=0,
        )
    else:
        clf = SVC(C=trial.suggest_float("C", 1e-2, 1e2, log=True),
                  gamma=trial.suggest_float("gamma", 1e-4, 1.0, log=True))
    return cross_val_score(clf, X, y, cv=3).mean()


optuna.logging.set_verbosity(optuna.logging.WARNING)
study = optuna.create_study(direction="maximize", sampler=optuna.samplers.TPESampler(seed=1),
                            storage="sqlite:///optuna.db", study_name="demo", load_if_exists=True)
study.optimize(objective, n_trials=25, timeout=40)

print("best value:", study.best_value)
print("best params:", study.best_params)
df = study.trials_dataframe()
print(df[["number", "value", "state"]].sort_values("value", ascending=False).head())
