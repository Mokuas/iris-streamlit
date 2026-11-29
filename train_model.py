import csv
from pathlib import Path

import joblib
from sklearn.datasets import load_iris
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, confusion_matrix
from sklearn.model_selection import train_test_split


PROJECT_ROOT = Path(__file__).resolve().parent
DATA_PATH = PROJECT_ROOT / "data" / "iris.csv"
MODEL_PATH = PROJECT_ROOT / "model.joblib"

FEATURE_NAMES = [
    "sepal length (cm)",
    "sepal width (cm)",
    "petal length (cm)",
    "petal width (cm)",
]


def load_local_iris():
    with DATA_PATH.open(newline="", encoding="utf-8") as csv_file:
        reader = csv.reader(csv_file)
        header = next(reader)
        target_names = header[2:5]

        X = []
        y = []
        for row in reader:
            if not row:
                continue
            X.append([float(value) for value in row[:4]])
            y.append(int(row[4]))

    return X, y, target_names


def main():
    if DATA_PATH.is_file():
        X, y, target_names = load_local_iris()
        print("Dataset:", DATA_PATH)
    else:
        iris = load_iris()
        X = iris.data.tolist()
        y = iris.target.tolist()
        target_names = iris.target_names.tolist()
        print("Dataset: scikit-learn built-in Iris dataset")

    print("Samples:", len(X))
    print("Features:", len(X[0]))
    print("Feature Names:", FEATURE_NAMES)
    print("Class Names:", target_names)

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )
    print("Train samples:", len(X_train))
    print("Test samples:", len(X_test))

    model = LogisticRegression(max_iter=200)
    model.fit(X_train, y_train)
    y_pred = model.predict(X_test)

    print("Actual:", y_test[:10])
    print("Predicted:", y_pred[:10].tolist())

    accuracy = accuracy_score(y_test, y_pred)
    print("Test Accuracy:", accuracy)
    print("Confusion Matrix:\n", confusion_matrix(y_test, y_pred))

    joblib.dump(model, MODEL_PATH)
    print("Model saved:", MODEL_PATH.exists())

    loaded_model = joblib.load(MODEL_PATH)
    loaded_accuracy = accuracy_score(y_test, loaded_model.predict(X_test))
    print("Original accuracy:", accuracy)
    print("Loaded accuracy:", loaded_accuracy)


if __name__ == "__main__":
    main()
