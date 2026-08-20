from pathlib import Path
import json

import numpy as np
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    roc_auc_score,
    confusion_matrix,
    classification_report,
)

DATA_PATH = Path("data/processed/features.csv")
OUTPUT_PATH = Path("outputs/baseline_results.json")


def evaluate_model(name, model, X_train, X_test, y_train, y_test):
    model.fit(X_train, y_train)
    predictions = model.predict(X_test)

    probabilities = None
    if hasattr(model, "predict_proba"):
        probabilities = model.predict_proba(X_test)[:, 1]

    results = {
        "model": name,
        "accuracy": float(accuracy_score(y_test, predictions)),
        "precision": float(precision_score(y_test, predictions, zero_division=0)),
        "recall": float(recall_score(y_test, predictions, zero_division=0)),
        "f1": float(f1_score(y_test, predictions, zero_division=0)),
        "confusion_matrix": confusion_matrix(y_test, predictions).tolist(),
        "classification_report": classification_report(
            y_test,
            predictions,
            output_dict=True,
            zero_division=0,
        ),
    }

    if probabilities is not None:
        results["roc_auc"] = float(roc_auc_score(y_test, probabilities))

    return results


def main():
    df = pd.read_csv(DATA_PATH)

    metadata_columns = [
        "trace_id",
        "label",
        "label_id",
        "generator_family",
    ]

    feature_columns = [
        col for col in df.columns
        if col not in metadata_columns
    ]

    X = df[feature_columns]
    y = df["label_id"]

    # Fixed stratified holdout split.
    # Random seed is recorded for reproducibility.
    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.20,
        stratify=y,
        random_state=42,
    )

    models = {
        "logistic_regression": Pipeline([
            ("scaler", StandardScaler()),
            ("model", LogisticRegression(max_iter=2000, random_state=42)),
        ]),
        "random_forest": RandomForestClassifier(
            n_estimators=300,
            random_state=42,
            n_jobs=-1,
        ),
    }

    results = {
        "dataset": {
            "total_samples": int(len(df)),
            "training_samples": int(len(X_train)),
            "test_samples": int(len(X_test)),
            "features": feature_columns,
            "random_state": 42,
            "test_size": 0.20,
        },
        "models": {},
    }

    for name, model in models.items():
        print(f"\nTraining {name}...")
        model_results = evaluate_model(
            name,
            model,
            X_train,
            X_test,
            y_train,
            y_test,
        )

        results["models"][name] = model_results

        print(f"Accuracy: {model_results['accuracy']:.4f}")
        print(f"Precision: {model_results['precision']:.4f}")
        print(f"Recall: {model_results['recall']:.4f}")
        print(f"F1: {model_results['f1']:.4f}")

        if "roc_auc" in model_results:
            print(f"ROC-AUC: {model_results['roc_auc']:.4f}")

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)

    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2)

    print("\n" + "=" * 50)
    print("Baseline training complete")
    print("=" * 50)
    print(f"Results saved to: {OUTPUT_PATH}")


if __name__ == "__main__":
    main()