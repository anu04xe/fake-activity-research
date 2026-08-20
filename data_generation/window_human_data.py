from __future__ import annotations

import csv
import json
from pathlib import Path


INPUT_DIR = Path("data/Mouse-Dynamics-Challenge/training_files")
OUTPUT_DIR = Path("data/human_windows")

WINDOW_SECONDS = 60.0
MAX_WINDOWS = 1500

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


def find_session_files(directory: Path):
    return sorted(
        path for path in directory.rglob("*")
        if path.is_file() and path.name.startswith("session_")
    )


def read_session(path: Path):
    events = []

    with open(path, "r", encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)

        for row in reader:
            try:
                timestamp = float(row["record timestamp"])
                x = float(row["x"])
                y = float(row["y"])
            except (KeyError, TypeError, ValueError):
                continue

            events.append(
                {
                    "timestamp": timestamp,
                    "button": row["button"],
                    "state": row["state"],
                    "x": x,
                    "y": y,
                }
            )

    return events


def create_windows(events):
    if not events:
        return []

    events.sort(key=lambda event: event["timestamp"])

    windows = []
    current = []
    start_time = events[0]["timestamp"]

    for event in events:
        if event["timestamp"] - start_time < WINDOW_SECONDS:
            current.append(event)
        else:
            if len(current) >= 2:
                normalized = [
                    {
                        **item,
                        "timestamp": round(
                            item["timestamp"] - start_time, 6
                        ),
                    }
                    for item in current
                ]

                windows.append(normalized)

            start_time = event["timestamp"]
            current = [event]

    if len(current) >= 2:
        normalized = [
            {
                **item,
                "timestamp": round(
                    item["timestamp"] - start_time, 6
                ),
            }
            for item in current
        ]
        windows.append(normalized)

    return windows


def main():
    session_files = find_session_files(INPUT_DIR)

    print(f"Found {len(session_files)} human session files")
    print("Creating 60-second human windows...")

    total_windows = 0

    for session_path in session_files:
        if total_windows >= MAX_WINDOWS:
            break

        events = read_session(session_path)
        windows = create_windows(events)

        user_id = session_path.parent.name

        for window_index, window in enumerate(windows):
            if total_windows >= MAX_WINDOWS:
                break

            output = {
                "trace_id": f"human_{total_windows:04d}",
                "label": "human",
                "generator_family": "real_human",
                "source_user": user_id,
                "source_session": session_path.name,
                "window_seconds": WINDOW_SECONDS,
                "events": window,
            }

            output_path = OUTPUT_DIR / f"human_{total_windows:04d}.json"

            with open(output_path, "w", encoding="utf-8") as file:
                json.dump(output, file)

            total_windows += 1

        print(
            f"Processed {session_path.name} | "
            f"total windows: {total_windows}"
        )

    metadata = {
        "source": "Mouse Dynamics Challenge",
        "split_used": "training_files",
        "window_seconds": WINDOW_SECONDS,
        "total_human_windows": total_windows,
        "label": "human",
    }

    with open(
        OUTPUT_DIR / "windowing_metadata.json",
        "w",
        encoding="utf-8",
    ) as file:
        json.dump(metadata, file, indent=2)

    print()
    print("Windowing complete")
    print(f"Human windows created: {total_windows}")
    print(f"Output directory: {OUTPUT_DIR}")


if __name__ == "__main__":
    main()