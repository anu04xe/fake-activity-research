"""Filter papers for direct relevance to the Fauxductivity project."""
from __future__ import annotations
import json
from pathlib import Path
INPUT = Path("outputs/papers.json")
OUTPUT = Path("outputs/relevant_papers.json")
# Papers must match at least one DIRECT signal.
DIRECT_TERMS = [
    "bot detection",
    "detect bots",
    "web bot",
    "automated",
    "automation",
    "robotic imitation",
    "robotic",
    "simulated",
    "synthetic mouse",
    "synthetic trajectory",
    "human imitation",
    "non-human",
]
# Supporting signals make a paper stronger.
SUPPORT_TERMS = [
    "mouse movement",
    "mouse dynamics",
    "cursor movement",
    "cursor trajectory",
    "mouse behaviour",
    "mouse behavior",
    "keystroke",
    "keyboard",
    "clickstream",
    "anomaly detection",
    "one-class",
    "outlier detection",
    "behavioral biometrics",
]
def relevance_score(paper: dict) -> int:
    text = " ".join([
        str(paper.get("title", "")),
        str(paper.get("abstract", "")),
    ]).lower()
    direct_hits = sum(term in text for term in DIRECT_TERMS)
    support_hits = sum(term in text for term in SUPPORT_TERMS)

    # No direct project relevance = reject.
    if direct_hits == 0:
        return 0
    return direct_hits * 10 + support_hits
def main() -> None:
    if not INPUT.exists():
        raise FileNotFoundError(f"Cannot find {INPUT}")
    papers = json.loads(INPUT.read_text(encoding="utf-8"))
    relevant = []
    for paper in papers:
        score = relevance_score(paper)
        if score > 0:
            paper["fauxductivity_relevance_score"] = score
            relevant.append(paper)

    relevant.sort(
        key=lambda p: p["fauxductivity_relevance_score"],
        reverse=True,
    )

    OUTPUT.write_text(
        json.dumps(relevant, indent=2, ensure_ascii=False),
        encoding="utf-8",
    )

    print(f"Input papers: {len(papers)}")
    print(f"Relevant papers retained: {len(relevant)}")
    print(f"Saved to: {OUTPUT}")

    print("\nTOP RESULTS:")
    for paper in relevant[:20]:
        print(
            f"[{paper['fauxductivity_relevance_score']:>2}] "
            f"{paper.get('paper_id', 'N/A')} | "
            f"{paper.get('title', 'Untitled')}"
        )
if __name__ == "__main__":
    main()