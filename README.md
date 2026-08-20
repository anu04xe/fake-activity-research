# Simulated Activity Research Multi-Agent System

An evidence-constrained Python/LangGraph workflow for investigating simulated computer activity and artificial mouse interactions. It searches arXiv and OpenAlex for papers, and DataCite plus Zenodo for public dataset candidates. It preserves source URLs/DOIs, does not invent unavailable metadata, and treats every novelty claim as provisional.

## Setup

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
python main.py "Your research question"
```

`GOOGLE_API_KEY` is optional for this version. `langchain-google-genai` is included and its client configuration is checked, but the report generation is deliberately deterministic/source-constrained: an LLM is not asked to produce citations or unsupported factual claims.

## Workflow

`START → literature_agent → dataset_agent → gap_agent → critic_agent → methodology_agent → END`

The shared `ResearchState` has the question, queries, papers, datasets, summaries, gaps, reviewer feedback, methodology, and final report. Console logging identifies each active agent and source query.

## Outputs

- `outputs/papers.json` and `outputs/datasets.json`: source-backed records.
- `outputs/literature_summary.md`, `outputs/research_gaps.md`, `outputs/reviewer_report.md`, `outputs/methodology.md`, and `outputs/final_report.md`.

Dataset catalogue results are discovery candidates, not confirmed fit. Fields unavailable from catalogue metadata are `not reported`; users must inspect the preserved landing page before using a dataset. The protocol explicitly prohibits treating ordinary unlabeled human traces as mouse-jiggler traces.
