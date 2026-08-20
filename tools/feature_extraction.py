from __future__ import annotations

import json
import math
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd


MANIFEST_PATH = Path("data/dataset_manifest.json")
OUTPUT_PATH = Path("data/processed/features.csv")


def load_trace(path: str | Path) -> pd.DataFrame:
    """Load a human or artificial trace JSON into a standard DataFrame."""

    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)

    # Handle common structures:
    # {"events": [...]}
    # {"points": [...]}
    # {"trace": [...]}
    # [...]
    if isinstance(data, dict):
        for key in ("events", "points", "trace", "data"):
            if key in data and isinstance(data[key], list):
                data = data[key]
                break
        else:
            # If the dict itself is a single record or unusual structure
            data = [data]

    df = pd.DataFrame(data)

    # Normalize possible timestamp names
    timestamp_candidates = [
        "timestamp",
        "time",
        "t",
        "record timestamp",
        "client timestamp",
    ]

    timestamp_col = next(
        (col for col in timestamp_candidates if col in df.columns),
        None
    )

    if timestamp_col is None:
        raise ValueError(
            f"No timestamp column found. Available columns: {list(df.columns)}"
        )

    df = df.rename(columns={timestamp_col: "timestamp"})

    # Require coordinates
    required = {"x", "y", "timestamp"}
    missing = required - set(df.columns)

    if missing:
        raise ValueError(
            f"Missing required columns: {missing}. "
            f"Available columns: {list(df.columns)}"
        )

    df = df[["timestamp", "x", "y"]].copy()

    for col in ["timestamp", "x", "y"]:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    df = df.dropna().sort_values("timestamp").reset_index(drop=True)

    if len(df) < 3:
        raise ValueError(f"Trace contains fewer than 3 valid points: {len(df)}")

    return df


def extract_features(df: pd.DataFrame) -> dict[str, float]:
    """Extract spatial, temporal and kinematic features."""

    t = df["timestamp"].to_numpy(dtype=float)
    x = df["x"].to_numpy(dtype=float)
    y = df["y"].to_numpy(dtype=float)

    dx = np.diff(x)
    dy = np.diff(y)
    dt = np.diff(t)

    # Prevent division by zero
    valid = dt > 0

    dx = dx[valid]
    dy = dy[valid]
    dt = dt[valid]

    if len(dt) < 2:
        raise ValueError("Not enough positive timestamp intervals")

    distance_steps = np.sqrt(dx ** 2 + dy ** 2)
    speed = distance_steps / dt

    if len(speed) < 2:
        raise ValueError("Not enough speed values")

    dspeed = np.diff(speed)
    accel_dt = dt[1:]

    valid_accel = accel_dt > 0
    acceleration = dspeed[valid_accel] / accel_dt[valid_accel]

    if len(acceleration) >= 2:
        dacc = np.diff(acceleration)
        jerk_dt = accel_dt[1:]
        valid_jerk = jerk_dt > 0
        jerk = dacc[valid_jerk] / jerk_dt[valid_jerk]
    else:
        jerk = np.array([0.0])

    angles = np.arctan2(dy, dx)

    if len(angles) >= 2:
        angle_changes = np.diff(np.unwrap(angles))
        angle_changes = np.abs(angle_changes)
    else:
        angle_changes = np.array([0.0])

    total_distance = float(np.sum(distance_steps))
    net_displacement = float(
        math.sqrt((x[-1] - x[0]) ** 2 + (y[-1] - y[0]) ** 2)
    )

    duration = float(t[-1] - t[0])

    if total_distance > 0:
        path_efficiency = net_displacement / total_distance
    else:
        path_efficiency = 0.0

    pauses = speed < 1.0

    features = {
        "num_points": float(len(df)),
        "duration": duration,

        "total_distance": total_distance,
        "net_displacement": net_displacement,
        "path_efficiency": float(path_efficiency),

        "mean_dt": float(np.mean(dt)),
        "std_dt": float(np.std(dt)),
        "min_dt": float(np.min(dt)),
        "max_dt": float(np.max(dt)),

        "mean_speed": float(np.mean(speed)),
        "std_speed": float(np.std(speed)),
        "min_speed": float(np.min(speed)),
        "max_speed": float(np.max(speed)),
        "median_speed": float(np.median(speed)),

        "mean_acceleration": float(np.mean(acceleration))
        if len(acceleration) else 0.0,
        "std_acceleration": float(np.std(acceleration))
        if len(acceleration) else 0.0,
        "max_acceleration": float(np.max(np.abs(acceleration)))
        if len(acceleration) else 0.0,

        "mean_jerk": float(np.mean(jerk)),
        "std_jerk": float(np.std(jerk)),
        "max_jerk": float(np.max(np.abs(jerk))),

        "mean_angle_change": float(np.mean(angle_changes)),
        "std_angle_change": float(np.std(angle_changes)),
        "max_angle_change": float(np.max(angle_changes)),

        "direction_changes": float(np.sum(angle_changes > 0.5)),
        "pause_ratio": float(np.mean(pauses)),

        "x_range": float(np.max(x) - np.min(x)),
        "y_range": float(np.max(y) - np.min(y)),

        "mean_step_distance": float(np.mean(distance_steps)),
        "std_step_distance": float(np.std(distance_steps)),
    }

    return features


def main() -> None:
    with open(MANIFEST_PATH, "r", encoding="utf-8") as f:
        manifest = json.load(f)

    samples: list[dict[str, Any]] = manifest["samples"]

    print(f"Extracting features from {len(samples)} samples...")

    rows: list[dict[str, Any]] = []
    failures: list[dict[str, str]] = []

    for index, sample in enumerate(samples, start=1):
        path = sample["file_path"]

        try:
            df = load_trace(path)
            features = extract_features(df)

            row = {
                "trace_id": sample["trace_id"],
                "label": sample["label"],
                "label_id": sample["label_id"],
                "generator_family": sample["generator_family"],
                **features,
            }

            rows.append(row)

        except Exception as e:
            failures.append({
                "trace_id": sample["trace_id"],
                "file_path": path,
                "error": f"{type(e).__name__}: {e}",
            })

        if index % 100 == 0 or index == len(samples):
            print(
                f"Processed {index}/{len(samples)} | "
                f"Success: {len(rows)} | Failed: {len(failures)}"
            )

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)

    feature_df = pd.DataFrame(rows)
    feature_df.to_csv(OUTPUT_PATH, index=False)

    failure_path = Path("outputs/feature_extraction_failures.json")
    failure_path.parent.mkdir(parents=True, exist_ok=True)

    with open(failure_path, "w", encoding="utf-8") as f:
        json.dump(failures, f, indent=2)

    print("\n" + "=" * 50)
    print("Feature extraction complete")
    print("=" * 50)
    print(f"Successful samples: {len(rows)}")
    print(f"Failed samples: {len(failures)}")
    print(f"Features saved to: {OUTPUT_PATH}")
    print(f"Failure log saved to: {failure_path}")


if __name__ == "__main__":
    main()