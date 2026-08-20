"""Hostile review of provenance, dataset fit, and experimental validity."""
from __future__ import annotations

import logging
from typing import Any

LOGGER = logging.getLogger(__name__)


def critic_agent(state: dict[str, Any]) -> dict[str, Any]:
    LOGGER.info("Running critic_agent")
    papers = state.get("papers", [])
    datasets = state.get("datasets", [])
    missing_sources = [p.get("paper_id", "unknown") for p in papers if not p.get("url") or p.get("url") == "not reported"]
    undocumented = [d["name"] for d in datasets if d.get("available labels") == "not reported"]
    lines = ["# Hostile Peer-Review Report", ""]
    lines.append(f"- **Citation audit:** {len(papers)} paper records were retrieved. Do not cite a record in prose unless its preserved URL or DOI is present. Records lacking a usable source URL: {', '.join(missing_sources) or 'none'}.")
    lines.append("- **Novelty objection:** keyword-level evidence and abstracts cannot establish novelty. Reject any claim that this is the first system until a documented systematic review and full-text comparison are completed.")
    lines.append("- **Dataset mismatch:** a dataset of human mouse trajectories does not, by itself, contain a `mouse jiggler` or simulated-activity label. Do not relabel natural traces as automation without a documented generation protocol.")
    lines.append(f"- **Label audit:** {len(undocumented)} retrieved dataset record(s) have labels not reported in catalogue metadata. Corrections: inspect each landing page, retain a source URL, and exclude unverified labels from supervised claims.")
    lines.append("- **Leakage risk:** random event-level splits can place the same participant/session in train and test. Use participant- and, where possible, session-independent splits; fit scaling/feature selection only on training data.")
    lines.append("- **Confounding variables:** device DPI, polling rate, operating system, screen resolution, task, accessibility tooling, and network/browser context can dominate trajectory features. record or stratify them; do not interpret them as intent.")
    lines.append("- **Invalid productivity assumption:** detecting periodic motion cannot prove lack of productive work. Frame the target as trace-level automation/simulation detection, not employee productivity or misconduct inference.")
    lines.append("- **Reproducibility correction:** publish search date, exact queries, record identifiers, preprocessing code, split seeds, model settings, and exclusions. Preserve raw source links.")
    lines.append("- **Evaluation objection:** report per-class precision/recall, false-positive rates, calibration, uncertainty intervals, and participant-level variability—not accuracy alone.")
    lines.append("- **Ethics/privacy:** mouse trajectories can be behavioural biometric data. minimize collection, obtain consent/IRB-equivalent approval as applicable, de-identify, control access, and assess misuse in workplace surveillance.")
    return {"reviewer_feedback": "\n".join(lines)}
