# CLAUDE.md

## About the project

Web app for colorimetry model inference. The user enters RGB channel values, picks a model, and sees the predicted concentration right away, without a page reload.

### Open science

This project is part of Galenic's science contribution.

- The GitHub repository is **public**. Never commit secrets, credentials, server addresses, private data or internal-only information. Use placeholders in docs and config.
- The Google Colab notebooks used to train the models are also open.

### Docs (source of truth)

- `docs/specs/001-mvp.md`: MVP scope, API, validation, tests, acceptance criteria.
- `docs/design-system.md`: brutalist design system using Galenic colors. All UI must follow it.

Read the relevant doc before implementing. If code and docs disagree, ask; don't guess.

### Input and output

- Input: R, G, B, each a decimal from 0 to 255 with at most 2 decimal places (e.g. `180.92`).
- Output: predicted `concentration` in **ppm**, shown to 3 decimal places.
- No out-of-range warnings. Fe and Pb have different training ranges.

### Models

Pre-trained scikit-learn models, serialized as `.joblib` in `models/`. The user picks one from the files available.

| Key  | File                              | Predicts             |
| ---- | --------------------------------- | -------------------- |
| `fe` | `fe_concentration_model.joblib`   | Iron (Fe), ppm       |
| `pb` | `lead_concentration_model.joblib` | Lead (Pb), ppm       |

- Both are `RandomForestRegressor`, 100 trees, features `channel_r`, `channel_g`, `channel_b`.
- Saved with scikit-learn **1.6.1**, so pin that exact version.
- Pass input as a DataFrame with `feature_names_in_` as columns.
- `joblib.load` runs pickle: load only from `models/`, never from user-supplied files.

### Tech stack

- Python 3.12+, FastAPI, Uvicorn, Pydantic v2
- Jinja2 templates
- htmx for dynamic HTML
- Alpine.js for client-side interactivity
- uv for dependencies (`pyproject.toml` + `uv.lock`)
- pytest + httpx for tests

### Commands

```bash
uv sync                                  # install
uv run uvicorn app.main:app --reload     # dev server
uv run pytest                            # tests
```

### Deployment

VPS with no Docker. Uvicorn runs as a systemd service behind Nginx.

---

## Response style

- Be extremely concise. No pleasantries, no filler.
- When asked to write code, return code only unless explanation is explicitly requested.
- No sycophantic preambles ("Sure!", "Great question!", "Absolutely!").
- No "Here's a function that..." preambles.
- Don't restate the question before answering.
- No "Note:", "Tip:", or "Remember:" appendices unless asked.
- No usage examples unless asked.
- No unsolicited suggestions or improvements beyond what was asked.
- Use short variable names where meaning is clear from context.

## Context retrieval policy

Retrieve the smallest amount of information necessary. Escalate only when needed, and stop once you have enough.

Preferred order:
1. Code structure: `graphify-out/graph.json` (only if it exists).
2. Directory structure: `rtk tree`.
3. Symbols: `ast-grep`.
4. Implementation: source files.
5. Repository-wide search, as a last resort.

Don't read entire directories or the whole repository unless explicitly asked.

## Graphify

If `graphify-out/graph.json` exists, read it before searching or reading multiple source files. Use it to locate symbols, trace dependencies and assess impact, then read only the files you need. Treat graph edges as authoritative, and don't infer dependencies that are absent from the graph.

## ast-grep

Prefer `ast-grep` over `grep` for source code: definitions, imports, structural patterns. Use `grep` only for Markdown, JSON, YAML, logs, and plain-text config.

## RTK

Prefix shell commands with `rtk` (e.g. `rtk ls`, `rtk tree`, `rtk git status`, `rtk read <file>`). It passes through unchanged when it has no filter for a command.
