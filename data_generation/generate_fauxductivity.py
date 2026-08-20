from __future__ import annotations

import json
import math
import random
from pathlib import Path
from typing import Callable


OUTPUT_DIR = Path("data/fauxductivity_generated")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

WINDOW_SECONDS = 60
SAMPLES_PER_CLASS = 300
SCREEN_WIDTH = 1920
SCREEN_HEIGHT = 1080


def make_event(timestamp: float, x: float, y: float) -> dict:
    return {
        "timestamp": round(timestamp, 6),
        "button": "NoButton",
        "state": "Move",
        "x": round(x, 2),
        "y": round(y, 2),
    }


def generate_linear() -> list[dict]:
    events = []

    x = random.uniform(200, SCREEN_WIDTH - 200)
    y = random.uniform(200, SCREEN_HEIGHT - 200)

    dx = random.choice([-1, 1]) * random.uniform(2, 6)
    dy = random.choice([-1, 1]) * random.uniform(2, 6)

    timestamp = 0.0

    while timestamp < WINDOW_SECONDS:
        x += dx
        y += dy

        if x <= 0 or x >= SCREEN_WIDTH:
            dx *= -1
            x = max(0, min(SCREEN_WIDTH, x))

        if y <= 0 or y >= SCREEN_HEIGHT:
            dy *= -1
            y = max(0, min(SCREEN_HEIGHT, y))

        events.append(make_event(timestamp, x, y))
        timestamp += random.uniform(0.02, 0.08)

    return events


def generate_geometric() -> list[dict]:
    events = []

    cx = random.uniform(400, SCREEN_WIDTH - 400)
    cy = random.uniform(300, SCREEN_HEIGHT - 300)
    radius = random.uniform(80, 250)

    timestamp = 0.0
    angle = 0.0

    while timestamp < WINDOW_SECONDS:
        x = cx + radius * math.cos(angle)
        y = cy + radius * math.sin(angle)

        events.append(make_event(timestamp, x, y))

        angle += random.uniform(0.03, 0.08)
        timestamp += random.uniform(0.02, 0.08)

    return events


def generate_random_jitter() -> list[dict]:
    events = []

    x = random.uniform(200, SCREEN_WIDTH - 200)
    y = random.uniform(200, SCREEN_HEIGHT - 200)

    timestamp = 0.0

    while timestamp < WINDOW_SECONDS:
        x += random.uniform(-8, 8)
        y += random.uniform(-8, 8)

        x = max(0, min(SCREEN_WIDTH, x))
        y = max(0, min(SCREEN_HEIGHT, y))

        events.append(make_event(timestamp, x, y))
        timestamp += random.uniform(0.05, 0.2)

    return events


def generate_periodic() -> list[dict]:
    events = []

    x = random.uniform(300, SCREEN_WIDTH - 300)
    y = random.uniform(300, SCREEN_HEIGHT - 300)

    timestamp = 0.0
    direction = 1

    while timestamp < WINDOW_SECONDS:
        x += direction * 40
        y += direction * 20

        direction *= -1

        x = max(0, min(SCREEN_WIDTH, x))
        y = max(0, min(SCREEN_HEIGHT, y))

        events.append(make_event(timestamp, x, y))
        timestamp += 1.0

    return events


def generate_human_like() -> list[dict]:
    events = []

    x = random.uniform(200, SCREEN_WIDTH - 200)
    y = random.uniform(200, SCREEN_HEIGHT - 200)

    timestamp = 0.0

    while timestamp < WINDOW_SECONDS:
        target_x = random.uniform(0, SCREEN_WIDTH)
        target_y = random.uniform(0, SCREEN_HEIGHT)

        steps = random.randint(10, 40)

        for step in range(steps):
            if timestamp >= WINDOW_SECONDS:
                break

            progress = (step + 1) / steps

            new_x = x + (target_x - x) * progress
            new_y = y + (target_y - y) * progress

            new_x += random.gauss(0, 2)
            new_y += random.gauss(0, 2)

            new_x = max(0, min(SCREEN_WIDTH, new_x))
            new_y = max(0, min(SCREEN_HEIGHT, new_y))

            events.append(make_event(timestamp, new_x, new_y))

            timestamp += random.uniform(0.01, 0.12)

        x = target_x
        y = target_y

        timestamp += random.uniform(0.1, 1.5)

    return events


GENERATORS: dict[str, Callable[[], list[dict]]] = {
    "linear": generate_linear,
    "geometric": generate_geometric,
    "random_jitter": generate_random_jitter,
    "periodic": generate_periodic,
    "human_like": generate_human_like,
}


def main() -> None:
    metadata = {
        "window_seconds": WINDOW_SECONDS,
        "samples_per_class": SAMPLES_PER_CLASS,
        "screen_width": SCREEN_WIDTH,
        "screen_height": SCREEN_HEIGHT,
        "classes": list(GENERATORS.keys()),
    }

    with open(OUTPUT_DIR / "generation_metadata.json", "w") as f:
        json.dump(metadata, f, indent=2)

    total = 0

    for generator_name, generator in GENERATORS.items():
        class_dir = OUTPUT_DIR / generator_name
        class_dir.mkdir(parents=True, exist_ok=True)

        print(f"Generating {generator_name} samples...")

        for index in range(SAMPLES_PER_CLASS):
            events = generator()

            output = {
                "trace_id": f"{generator_name}_{index:04d}",
                "label": "artificial",
                "generator_family": generator_name,
                "window_seconds": WINDOW_SECONDS,
                "events": events,
            }

            output_path = class_dir / f"{generator_name}_{index:04d}.json"

            with open(output_path, "w") as f:
                json.dump(output, f)

            total += 1

    print()
    print("Generation complete")
    print(f"Artificial traces created: {total}")
    print(f"Output directory: {OUTPUT_DIR}")


if __name__ == "__main__":
    main()