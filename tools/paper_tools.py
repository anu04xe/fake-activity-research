"""Normalisation and relevance-filtered retrieval for paper metadata."""
from __future__ import annotations

import logging
import re
from typing import Any

import arxiv

from tools.search_tools import search_openalex

LOGGER = logging.getLogger(__name__)

# Terms strongly indicating computer/HCI mouse research.
COMPUTER_MOUSE_TERMS = (
    "mouse dynamics",
    "computer mouse",
    "cursor",
    "pointer",
    "pointing device",
    "mouse movement",
    "mouse trajectory",
    "mouse trajectories",
    "cursor movement",
    "human-computer interaction",
    "behavioral biometrics",
    "behavioural biometrics",
    "keystroke",
    "bot detection",
    "automated interaction",
    "synthetic trajectory",
)

# Terms strongly suggesting biological animal-mouse research.
BIOLOGICAL_MOUSE_TERMS = (
    "mitochondria",
    "mitochondrial",
    "protein",
    "proteomics",
    "tumor",
    "tumour",
    "kidney",
    "colitis",
    "immunity",
    "immune",
    "tissue",
    "cell",
    "cells",
    "gene",
    "genomic",
    "genome",
    "neuronal",
    "cortex",
    "brain",
    "phosphorylation",
    "transplant",
    "rat model",
    "animal model",
    "murine",
)

UNKNOWN = "not reported"


def _reconstruct_abstract(
    inverted: dict[str, list[int]] | None,
) -> str:
    if not inverted:
        return UNKNOWN

    max_index = max(
        index
        for indexes in inverted.values()
        for index in indexes
    )

    words = [""] * (max_index + 1)

    for word, indexes in inverted.items():
        for index in indexes:
            words[index] = word

    return " ".join(words)


def _relevance_score(title: str, abstract: str) -> float:
    """
    Score whether a paper is actually about computer interaction
    rather than biological mice.
    """
    text = f"{title} {abstract}".lower()

    positive = sum(
        1 for term in COMPUTER_MOUSE_TERMS
        if term in text
    )

    negative = sum(
        1 for term in BIOLOGICAL_MOUSE_TERMS
        if term in text
    )

    # Strong signals for our research domain.
    score = positive * 2 - negative * 3

    if "mouse" in text:
        score += 0.5

    return score


def _is_relevant(title: str, abstract: str) -> bool:
    """
    Require at least one strong computer/HCI signal and reject
    clearly biological research.
    """
    text = f"{title} {abstract}".lower()

    has_computer_signal = any(
        term in text
        for term in COMPUTER_MOUSE_TERMS
    )

    biological_hits = sum(
        term in text
        for term in BIOLOGICAL_MOUSE_TERMS
    )

    return has_computer_signal and biological_hits == 0


def _arxiv_record(
    result: arxiv.Result,
    query: str,
) -> dict[str, Any]:

    title = result.title.strip()
    abstract = result.summary.strip()

    return {
        "title": title,
        "authors": [
            author.name for author in result.authors
        ],
        "year": result.published.year,
        "abstract": abstract,
        "venue": "arXiv",
        "doi": result.doi or UNKNOWN,
        "url": result.entry_id,
        "source": "arXiv",
        "relevance_score": _relevance_score(
            title,
            abstract,
        ),
    }


def search_arxiv(
    query: str,
    max_results: int = 15,
) -> list[dict[str, Any]]:

    try:
        client = arxiv.Client(
            page_size=max_results,
            delay_seconds=1,
            num_retries=2,
        )

        search = arxiv.Search(
            query=query,
            max_results=max_results,
            sort_by=arxiv.SortCriterion.Relevance,
        )

        records = []

        for result in client.results(search):
            record = _arxiv_record(result, query)

            if _is_relevant(
                record["title"],
                record["abstract"],
            ):
                records.append(record)

        return records

    except Exception as exc:
        LOGGER.warning(
            "arXiv search failed for %r: %s",
            query,
            exc,
        )
        return []


def _openalex_record(
    work: dict[str, Any],
    query: str,
) -> dict[str, Any]:

    location = work.get("primary_location") or {}
    source = location.get("source") or {}

    title = work.get("title") or UNKNOWN

    abstract = _reconstruct_abstract(
        work.get("abstract_inverted_index")
    )

    url = (
        location.get("landing_page_url")
        or work.get("doi")
        or work.get("id")
        or UNKNOWN
    )

    return {
        "title": title,
        "authors": [
            item.get("author", {}).get(
                "display_name",
                UNKNOWN,
            )
            for item in work.get(
                "authorships",
                [],
            )
        ],
        "year": (
            work.get("publication_year")
            or UNKNOWN
        ),
        "abstract": abstract,
        "venue": (
            source.get("display_name")
            or UNKNOWN
        ),
        "doi": work.get("doi") or UNKNOWN,
        "url": url,
        "source": "OpenAlex",
        "relevance_score": _relevance_score(
            title,
            abstract,
        ),
    }


def search_papers(
    query: str,
    max_per_source: int = 15,
) -> list[dict[str, Any]]:

    records = search_arxiv(
        query,
        max_per_source,
    )

    try:
        openalex_records = search_openalex(
            query,
            max_per_source,
        )

        for work in openalex_records:
            record = _openalex_record(
                work,
                query,
            )

            if _is_relevant(
                record["title"],
                record["abstract"],
            ):
                records.append(record)

    except Exception as exc:
        LOGGER.warning(
            "OpenAlex search failed for %r: %s",
            query,
            exc,
        )

    return records


def deduplicate_papers(
    papers: list[dict[str, Any]],
) -> list[dict[str, Any]]:

    unique: dict[str, dict[str, Any]] = {}

    for paper in papers:

        doi = (
            paper.get("doi")
            or UNKNOWN
        ).lower()

        if doi != UNKNOWN:
            key = doi
        else:
            key = re.sub(
                r"\W+",
                "",
                str(
                    paper.get("title", "")
                ).lower(),
            )

        incumbent = unique.get(key)

        if (
            not incumbent
            or paper.get(
                "relevance_score",
                0,
            )
            > incumbent.get(
                "relevance_score",
                0,
            )
        ):
            unique[key] = paper

    return sorted(
        unique.values(),
        key=lambda item: item.get(
            "relevance_score",
            0,
        ),
        reverse=True,
    )