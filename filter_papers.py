import json

KEEP_IDS = {
    "P010",
    "P011",
    "P009",
    "P003",
    "P004",
    "P024",
    "P002",
    "P049",
    "P025",
    "P038",
}

with open("outputs/relevant_papers.json", "r", encoding="utf-8") as f:
    papers = json.load(f)

final_papers = [
    paper for paper in papers
    if paper.get("paper_id") in KEEP_IDS
]

with open("outputs/final_papers.json", "w", encoding="utf-8") as f:
    json.dump(final_papers, f, indent=2, ensure_ascii=False)

print(f"Kept {len(final_papers)} papers.")
for paper in final_papers:
    print(f"{paper['paper_id']} | {paper['title']}")