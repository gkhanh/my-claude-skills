---
name: project-bootstrap
description: Sets up or audits Khanh's standard repo form (README, CLAUDE.md, docs/architecture|workflow|test-plan|decisions, commit linting, PR template, CI) and the code layout for web fullstack, microservices, or Python tool/ML/AI projects. Use when starting a new project or service, scaffolding a repo, asking "where should this code go", or checking an existing repo against the standard form.
---

# Project Bootstrap

Every repo I own has the same **form** (same files, same docs, same commit
rules) but a **layout that fits its type**. The form is fixed; the layout is a
default that can be overridden with a decision record.

## The standard form

```
<repo>/
├── README.md                 # what, why, how to run — for humans
├── CLAUDE.md                 # repo-specific rules + commands — for AI
├── docs/
│   ├── architecture.md       # context, components, data, key flows
│   ├── workflow.md           # dev setup, run, branch, release
│   ├── test-plan.md          # test levels, what is tested where
│   └── decisions/            # ADRs: 0001-*.md, ...
├── .github/
│   ├── pull_request_template.md
│   └── workflows/ci.yml      # build + test + commit lint
└── commit linting            # commitlint.config.mjs OR .pre-commit-config.yaml
```

Templates for all of these are in `assets/`.

## Mode A — new project

1. Ask (skip what the user already said): project type, stack, one-sentence
   purpose, main users, expected scale, mode (`ship` or `learn`). Do not scaffold before this is clear.
2. Read the layout reference for the type:
   - Web fullstack (Spring Boot / FastAPI + Angular / React): `references/layout-web-fullstack.md`
   - Microservices (several deployables, broker, K8s): `references/layout-microservices.md`
   - Python tool / CLI / ML / AI app: `references/layout-python.md`
3. Copy the form:
   `python3 <skill-dir>/scripts/bootstrap.py <repo> --type <web|services|python> --name "<Project Name>"`
   (on Windows use `py` instead of `python3`).
   The script never overwrites existing files; it reports what it created,
   what it skipped, and which `{{PLACEHOLDERS}}` remain.
4. Fill every placeholder from what the user told you. If unknown, write
   `TBD — <question to answer>` instead of inventing content.
   For my own known projects, start from `references/my-projects.md`
   (domain rules, scopes, stack) instead of asking again.
5. Write the first decision record (`docs/decisions/0001-*.md`, or in
   `docs/adr/` if the repo has it) recording the chosen layout and why
   (copy `assets/docs/decisions/0000-template.md`).
6. Create the code skeleton from the layout reference. First commit:
   `chore: bootstrap project structure`.

## Mode B — existing repo (audit)

1. Run `python3 <skill-dir>/scripts/bootstrap.py <repo> --type <t> --dry-run`
   to list which parts of the form are missing.
2. Read the code before judging the layout. Report as a table:
   form item / status / proposed action. Separate **form gaps** (cheap, add
   now) from **layout changes** (need an ADR, do later in small PRs).
3. An audit changes nothing. If `CLAUDE.md` has no `Mode:`, ask which mode
   (`ship` or `learn`) and add it only after the user agrees.
4. Do not move or rename code without the user's go-ahead. Adding missing docs
   is fine; restructuring is a proposal.

## Adjusting for one project

The global skills are the template; a project stores only what differs.

1. Commands, domain rules, scopes and `Mode:` go in `<repo>/CLAUDE.md`.
2. A different way of working (git, tests, review) goes in
   `<repo>/.claude/skills/<repo>-<topic>/SKILL.md`, holding only the differences.
3. Never reuse a global skill's name: the personal skill wins and the project
   one is ignored.
4. A rule repeated in several projects moves up into the global setup.

## Rules for the files

- `CLAUDE.md` stays under ~80 lines: commands, domain rules, conventions,
  pointers to docs. Architecture prose goes in `docs/architecture.md`.
- Domain rules that only matter for this repo (money handling, PII, model
  licences) go in the repo `CLAUDE.md`, never in a global skill.
- Docs describe the current state. Outdated docs are worse than none:
  update them in the same PR as the code change.
- If the repo already has a convention that conflicts with this skill, keep
  the repo's convention and note it in the audit.
- A document that already does a form file's job counts (`.claude/CLAUDE.md`,
  `docs/adr/`, an architecture section in `PLAN.md`); link it, do not copy it.
