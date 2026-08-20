from __future__ import annotations

import json
from pathlib import Path


HUMAN_DIR = Path("data/human_windows")
ARTIFICIAL_DIR = Path("data/fauxductivity_generated")

OUTPUT_DIR = Path("data")
OUTPUT_FILE = OUTPUT_DIR / "dataset_manifest.json"


def load_json(path: Path) -> dict:
    with open(path, "r", encoding="utf-8") as file:
        return json.load(file)


def main():
    samples = []

    # Real human samples
    human_files = sorted(HUMAN_DIR.glob("human_*.json"))

    print(f"Adding {len(human_files)} human samples...")

    for path in human_files:
        data = load_json(path)

        samples.append(
            {
                "trace_id": data["trace_id"],
                "label": data["label"],
                "label_id": 0,
                "generator_family": data["generator_family"],
                "source_user": data.get("source_user"),
                "source_session": data.get("source_session"),
                "window_seconds": data["window_seconds"],
                "file_path": str(path),
            }
        )

    # Artificial samples
    artificial_files = sorted(
        path
        for path in ARTIFICIAL_DIR.rglob("*.json")
        if path.name != "generation_metadata.json"
    )

    print(f"Adding {len(artificial_files)} artificial samples...")

    for path in artificial_files:
        data = load_json(path)

        samples.append(
            {
                "trace_id": data["trace_id"],
                "label": data["label"],
                "label_id": 1,
                "generator_family": data["generator_family"],
                "source_user": None,
                "source_session": None,
                "window_seconds": data["window_seconds"],
                "file_path": str(path),
            }
        )

    manifest = {
        "dataset_name": "Fauxductivity Experimental Corpus v1",
        "task": "Binary classification of human versus artificial mouse activity",
        "label_mapping": {
            "human": 0,
            "artificial": 1,
        },
        "total_samples": len(samples),
        "class_distribution": {
            "human": sum(sample["label"] == "human" for sample in samples),
            "artificial": sum(
                sample["label"] == "artificial" for sample in samples
            ),
        },
        "generator_distribution": {},
        "samples": samples,
    }

    for sample in samples:
        family = sample["generator_family"]
        manifest["generator_distribution"][family] = (
            manifest["generator_distribution"].get(family, 0) + 1
        )

    with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
        json.dump(manifest, file, indent=2)

    print()
    print("=" * 50)
    print("Manifest complete")
    print("=" * 50)
    print(f"Total samples: {manifest['total_samples']}")
    print(f"Human: {manifest['class_distribution']['human']}")
    print(f"Artificial: {manifest['class_distribution']['artificial']}")
    print()
    print("Generator distribution:")

    for name, count in manifest["generator_distribution"].items():
        print(f"  {name}: {count}")

    print()
    print(f"Saved to: {OUTPUT_FILE}")


if __name__ == "__main__":
    main()