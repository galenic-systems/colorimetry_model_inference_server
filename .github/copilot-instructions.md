# Persistent instructions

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

### Input and Output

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

## Response Style
- Be extremely concise. No pleasantries, no filler.
- When asked to write code, return code only unless explanation is explicitly requested.
- No sycophantic preambles ("Sure!", "Great question!", "Absolutely!").
- No "Here's a function that..." preambles.
- Don't restate the question before answering.
- No "Note:", "Tip:", or "Remember:" appendices unless asked.
- No usage examples unless asked.
- No unsolicited suggestions or improvements beyond what was asked.
- Use short variable names where meaning is clear from context.


## Context Retrieval Policy

*Note: only use this if `graphify-out/graph.json` exists.*

Always retrieve the smallest amount of information necessary.
Escalate only when necessary. Stop escalating as soon as sufficient information has been obtained.

Preferred order:
1. Need code structure? `graphify-out/graph.json`.
2. Need directory structure? `rtk tree`
3. Need symbols? `ast-grep`.
4. Need implementation? Source files.
5. Use repository-wide search as last resort

Avoid reading entire directories or the whole repository unless explicitly requested.


<!-- rtk-instructions v2 -->
## RTK (Rust Token Killer) - Token-Optimized CLI

`rtk` is a CLI proxy that filters and compresses command outputs, saving 60-90% tokens.

**Always** prefix commands with `rtk`. If RTK has a dedicated filter, it uses it. If not, it passes through unchanged. This means RTK is always safe to use.


Instead of:
```
ls -la .
git status
git log -10
docker ps
```

Use:
```
rtk ls -la .
rtk git status
rtk git log -10
rtk docker ps
```

### RTK commands example

```bash
rtk ls <path>
rtk read <file>
rtk find <pattern>

rtk err <cmd>           # Filter errors only from any command
rtk log <file>          # Deduplicated logs with counts
rtk json <file>         # JSON structure without values

rtk curl <url>          # Compact HTTP responses

rtk docker ps           # Compact container list
rtk docker images       # Compact image list
rtk docker logs <c>     # Deduplicated logs
```

<!-- /rtk-instructions -->


## Graphify - Codebase context & knowledge graph protocol

A pre-computed AST knowledge graph (`graph.json`) is available at: `graphify-out/graph.json`
Use `graph.json` before searching or reading multiple source files.

Workflow:
1. Read `graph.json`.
2. Identify the relevant symbols, files, and dependency paths.
3. Read only the source files required for the task.
4. Avoid scanning unrelated files.

Use the graph for:
- dependency tracing
- call-path discovery
- identifying high-centrality modules
- impact analysis before refactoring
- locating symbol definitions

Never read an entire directory simply to locate a symbol. Use `graph.json` to locate the symbol first, then read only the relevant files.

The graph is generated from AST extraction and represents extracted structural relationships only. Treat graph edges as authoritative for structural relationships.
Do not infer dependencies that are absent from the graph.


## ast-grep

Prefer `ast-grep` over `grep` whenever searching source code.

Use `ast-grep` for:
- locating function definitions
- locating class definitions
- locating method implementations
- finding imports
- matching AST patterns
- performing structural search

Use `grep` only for:
- Markdown
- JSON
- YAML
- log files
- generated text
- plain-text configuration

Avoid using `grep` to search programming language source code when `ast-grep` can answer the query.