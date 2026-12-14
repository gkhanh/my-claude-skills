---
name: project-bootstrap
description: Sets up or audits Khanh's standard repo form (README, CLAUDE.md, docs for architecture, workflow, test plan and decisions, commit checks, PR template, CI) and the code layout for web fullstack, microservices, or Python tool/ML/AI projects. Use when starting a new project or service, scaffolding a repo, asking "where should this code go", or checking an existing repo against the standard form.
---

# Project Bootstrap

Every repo has the same **form** and a **layout that fits its type**.

## The form

| File | Contents |
|---|---|
| `README.md` | what, why, how to run |
| `CLAUDE.md` (under 80 lines) | commands, domain rules, conventions, `Mode:`, links to docs |
| `docs/architecture.md` | context, components, data, key flows and their failures, limits |
| `docs/workflow.md` | prerequisites, setup, daily loop, release |
| `docs/test-plan.md` | unit, integration, end to end; critical cases; test data |
| `docs/decisions/` or `docs/adr/` | one record per trade-off |
| `.github/pull_request_template.md` | what and why, how tested, checklist |
| `.github/workflows/ci.yml` | build, test, commit message check |
| commit check | hook or commitlint config |

## New project

1. Ask what is not already said: type, stack, purpose, users, expected scale,
   mode (`ship` or `learn`). Do not scaffold before this is clear.
2. Create the form. Write `TBD — <question>` instead of inventing content.
3. Record the chosen layout and why as the first decision record.
4. Create the code skeleton; commit `chore: bootstrap project structure`.

## Existing repo (audit)

1. Change nothing. Report a table: form item, status, proposed action.
2. A document that already does the job counts (`.claude/CLAUDE.md`, `docs/adr/`,
   an architecture section in `PLAN.md`); link it instead of copying.
3. Keep the repo's conventions. Never overwrite a file.
4. Separate missing files (cheap) from layout changes (need a decision record and
   the user's go-ahead).

## Layouts (defaults; a decision record can override)

**Web fullstack:** `backend/`, `frontend/`, `docker-compose.yml`, `.env.example`.
Backend by feature (`expense/`, `auth/`, `shared/`), each with `api`, `application`,
`domain`, `infrastructure` once it has real rules. Frontend `core/`, `shared/`,
`features/`. Controllers call services, never repositories; never return database
entities; money as integers or `BigDecimal`.

**Microservices** (only with a stated reason, see `architecture-evolution`):
`services/<name>/`, `libs/` for event and API contracts only, `deploy/`. Each
service owns its database; events go through an outbox; consumers are idempotent;
`domain` has no framework imports (ArchUnit test).

**Python (tool, ML, AI):** `pyproject.toml`, `src/<package>/`, `tests/unit`,
`tests/integration`, `configs/`; ruff, mypy, pytest. Command-line files hold no
logic. Model weights and datasets never in git. Validate model output before use.
Slow work (OCR, LLM calls) runs in a worker, not inside a web request. Modules talk
only through `public.py`.

## Planned projects

- **Loan Origination** (FastAPI, PostgreSQL, S3, React): modular monolith plus a
  worker. Explicit status state machine; human decisions write an append-only audit
  row; no personal data in logs; private encrypted files.
- **mbfs-dataset-crawler** (Python command-line pipeline): keep model files out of git.
