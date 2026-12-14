# Layout — Python tool / CLI / ML / AI app

Examples: mbfs-dataset-crawler (CLI pipeline + ONNX detection models),
Loan Origination backend (FastAPI + async workers + LLM extraction).

## Common base (all Python projects)

```
<repo>/
├── pyproject.toml           # uv (preferred) or poetry; ruff, mypy, pytest config here
├── src/<package>/           # src layout: tests run against the installed package
├── tests/
│   ├── unit/                # no network, no Docker, < 1s each
│   ├── integration/         # DB / S3 / APIs faked with containers or fixtures
│   └── fixtures/
├── configs/                 # YAML/TOML run configs (datasets.yaml, model configs)
├── .env.example
└── <standard form>
```

Tooling: `ruff check` + `ruff format`, `mypy` (strict on core modules),
`pytest`. Entry points declared in `pyproject.toml` (`[project.scripts]`).

## Variant 1 — CLI / data pipeline

```
src/<package>/
├── cli.py            # argument parsing only; calls pipeline
├── pipeline.py       # orchestration of steps
├── sources/          # one module per external source (adapter pattern)
├── processors/       # pure transforms, easy to unit-test
├── store.py          # persistence (files, DB)
└── config.py         # load + validate config (pydantic)
```

Rule: `cli.py` contains no logic; every step can run without the CLI.

## Variant 2 — ML / AI artefacts

- Model weights, datasets and generated data **never in git**. Use Git LFS,
  DVC, or object storage (S3/HF Hub) and record the URI + checksum in config.
  `data/`, `models/`, `outputs/` are git-ignored.
- `notebooks/` is for exploration only; code reused twice moves into `src/`.
- Every model call records model id/version, prompt or config version, and
  input hash, so a result can be reproduced or audited.
- LLM output is untrusted input: validate with a pydantic schema before use.
- Evaluation lives in `src/<package>/eval/` with a fixed eval set in
  `tests/fixtures/` or remote storage; report metrics in PRs that change models
  or prompts.

## Variant 3 — FastAPI service (modular monolith)

```
src/<package>/
├── main.py                  # app factory, router registration
├── worker.py                # background job consumer (same codebase)
├── config.py                # pydantic-settings
├── modules/
│   └── <module>/            # e.g. applications, documents, extraction, review
│       ├── api.py           # routers + schemas
│       ├── service.py       # use cases
│       ├── domain.py        # rules / state machine — no FastAPI, no SQLAlchemy
│       ├── repository.py
│       └── public.py        # the ONLY import surface for other modules
└── shared/                  # db session, auth, logging, errors
migrations/                  # Alembic
```

Rules:
- Cross-module imports only via `public.py`; enforce with `import-linter`:

```ini
# .importlinter
[importlinter]
root_package = <package>

[importlinter:contract:review-uses-public-api-only]
name = review may only import documents through public.py
type = forbidden
source_modules =
    <package>.modules.review
forbidden_modules =
    <package>.modules.documents.service
    <package>.modules.documents.repository
    <package>.modules.documents.domain
```
  Add one contract per module pair that talks; run `lint-imports` in CI.
- Slow work (OCR, LLM, large files) never inside an HTTP request: return
  `202` + job id, the worker does it.
- Explicit state machine for long workflows; illegal transitions raise and are
  unit-tested; human decisions write an append-only audit row.

## CI

`uv sync` → `ruff check` → `ruff format --check` → `mypy` → `pytest tests/unit`
→ `pytest tests/integration` (with services) → commit lint.
