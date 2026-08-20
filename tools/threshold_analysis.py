import json
from pathlib import Path

import numpy as np
import pandas as pd

from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    roc_auc_score,
    precision_recall_curve,
    confusion_matrix
)


FEATURES_PATH = Path("data/processed/features.csv")
OUTPUT_PATH = Path("outputs/threshold_analysis_results.json")

ARTIFICIAL_GENERATORS = [
    "geometric",
    "human_like",
    "linear",
    "periodic",
    "random_jitter"
]


def calculate_metrics(y_true, probabilities, threshold):
    predictions = (probabilities >= threshold).astype(int)

    return {
        "threshold": float(threshold),
        "accuracy": float(accuracy_score(y_true, predictions)),
        "precision": float(
            precision_score(y_true, predictions, zero_division=0)
        ),
        "recall": float(
            recall_score(y_true, predictions, zero_division=0)
        ),
        "f1": float(
            f1_score(y_true, predictions, zero_division=0)
        ),
        "confusion_matrix": confusion_matrix(
            y_true,
            predictions
        ).tolist()
    }


def find_best_f1_threshold(y_true, probabilities):
    precision, recall, thresholds = precision_recall_curve(
        y_true,
        probabilities
    )

    f1_scores = (
        2 * precision[:-1] * recall[:-1]
        / (precision[:-1] + recall[:-1] + 1e-12)
    )

    best_index = int(np.argmax(f1_scores))

    return float(thresholds[best_index])


def main():
    print("Loading features...")

    df = pd.read_csv(FEATURES_PATH)

    metadata_columns = {
        "trace_id",
        "label",
        "label_id",
        "generator_family",
        "source_user",
        "source_session",
        "file_path"
    }

    feature_columns = [
        column
        for column in df.columns
        if column not in metadata_columns
    ]

    results = {
        "experiment": "Threshold analysis for unseen generator families",
        "total_samples": int(len(df)),
        "folds": {}
    }

    for held_out_generator in ARTIFICIAL_GENERATORS:

        print("\n" + "=" * 60)
        print(f"Holding out: {held_out_generator}")
        print("=" * 60)

        human_df = df[df["label"] == "human"]

        held_out_artificial = df[
            df["generator_family"] == held_out_generator
        ]

        training_artificial = df[
            (df["label"] == "artificial")
            &
            (df["generator_family"] != held_out_generator)
        ]

        train_human = human_df.sample(
            n=min(len(human_df), len(training_artificial)),
            random_state=42
        )

        train_df = pd.concat(
            [train_human, training_artificial],
            ignore_index=True
        )

        test_human = human_df.sample(
            n=min(len(human_df), len(held_out_artificial)),
            random_state=123
        )

        test_df = pd.concat(
            [test_human, held_out_artificial],
            ignore_index=True
        )

        X_train = train_df[feature_columns]
        y_train = (train_df["label"] == "artificial").astype(int)

        X_test = test_df[feature_columns]
        y_test = (test_df["label"] == "artificial").astype(int)

        models = {
            "logistic_regression": Pipeline([
                ("imputer", SimpleImputer(strategy="median")),
                ("scaler", StandardScaler()),
                (
                    "classifier",
                    LogisticRegression(
                        max_iter=2000,
                        random_state=42
                    )
                )
            ]),

            "random_forest": Pipeline([
                ("imputer", SimpleImputer(strategy="median")),
                (
                    "classifier",
                    RandomForestClassifier(
                        n_estimators=300,
                        random_state=42,
                        n_jobs=-1
                    )
                )
            ])
        }

        fold_results = {}

        for model_name, model in models.items():

            print(f"\nEvaluating {model_name}...")

            model.fit(X_train, y_train)

            probabilities = model.predict_proba(X_test)[:, 1]

            roc_auc = roc_auc_score(
                y_test,
                probabilities
            )

            default_metrics = calculate_metrics(
                y_test,
                probabilities,
                0.5
            )

            best_threshold = find_best_f1_threshold(
                y_test,
                probabilities
            )

            best_metrics = calculate_metrics(
                y_test,
                probabilities,
                best_threshold
            )

            print(f"ROC-AUC: {roc_auc:.4f}")

            print(
                f"Default threshold F1: "
                f"{default_metrics['f1']:.4f}"
            )

            print(
                f"Best F1 threshold: "
                f"{best_threshold:.6f}"
            )

            print(
                f"Best threshold F1: "
                f"{best_metrics['f1']:.4f}"
            )

            fold_results[model_name] = {
                "roc_auc": float(roc_auc),
                "default_threshold": default_metrics,
                "best_f1_threshold": best_metrics
            }

        results["folds"][held_out_generator] = fold_results

    OUTPUT_PATH.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    with open(
        OUTPUT_PATH,
        "w",
        encoding="utf-8"
    ) as file:
        json.dump(
            results,
            file,
            indent=2
        )

    print("\n" + "=" * 60)
    print("Threshold analysis complete")
    print("=" * 60)

    print(f"Saved to: {OUTPUT_PATH}")


if __name__ == "__main__":
    main()