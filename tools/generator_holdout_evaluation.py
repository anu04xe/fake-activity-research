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
    confusion_matrix
)


FEATURES_PATH = Path("data/processed/features.csv")
OUTPUT_PATH = Path("outputs/generator_holdout_results.json")

ARTIFICIAL_GENERATORS = [
    "geometric",
    "human_like",
    "linear",
    "periodic",
    "random_jitter"
]


def evaluate_model(model, X_train, y_train, X_test, y_test):
    model.fit(X_train, y_train)

    predictions = model.predict(X_test)

    if hasattr(model, "predict_proba"):
        probabilities = model.predict_proba(X_test)[:, 1]
        roc_auc = roc_auc_score(y_test, probabilities)
    else:
        roc_auc = None

    return {
        "accuracy": float(accuracy_score(y_test, predictions)),
        "precision": float(
            precision_score(y_test, predictions, zero_division=0)
        ),
        "recall": float(
            recall_score(y_test, predictions, zero_division=0)
        ),
        "f1": float(
            f1_score(y_test, predictions, zero_division=0)
        ),
        "roc_auc": float(roc_auc) if roc_auc is not None else None,
        "confusion_matrix": confusion_matrix(
            y_test,
            predictions
        ).tolist()
    }


def main():
    print("Loading feature dataset...")

    df = pd.read_csv(FEATURES_PATH)

    required_columns = {
        "label",
        "generator_family"
    }

    missing = required_columns - set(df.columns)

    if missing:
        raise ValueError(
            f"Missing required columns: {missing}"
        )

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
        "experiment": (
            "Leave-one-generator-family-out evaluation"
        ),
        "total_samples": int(len(df)),
        "feature_count": int(len(feature_columns)),
        "features": feature_columns,
        "folds": {}
    }

    print(
        f"Total samples: {len(df)}"
    )

    print(
        f"Features: {len(feature_columns)}"
    )

    for held_out_generator in ARTIFICIAL_GENERATORS:

        print("\n" + "=" * 60)
        print(
            f"Holding out generator: {held_out_generator}"
        )
        print("=" * 60)

        human_df = df[
            df["label"] == "human"
        ]

        held_out_artificial = df[
            df["generator_family"] == held_out_generator
        ]

        training_artificial = df[
            (df["label"] == "artificial")
            &
            (df["generator_family"] != held_out_generator)
        ]

        train_df = pd.concat(
            [
                human_df.sample(
                    n=min(
                        len(human_df),
                        len(training_artificial)
                    ),
                    random_state=42
                ),
                training_artificial
            ],
            ignore_index=True
        )

        test_human = human_df.sample(
            n=min(
                len(human_df),
                len(held_out_artificial)
            ),
            random_state=123
        )

        test_df = pd.concat(
            [
                test_human,
                held_out_artificial
            ],
            ignore_index=True
        )

        X_train = train_df[feature_columns]
        y_train = (
            train_df["label"] == "artificial"
        ).astype(int)

        X_test = test_df[feature_columns]
        y_test = (
            test_df["label"] == "artificial"
        ).astype(int)

        print(
            f"Training samples: {len(train_df)}"
        )

        print(
            f"Test samples: {len(test_df)}"
        )

        logistic_model = Pipeline([
            (
                "imputer",
                SimpleImputer(strategy="median")
            ),
            (
                "scaler",
                StandardScaler()
            ),
            (
                "classifier",
                LogisticRegression(
                    max_iter=2000,
                    random_state=42
                )
            )
        ])

        random_forest_model = Pipeline([
            (
                "imputer",
                SimpleImputer(strategy="median")
            ),
            (
                "classifier",
                RandomForestClassifier(
                    n_estimators=300,
                    random_state=42,
                    n_jobs=-1
                )
            )
        ])

        print("Evaluating logistic regression...")

        logistic_results = evaluate_model(
            logistic_model,
            X_train,
            y_train,
            X_test,
            y_test
        )

        print(
            f"F1: {logistic_results['f1']:.4f}"
        )

        print(
            f"ROC-AUC: {logistic_results['roc_auc']:.4f}"
        )

        print("Evaluating random forest...")

        rf_results = evaluate_model(
            random_forest_model,
            X_train,
            y_train,
            X_test,
            y_test
        )

        print(
            f"F1: {rf_results['f1']:.4f}"
        )

        print(
            f"ROC-AUC: {rf_results['roc_auc']:.4f}"
        )

        results["folds"][held_out_generator] = {
            "held_out_generator": held_out_generator,
            "training_samples": int(len(train_df)),
            "test_samples": int(len(test_df)),
            "test_human_samples": int(len(test_human)),
            "test_artificial_samples": int(
                len(held_out_artificial)
            ),
            "models": {
                "logistic_regression": logistic_results,
                "random_forest": rf_results
            }
        }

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
    print("Generator holdout evaluation complete")
    print("=" * 60)

    print(
        f"Results saved to: {OUTPUT_PATH}"
    )


if __name__ == "__main__":
    main()