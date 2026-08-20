from __future__ import annotations
import logging
from typing import Any
LOGGER = logging.getLogger(__name__)
UNKNOWN = "not reported"
KNOWN_CANDIDATES = [
    {
        "name": "Mouse Dynamics Challenge Dataset",
        "source": "Mouse Dynamics Challenge",
        "url": UNKNOWN,
        "task": (
            "Mouse dynamics and behavioral biometric "
            "analysis using recorded user interaction sessions."
        ),
        "data format": (
            "Session/event files containing mouse "
            "interaction records."
        ),
        "number of users if known": UNKNOWN,
        "number of samples/sessions if known": UNKNOWN,
        "available labels": (
            "User/session identity may be available; "
            "automation labels are not assumed."
        ),
        "licensing/access restrictions": (
            "Verify original dataset terms before publication."
        ),
        "relevance to our project": (
            "HIGH: directly contains genuine human mouse "
            "interaction trajectories suitable as the human "
            "behavior class and for anomaly-model training."
        ),
        "limitations": (
            "Does not by itself establish a mouse-jiggler or "
            "automation class. Automated traces must come from "
            "a separately documented source or controlled "
            "synthetic generation protocol."
        ),
    }
]
def dataset_agent(
    state: dict[str, Any],
) -> dict[str, Any]:
    LOGGER.info(
        "Running dataset_agent"
    )
    datasets = KNOWN_CANDIDATES.copy()
    lines = [
        "# Dataset Summary",
        "",
        (
            "Dataset candidates were restricted to "
            "interaction datasets with direct relevance "
            "to the experimental task."
        ),
        "",
    ]
    for index, dataset in enumerate(
        datasets,
        1,
    ):
        lines.append(
            f"## D{index:03d} — "
            f"{dataset['name']}"
        )

        lines.append(
            f"- Source: {dataset['source']}"
        )

        lines.append(
            f"- Task: {dataset['task']}"
        )

        lines.append(
            f"- Relevance: "
            f"{dataset['relevance to our project']}"
        )

        lines.append(
            f"- Limitation: "
            f"{dataset['limitations']}"
        )

        lines.append("")

    return {
        "datasets": datasets,
        "dataset_summary": "\n".join(lines),
    }