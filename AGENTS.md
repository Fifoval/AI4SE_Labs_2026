# AGENTS.md

This file provides guidance to coding agents working in this repository. Claude Code loads it through `CLAUDE.md` (`@AGENTS.md`).

## What this repo is

Student fork of the AI4SE course labs (`upstream` = course repo `Neltharion59/AI4SE_Labs_2026`, `origin` = the student's fork). Each `Week_XX_<Topic>/` holds the assignments for one lab; each task folder contains the assignment text (`Task_N.md`) plus the student's solution (scripts, data, outputs, `REPORT.md`). Tasks are independent mini-projects, not one application. There is no top-level build, lint or test setup.

- New assignments arrive from upstream: `/sync-upstream` (`git fetch upstream` + merge `upstream/main` into `main`).
- Always read the task's `Task_N.md` first. It lists the required OUTPUT and often hard constraints (e.g. allowed models).

## Conventions

- `REPORT.md` files are written in **Slovak**, short, in a natural first-person student voice; no mention of which Claude model or chat was used. Code, identifiers and comments stay in English.
- LLM-calling code uses the **OpenAI API** (`openai` / `langchain-openai`), key in a per-task `.env` (`OPENAI_API_KEY`, loaded via `python-dotenv`; `.env` is git-ignored, see `.env.example`). Only the course-allowed models may be used: `gpt-6-luna`, `gpt-5.6-luna`, `gpt-5.4-nano`, `gpt-5-nano`, `gpt-5-mini`, `gpt-4.1-nano`, `gpt-4o-mini` (enforced in code, e.g. `ALLOWED_MODELS` in Week 6 `solve.py`).
- Scripts resolve paths relative to their own file (`Path(__file__)`), document usage in the module docstring, and write results into the task folder (`results/`, `output/`, `runs/`).
- Python 3.13 on Windows; each project uses its own venv (`.venv` inside the task folder) installed from its `requirements.txt`.

## Projects with code

### Week 03 – Prompting (text-to-SQL over a restaurants SQLite DB)
- `Task_1/prompts/` – three prompt variants (P1_RTF, P2_FewShot, P3_CoT).
- `Task_2/` – predictions per prompt in `predictions/` (`.run_*.json` hold model/timing metadata); `python evaluate_all.py` scores them against `data/restaurants_dataset.csv` via `data/evaluate_retrieval_predictions.py` (row-multiset comparison), `python plot_results.py` plots.
- `Task_3/metric.py`, `Task_4/analysis.py` – custom metric and repeated-run consistency analysis over `Task_4/runs/<model>/runN/`.

### Week 04 – Requirements (`Week_04_Requirements/Task_1`)
LangGraph multi-agent network that turns a corpus of e-mails/notes (`data/corpus`) into a refined requirements document.
- Run: `python main.py --input data/corpus [--output output] [--no-cache]`; `python main.py --diagram` prints the graph as Mermaid (no API key needed).
- `req_network/graph.py` wires the nodes; `agents.py` implements them; `prompts.py` / `schemas.py` hold prompts and Pydantic output schemas; `config.py` holds per-role models (overridable via `MODEL_*` env vars), batching/concurrency limits, priority scale and source-authority tiers.
- LLM answers are cached in `output/.cache/`; delete it or pass `--no-cache` to force fresh calls.

### Week 05 – Designing
Architecture exploration + ADR work over requirements in `Tasks/data/`. Task 3 produced the repo-level skills `.claude/skills/architecture-exploration` and `.claude/skills/architecture-decision-record`; `Task_3/tools/jsonl_to_md.py` converts session transcripts to Markdown.

### Week 06 – Implementation (RAG code generation, `Week_06_Implementation/Assignments`)
Pipeline chained across task folders (later tasks import earlier ones via `sys.path`):
1. `Task_2/chunk_repo.py` – AST-chunks the `AI4SE_Playground` repo → `chunks.json`.
2. `Task_3/embed_chunks.py` – sentence-transformers embeddings → `embeddings.npy` + `store.json` (`EmbeddingStore`).
3. `Task_4/match.py` – top-n retrieval; `python match.py "<task text>" [-n 5]`, `python match.py --eval` ranks targets for every entry in `missing_code.json`.
4. `Task_5/solve.py [--model gpt-5-mini] [--restore]` – fills each stubbed method listed in `missing_code.json` via LLM and runs tests. **It rewrites files in `AI4SE_Playground/playground/playground/` in place**; `--restore` copies the stubbed originals back from `Task_5/original/` first. Per-run outputs live in `Task_5/runN/`.

Playground tests (stdlib `unittest`), run from `AI4SE_Playground/playground`:
```
python -m unittest discover -s tests -t .
python -m unittest tests.test_orders.OrderStateMachineTests.test_<name>   # single test
```

### Week 08 – Dissecting
Exercises on configuring Claude Code itself (system prompt, slash commands, output styles, settings). Settings changes made for these tasks (`.claude/settings.json`, `.claude/commands/`, `.claude/output-styles/`) must be kept, as the redacted config is submitted at the end.
