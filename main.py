"""Run the evidence-constrained multi-agent research workflow."""
from __future__ import annotations

import argparse
import json
import logging
import os
from pathlib import Path
from typing import Any, TypedDict

from dotenv import load_dotenv
from langgraph.graph import END, START, StateGraph

from agents.critic_agent import critic_agent
from agents.dataset_agent import dataset_agent
from agents.gap_agent import gap_agent
from agents.literature_agent import literature_agent
from agents.methodology_agent import methodology_agent


class ResearchState(TypedDict, total=False):
    """Shared state passed through the fixed, auditable LangGraph workflow."""
    research_question: str
    search_queries: list[str]
    papers: list[dict[str, Any]]
    datasets: list[dict[str, Any]]
    literature_summary: str
    dataset_summary: str
    research_gaps: str
    reviewer_feedback: str
    methodology: str
    final_report: str


def configure_logging() -> None:
    logging.basicConfig(level=logging.INFO, format="%(asctime)s | %(levelname)s | %(name)s | %(message)s")


def gemini_status() -> str:
    """Verify optional Gemini configuration without using it to invent evidence."""
    if not os.getenv("GOOGLE_API_KEY"):
        return "Gemini API key not configured; evidence synthesis uses deterministic templates."
    try:
        from langchain_google_genai import ChatGoogleGenerativeAI
        ChatGoogleGenerativeAI(model=os.getenv("GEMINI_MODEL", "gemini-3.6-flash"))
        return "Gemini client configured; it is reserved for future source-grounded assistance."
    except Exception as exc:
        return f"Gemini client unavailable ({exc}); workflow continues without it."


def build_graph() -> Any:
    graph = StateGraph(ResearchState)
    graph.add_node("literature_agent", literature_agent)
    graph.add_node("dataset_agent", dataset_agent)
    graph.add_node("gap_agent", gap_agent)
    graph.add_node("critic_agent", critic_agent)
    graph.add_node("methodology_agent", methodology_agent)
    graph.add_edge(START, "literature_agent")
    graph.add_edge("literature_agent", "dataset_agent")
    graph.add_edge("dataset_agent", "gap_agent")
    graph.add_edge("gap_agent", "critic_agent")
    graph.add_edge("critic_agent", "methodology_agent")
    graph.add_edge("methodology_agent", END)
    return graph.compile()


def create_final_report(state: ResearchState, status: str) -> str:
    return "\n".join([
        "# Final Research Investigation Report", "",
        f"## Research question\n{state['research_question']}", "",
        "## Run status\n" + status, "",
        "## Evidence boundary\nAll paper and dataset records in this run retain a source URL or DOI when the source supplied one. Missing metadata is reported as `not reported`. The methodology is a proposed protocol, not a result or performance claim.", "",
        state.get("literature_summary", "# Literature Summary\nNo records retrieved."), "",
        state.get("dataset_summary", "# Dataset Summary\nNo records retrieved."), "",
        state.get("research_gaps", "# Research Gaps\nNo evidence available."), "",
        state.get("reviewer_feedback", "# Reviewer Report\nNo review available."), "",
        state.get("methodology", "# Methodology\nNo methodology available."),
    ])


def write_outputs(state: ResearchState, output_dir: Path) -> None:
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "data").mkdir(exist_ok=True)
    (output_dir / "papers.json").write_text(json.dumps(state.get("papers", []), indent=2, ensure_ascii=False), encoding="utf-8")
    (output_dir / "datasets.json").write_text(json.dumps(state.get("datasets", []), indent=2, ensure_ascii=False), encoding="utf-8")
    mapping = {"literature_summary.md": "literature_summary", "research_gaps.md": "research_gaps", "reviewer_report.md": "reviewer_feedback", "methodology.md": "methodology", "final_report.md": "final_report"}
    for filename, key in mapping.items():
        (output_dir / filename).write_text(state.get(key, "not generated") + "\n", encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser(description="Evidence-constrained mouse-activity research workflow")
    parser.add_argument("research_question", nargs="?", default="""Investigate whether temporal, spatial, and kinematic characteristics of mouse and computer interaction can distinguish genuine human interaction from artificially generated or automated interaction.
Conduct a literature review focused on mouse dynamics, behavioral biometrics, bot detection, synthetic mouse trajectories, automated interaction, anomaly detection, and human-computer interaction behavior. The goal is to identify existing public datasets that can be reused without collecting a new dataset.
Determine whether a defensible research contribution can be made by combining existing datasets, synthetic or automated trajectory generation, supervised classification, unsupervised anomaly detection, temporal deep learning, and an agentic AI layer for evidence-based anomaly investigation.
Do not claim to detect productivity or infer whether an employee is working. Restrict the problem to detecting simulated, automated, or statistically anomalous digital interaction.
Identify concrete research gaps supported by literature evidence.""")

    args = parser.parse_args()
    load_dotenv()
    configure_logging()
    logging.getLogger(__name__).info("Starting LangGraph research workflow")
    result: ResearchState = build_graph().invoke({"research_question": args.research_question})
    result["final_report"] = create_final_report(result, gemini_status())
    write_outputs(result, Path("outputs"))
    logging.getLogger(__name__).info("Workflow complete. Outputs saved in outputs/")


if __name__ == "__main__":
    main()
