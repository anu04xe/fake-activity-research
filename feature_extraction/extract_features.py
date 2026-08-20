from __future__ import annotations

import json
import math
from pathlib import Path

import numpy as np
import pandas as pd


MANIFEST_PATH = Path("data/dataset_manifest.json")
OUTPUT_DIR = Path("data/processed")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

OUTPUT_PATH = OUTPUT_DIR / "features.csv"


def safe_stats(values, prefix):
    """Return robust statistical features for a numeric array."""
    values = np.asarray(values, dtype=float)

    if len(values) == 0:
        return {
            f"{prefix}_mean": 0.0,
            f"{prefix}_std": 0.0,
            f"{prefix}_min": 0.0,
            f"{prefix}_max": 0.0,
            f"{prefix}_median": 0.0,
            f"{prefix}_p25": 0.0,
            f"{prefix}_p75": 0.0,
        }

    return {
        f"{prefix}_mean": float(np.mean(values)),
        f"{prefix}_std": float(np.std(values)),
        f"{prefix}_min": float(np.min(values)),
        f"{prefix}_max": float(np.max(values)),
        f"{prefix}_median": float(np.median(values)),
        f"{prefix}_p25": float(np.percentile(values, 25)),
        f"{prefix}_p75": float(np.percentile(values, 75)),
    }


