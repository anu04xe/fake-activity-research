from __future__ import annotations

import logging
from typing import Any

from tools.paper_tools import deduplicate_papers, search_papers


LOGGER = logging.getLogger(__name__)


DEFAULT_QUERIES = [
    '"mouse dynamics" behavioral biometrics',
    '"computer mouse" anomaly detection',
    '"mouse trajectory" bot detection',
    '"cursor movement" bot detection',
    '"mouse movement" automation detection',
    '"synthetic mouse trajectories"',
    '"human computer interaction" behavioral anomaly detection',
    '"mouse dynamics" machine learning authentication',
    '"computer mouse movements" classification',
    '"automated interaction" detection cursor',
]


# A paper needs at least one of these concepts to be directly related
# to artificial/simulated/automated activity.
DIRECT_TERMS = [
    "bot detection",
    "detect bots",
    "bot",
    "automated",
    "automation",
    "robotic imitation",
    "robotic",
    "simulated",
    "simulation",
    "synthetic",
    "human imitation",
    "non-human",
    "artificial activity",
    "artificial interaction",
]


# A relevant paper should also involve behavioural computer interaction
# or a method directly useful for detecting suspicious interaction.
BEHAVIOR_TERMS = [
    "mouse movement",
    "mouse movements",
    "mouse dynamics",
    "mouse behaviour",
    "mouse behavior",
    "mouse trajectory",
    "mouse trajectories",
    "cursor movement",
    "cursor movements",
    "cursor trajectory",
    "cursor trajectories",
    "keystroke",
    "keyboard",
    "typing",
    "clickstream",
    "click behaviour",
    "click behavior",
    "human-computer interaction",
    "computer interaction",
]


METHOD_TERMS = [
    "anomaly detection",
    "anomaly",
    "one-class",
    "one class",
    "outlier detection",
    "classification",
    "machine learning",
    "deep learning",
    "behavioral biometrics",
    "behavioural biometrics",
    "clustering",
]


def _paper_text(paper: dict[str, Any]) -> str:
    """Combine searchable paper metadata into one normalized string."""
    return " ".join(
        str(paper.get(field, ""))
        for field in ("title", "abstract", "venue")
    ).lower()


def _count_hits(text: str, terms: list[str]) -> list[str]:
    """Return the matching terms for transparent relevance scoring."""
    return [term for term in terms if term in text]


def score_relevance(paper: dict[str, Any]) -> tuple[int, list[str]]:
    """
    Score relevance specifically for Fauxductivity.

    A paper is useful when it connects:
      1. artificial/automated/simulated behaviour
    with
      2. behavioural computer interaction

    Method-only papers such as generic mouse authentication are retained
    only as weak supporting literature, not as core direct evidence.
    """
    text = _paper_text(paper)

    direct_hits = _count_hits(text, DIRECT_TERMS)
    behavior_hits = _count_hits(text, BEHAVIOR_TERMS)
    method_hits = _count_hits(text, METHOD_TERMS)

    score = 0

    # Direct relevance is heavily weighted.
    score += len(direct_hits) * 10

    # Computer interaction relevance.
    score += len(behavior_hits) * 4

    # Useful methodology gets less weight.
    score += len(method_hits) * 2

    return score, direct_hits + behavior_hits + method_hits


def is_relevant(paper: dict[str, Any]) -> bool:
    """
    Keep only papers useful for the Fauxductivity research problem.

    Core rule:
    - Must contain at least one DIRECT artificial/automated interaction term.
    - Must also contain at least one behavioural interaction term.

    This prevents unrelated papers containing words such as 'mouse',
    'automation', or 'classification' from surviving accidentally.
    """
    text = _paper_text(paper)

    direct_hits = _count_hits(text, DIRECT_TERMS)
    behavior_hits = _count_hits(text, BEHAVIOR_TERMS)

    return bool(direct_hits and behavior_hits)


def literature_agent(state: dict[str, Any]) -> dict[str, Any]:
    LOGGER.info("Running literature_agent")

    queries = state.get("search_queries") or DEFAULT_QUERIES
    collected: list[dict[str, Any]] = []

    # 1. Retrieve candidate papers.
    for query in queries:
        LOGGER.info("Literature search: %s", query)
        collected.extend(search_papers(query))

    LOGGER.info("Retrieved %d raw paper records", len(collected))

    # 2. Deduplicate.
    papers = deduplicate_papers(collected)

    LOGGER.info(
        "Reduced to %d deduplicated paper records",
        len(papers),
    )

    # 3. Filter specifically for Fauxductivity.
    relevant_papers: list[dict[str, Any]] = []

    for paper in papers:
        score, matched_terms = score_relevance(paper)

        if is_relevant(paper):
            paper["fauxductivity_relevance_score"] = score
            paper["matched_relevance_terms"] = matched_terms
            relevant_papers.append(paper)

    # 4. Highest relevance first.
    relevant_papers.sort(
        key=lambda paper: paper.get(
            "fauxductivity_relevance_score", 0
        ),
        reverse=True,
    )

    # 5. Assign IDs AFTER filtering so IDs are clean and contiguous.
    for index, paper in enumerate(relevant_papers, 1):
        paper["paper_id"] = f"P{index:03d}"

    LOGGER.info(
        "Retained %d papers relevant to Fauxductivity",
        len(relevant_papers),
    )

    # 6. Generate the summary using only retained papers.
    lines = [
        "# Literature Summary",
        "",
        (
            f"Retrieved {len(collected)} raw records, reduced to "
            f"{len(papers)} deduplicated records, and retained "
            f"{len(relevant_papers)} papers directly relevant to "
            "artificial or automated behavioural computer interaction."
        ),
        "",
    ]

    for paper in relevant_papers:
        matched = ", ".join(
            paper.get("matched_relevance_terms", [])
        )

        lines.append(
            f"- **{paper['paper_id']} — {paper['title']}** "
            f"({paper['year']}; {paper['source']}). "
            f"Relevance score: {paper['fauxductivity_relevance_score']}. "
            f"Matched terms: {matched}. "
            f"Source: {paper['url']} | DOI: {paper['doi']}"
        )

    return {
        "search_queries": queries,
        "papers": relevant_papers,
        "literature_summary": "\n".join(lines),
    }