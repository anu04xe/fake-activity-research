"""Source-grounded research-gap analysis."""
from __future__ import annotations
import json
import logging
from typing import Any
from tools.llm_tools import ask_gemini
LOGGER = logging.getLogger(__name__)
def gap_agent(state: dict[str, Any]) -> dict[str, Any]:
    LOGGER.info("Running Gemini-powered gap_agent")
    papers = state.get("papers", [])
    # Only send papers already identified as directly relevant.
    relevant = [
        p for p in papers
        if p.get("fauxductivity_relevance_score", 0) > 0
    ]
    # Fallback if the main workflow has not yet incorporated scores.
    if not relevant:
        relevant = papers
    evidence = [
        {
            "paper_id": p.get("paper_id"),
            "title": p.get("title"),
            "year": p.get("year"),
            "abstract": p.get("abstract"),
            "url": p.get("url"),
        }
        for p in relevant[:20]
    ]
    prompt = f"""
You are the research-gap agent in an evidence-constrained
multi-agent research workflow.
PROJECT:
Fauxductivity: detection of artificial or simulated computer
activity that creates the appearance of genuine user activity.
Examples include mouse jigglers, repetitive automated cursor
movement, scripted interaction, and other forms of artificial
activity.
IMPORTANT:
Do NOT claim that a paper says something unless supported by the
provided title or abstract.
Do NOT invent citations.
Do NOT claim novelty or "first".
If evidence is insufficient, explicitly write "insufficient evidence".
The experimental direction currently available is mouse dynamics.
The future architecture may include keyboard dynamics, clickstream,
scrolling and other behavioral signals.
Analyze these retrieved papers:
{json.dumps(evidence, indent=2)}
Return markdown with exactly these sections:
# Directly Established Prior Work
List what the retrieved evidence clearly establishes.
# Closest Existing Work
Identify the papers most similar to Fauxductivity and explain why.
# Candidate Research Gaps
Identify only cautious, evidence-supported gaps.
# Proposed Contribution Boundary
Explain what Fauxductivity could contribute WITHOUT claiming novelty.
# Experimental Implications
State what experiments should be run immediately using a human
mouse-dynamics dataset plus reproducibly generated artificial
interaction traces.
Every factual claim about prior work must mention the relevant
paper_id in parentheses.
"""
    result = ask_gemini(prompt)
    return {
        "research_gaps": result,
    }