def calculate_features(sample, metadata):
    events = sample.get("events", [])

    features = {
        "trace_id": metadata["trace_id"],
        "label": metadata["label"],
        "label_id": metadata["label_id"],
        "generator_family": metadata["generator_family"],
        "source_user": metadata.get("source_user"),
        "source_session": metadata.get("source_session"),
    }

    if len(events) < 2:
        return features

    timestamps = np.array(
        [event["timestamp"] for event in events],
        dtype=float,
    )

    x = np.array(
        [event["x"] for event in events],
        dtype=float,
    )

    y = np.array(
        [event["y"] for event in events],
        dtype=float,
    )

    states = [event.get("state", "") for event in events]
    buttons = [event.get("button", "") for event in events]

    duration = timestamps[-1] - timestamps[0]

    if duration <= 0:
        duration = 1e-6

    # --------------------------------------------------
    # BASIC / TEMPORAL FEATURES
    # --------------------------------------------------

    features["event_count"] = len(events)
    features["duration"] = duration
    features["events_per_second"] = len(events) / duration

    dt = np.diff(timestamps)
    dt = dt[dt > 0]

    features.update(safe_stats(dt, "inter_event_time"))

    features["pause_count"] = int(np.sum(dt > 0.5))
    features["long_pause_count"] = int(np.sum(dt > 1.0))

    if len(dt) > 0:
        features["pause_ratio"] = float(np.sum(dt > 0.5) / len(dt))
        features["long_pause_ratio"] = float(
            np.sum(dt > 1.0) / len(dt)
        )
    else:
        features["pause_ratio"] = 0.0
        features["long_pause_ratio"] = 0.0

    # --------------------------------------------------
    # EVENT FEATURES
    # --------------------------------------------------

    for state in [
        "Move",
        "Drag",
        "Pressed",
        "Released",
        "Down",
        "Up",
    ]:
        features[f"state_{state.lower()}_count"] = states.count(state)
        features[f"state_{state.lower()}_ratio"] = (
            states.count(state) / len(events)
        )

    for button in [
        "NoButton",
        "Left",
        "Right",
        "Middle",
        "Scroll",
        "XButton",
    ]:
        features[f"button_{button.lower()}_count"] = buttons.count(button)
        features[f"button_{button.lower()}_ratio"] = (
            buttons.count(button) / len(events)
        )

    # --------------------------------------------------
    # SPATIAL FEATURES
    # --------------------------------------------------

    dx = np.diff(x)
    dy = np.diff(y)

    step_distance = np.sqrt(dx ** 2 + dy ** 2)
    total_distance = float(np.sum(step_distance))

    displacement = float(
        math.sqrt(
            (x[-1] - x[0]) ** 2 +
            (y[-1] - y[0]) ** 2
        )
    )

    features["total_distance"] = total_distance
    features["displacement"] = displacement

    features["path_efficiency"] = (
        displacement / total_distance
        if total_distance > 0
        else 0.0
    )

    features.update(safe_stats(step_distance, "step_distance"))
    features.update(safe_stats(x, "x_position"))
    features.update(safe_stats(y, "y_position"))

    features["x_range"] = float(np.max(x) - np.min(x))
    features["y_range"] = float(np.max(y) - np.min(y))

    # --------------------------------------------------
    # SPEED
    # --------------------------------------------------

    valid_dt = np.diff(timestamps)

    mask = valid_dt > 0

    speeds = (
        step_distance[mask] / valid_dt[mask]
        if np.any(mask)
        else np.array([])
    )

    features.update(safe_stats(speeds, "speed"))

    # --------------------------------------------------
    # ACCELERATION
    # --------------------------------------------------

    if len(speeds) >= 2:
        speed_dt = valid_dt[mask]

        acceleration_dt = np.diff(
            timestamps[:-1][mask]
        )

        if len(acceleration_dt) == len(speeds) - 1:
            valid_acc = acceleration_dt > 0

            accelerations = (
                np.diff(speeds)[valid_acc]
                / acceleration_dt[valid_acc]
            )

        else:
            accelerations = np.diff(speeds)

    else:
        accelerations = np.array([])

    features.update(safe_stats(accelerations, "acceleration"))

    # --------------------------------------------------
    # JERK
    # --------------------------------------------------

    if len(accelerations) >= 2:
        jerks = np.diff(accelerations)
    else:
        jerks = np.array([])

    features.update(safe_stats(jerks, "jerk"))

    # --------------------------------------------------
    # DIRECTION / ANGULAR FEATURES
    # --------------------------------------------------

    if len(dx) > 0:
        angles = np.arctan2(dy, dx)
    else:
        angles = np.array([])

    if len(angles) >= 2:
        angle_changes = np.diff(angles)

        # Wrap to [-pi, pi]
        angle_changes = (
            (angle_changes + np.pi) % (2 * np.pi)
        ) - np.pi

    else:
        angle_changes = np.array([])

    features.update(
        safe_stats(np.abs(angle_changes), "angle_change")
    )

    features["direction_change_count"] = int(
        np.sum(np.abs(angle_changes) > math.pi / 4)
    )

    features["direction_change_ratio"] = (
        features["direction_change_count"]
        / len(angle_changes)
        if len(angle_changes) > 0
        else 0.0
    )

    # --------------------------------------------------
    # CURVATURE APPROXIMATION
    # --------------------------------------------------

    if len(angle_changes) > 0 and len(step_distance) > 1:
        curvature_distance = step_distance[1:]

        valid_curvature = curvature_distance > 0

        curvature = (
            np.abs(angle_changes[valid_curvature])
            / curvature_distance[valid_curvature]
        )

    else:
        curvature = np.array([])

    features.update(safe_stats(curvature, "curvature"))

    # --------------------------------------------------
    # PERIODICITY / REGULARITY FEATURES
    # --------------------------------------------------

    if len(dt) > 1:
        features["inter_event_time_cv"] = (
            float(np.std(dt) / np.mean(dt))
            if np.mean(dt) > 0
            else 0.0
        )
    else:
        features["inter_event_time_cv"] = 0.0

    if len(step_distance) > 1:
        features["step_distance_cv"] = (
            float(np.std(step_distance) / np.mean(step_distance))
            if np.mean(step_distance) > 0
            else 0.0
        )
    else:
        features["step_distance_cv"] = 0.0

    # --------------------------------------------------
    # MOVEMENT ENTROPY
    # --------------------------------------------------

    if len(angles) > 0:
        hist, _ = np.histogram(
            angles,
            bins=16,
            range=(-np.pi, np.pi),
        )

        probabilities = hist / hist.sum()

        probabilities = probabilities[probabilities > 0]

        entropy = -np.sum(
            probabilities * np.log2(probabilities)
        )

        features["direction_entropy"] = float(entropy)

    else:
        features["direction_entropy"] = 0.0

    return features


def main():
    with open(MANIFEST_PATH, "r", encoding="utf-8") as file:
        manifest = json.load(file)

    samples = manifest["samples"]

    print("=" * 60)
    print("FAUXDUCTIVITY FEATURE EXTRACTION")
    print("=" * 60)
    print(f"Samples found: {len(samples)}")
    print()

    rows = []

    for index, metadata in enumerate(samples, start=1):
        path = Path(metadata["file_path"])

        with open(path, "r", encoding="utf-8") as file:
            sample = json.load(file)

        features = calculate_features(sample, metadata)
        rows.append(features)

        if index % 100 == 0 or index == len(samples):
            print(
                f"Processed {index}/{len(samples)} samples"
            )

    dataframe = pd.DataFrame(rows)

    dataframe.to_csv(
        OUTPUT_PATH,
        index=False,
    )

    print()
    print("=" * 60)
    print("FEATURE EXTRACTION COMPLETE")
    print("=" * 60)
    print(f"Samples: {len(dataframe)}")
    print(f"Features: {len(dataframe.columns)}")
    print(f"Output: {OUTPUT_PATH}")
    print()

    print("Class distribution:")
    print(dataframe["label"].value_counts().to_string())


if __name__ == "__main__":
    main()