# packages: mlflow scikit-learn
# task: track experiments with MLflow
import mlflow
import mlflow.sklearn
from mlflow.tracking import MlflowClient
from sklearn.datasets import load_iris
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, f1_score
from sklearn.model_selection import train_test_split

mlflow.set_tracking_uri("sqlite:///mlflow.db")
mlflow.set_experiment("iris-demo")

X, y = load_iris(return_X_y=True)
X_train, X_test, y_train, y_test = train_test_split(X, y, random_state=0)

for C in [0.01, 0.1, 1.0]:
    with mlflow.start_run(run_name=f"C={C}"):
        model = LogisticRegression(C=C, max_iter=500).fit(X_train, y_train)
        pred = model.predict(X_test)
        mlflow.log_param("C", C)
        mlflow.log_metrics({"accuracy": accuracy_score(y_test, pred),
                            "f1": f1_score(y_test, pred, average="macro")})
        mlflow.set_tag("stage", "dev")
        info = mlflow.sklearn.log_model(model, name="model", input_example=X_test[:2])

runs = mlflow.search_runs(order_by=["metrics.accuracy DESC"])
print(runs[["run_id", "params.C", "metrics.accuracy"]])

loaded = mlflow.sklearn.load_model(info.model_uri)
print(loaded.predict(X_test[:5]))
client = MlflowClient()
print(client.get_experiment_by_name("iris-demo").experiment_id)
