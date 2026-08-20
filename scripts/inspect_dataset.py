from __future__ import annotations

import json
from collections import Counter
from pathlib import Path

import pandas as pd


DATASET_DIR = Path("data/Mouse-Dynamics-Challenge")
TRAINING_DIR = DATASET_DIR / "training_files"
TEST_DIR = DATASET_DIR / "test_files"

OUTPUT_FILE = Path("outputs/dataset_inspection.json")


def find_session_files(root: Path) -> list[Path]:
    """
    Find files inside user/session directories.

    The Mouse Dynamics Challenge stores session files without
    necessarily giving them a .csv extension.
    """
    if not root.exists():
        return []

    files = []

    for path in root.rglob("*"):
        if not path.is_file():
            continue

        # Ignore hidden/system files
        if path.name.startswith("."):
            continue

        files.append(path)

    return sorted(files)


def get_user_id(file_path: Path) -> str:
    """Extract user directory name, e.g. user12."""
    for part in file_path.parts:
        if part.lower().startswith("user"):
            return part
    return "unknown"


def get_session_id(file_path: Path) -> str:
    """
    Session files appear to be named directly as:
    session_123456789
    """
    if file_path.name.lower().startswith("session"):
        return file_path.name

    for parent in file_path.parents:
        if parent.name.lower().startswith("session"):
            return parent.name

    return file_path.stem


def inspect_files(files: list[Path], split_name: str) -> dict:
    schemas = Counter()
    users = set()
    sessions = set()
    event_states = Counter()
    buttons = Counter()

    total_rows = 0
    total_missing_values = 0
    duplicate_rows = 0
    invalid_coordinates = 0
    empty_files = 0
    unreadable_files = []

    rows_per_file = []
    rows_per_session = Counter()
    timestamp_columns = set()

    print(f"\nInspecting {split_name}: {len(files)} files")

    for index, file_path in enumerate(files, start=1):
        try:
            # Session files are CSV-formatted despite often lacking .csv extension
            df = pd.read_csv(file_path)
        except Exception as exc:
            unreadable_files.append({
                "file": str(file_path),
                "error": str(exc),
            })
            continue

        if df.empty:
            empty_files += 1

        total_rows += len(df)
        rows_per_file.append(len(df))

        user_id = get_user_id(file_path)
        session_id = get_session_id(file_path)

        users.add(user_id)
        sessions.add(f"{user_id}/{session_id}")
        rows_per_session[f"{user_id}/{session_id}"] += len(df)

        # Schema
        columns = tuple(df.columns.astype(str).tolist())
        schemas[" | ".join(columns)] += 1

        # Missing values
        total_missing_values += int(df.isna().sum().sum())

        # Duplicate rows
        duplicate_rows += int(df.duplicated().sum())

        # Timestamp columns
        for column in df.columns:
            col_lower = str(column).lower()

            if "timestamp" in col_lower or "time" in col_lower:
                timestamp_columns.add(str(column))

        # Event states
        if "state" in df.columns:
            event_states.update(
                df["state"]
                .dropna()
                .astype(str)
                .value_counts()
                .to_dict()
            )

        # Mouse button values
        if "button" in df.columns:
            buttons.update(
                df["button"]
                .dropna()
                .astype(str)
                .value_counts()
                .to_dict()
            )

        # Coordinate validation
        if "x" in df.columns and "y" in df.columns:
            x = pd.to_numeric(df["x"], errors="coerce")
            y = pd.to_numeric(df["y"], errors="coerce")

            invalid = (
                x.isna()
                | y.isna()
                | (x < 0)
                | (y < 0)
            )

            invalid_coordinates += int(invalid.sum())

        if index % 500 == 0 or index == len(files):
            print(f"Processed {index}/{len(files)} {split_name} files")

    return {
        "total_files_found": len(files),
        "files_successfully_read": len(files) - len(unreadable_files),
        "unreadable_files": unreadable_files,
        "empty_files": empty_files,
        "total_event_rows": total_rows,
        "number_of_users": len(users),
        "user_ids": sorted(users),
        "number_of_sessions": len(sessions),
        "timestamp_columns_detected": sorted(timestamp_columns),
        "event_states": dict(event_states),
        "button_values": dict(buttons),
        "schemas_detected": dict(schemas),
        "data_quality": {
            "total_missing_values": total_missing_values,
            "duplicate_rows": duplicate_rows,
            "invalid_coordinates": invalid_coordinates,
        },
        "events_per_file": {
            "minimum": min(rows_per_file) if rows_per_file else 0,
            "maximum": max(rows_per_file) if rows_per_file else 0,
            "average": (
                round(total_rows / len(rows_per_file), 2)
                if rows_per_file
                else 0
            ),
        },
        "events_per_session": {
            "minimum": (
                min(rows_per_session.values())
                if rows_per_session
                else 0
            ),
            "maximum": (
                max(rows_per_session.values())
                if rows_per_session
                else 0
            ),
            "average": (
                round(
                    sum(rows_per_session.values())
                    / len(rows_per_session),
                    2,
                )
                if rows_per_session
                else 0
            ),
        },
    }


def main() -> None:
    if not DATASET_DIR.exists():
        raise FileNotFoundError(
            f"Dataset directory not found: {DATASET_DIR.resolve()}"
        )

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

    training_files = find_session_files(TRAINING_DIR)
    test_files = find_session_files(TEST_DIR)

    print("Mouse Dynamics Challenge Dataset Inspection")
    print("=" * 50)

    training_results = inspect_files(
        training_files,
        "training",
    )

    test_results = inspect_files(
        test_files,
        "test",
    )

    inspection = {
        "dataset_name": "Mouse Dynamics Challenge",
        "dataset_directory": str(DATASET_DIR),
        "splits": {
            "training": training_results,
            "test": test_results,
        },
        "overall": {
            "total_session_files": (
                training_results["total_files_found"]
                + test_results["total_files_found"]
            ),
            "total_event_rows": (
                training_results["total_event_rows"]
                + test_results["total_event_rows"]
            ),
            "training_users": training_results["number_of_users"],
            "test_users": test_results["number_of_users"],
            "training_sessions": training_results["number_of_sessions"],
            "test_sessions": test_results["number_of_sessions"],
        },
    }

    with OUTPUT_FILE.open("w", encoding="utf-8") as file:
        json.dump(
            inspection,
            file,
            indent=2,
            ensure_ascii=False,
        )

    print("\n" + "=" * 50)
    print("Inspection complete")
    print("=" * 50)
    print(
        f"Training files: "
        f"{training_results['total_files_found']}"
    )
    print(
        f"Test files: "
        f"{test_results['total_files_found']}"
    )
    print(
        f"Total event rows: "
        f"{inspection['overall']['total_event_rows']}"
    )
    print(
        f"Output saved to: {OUTPUT_FILE}"
    )


if __name__ == "__main__":
    main()