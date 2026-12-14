# Workflow — {{PROJECT_NAME}}

## Prerequisites

{{PREREQUISITES}}

## Setup

```bash
{{SETUP_COMMAND}}
cp {{ENV_FILE_EXAMPLE}} .env   # fill values, never commit .env
```

## Daily loop

1. `git switch -c feat/<short-desc>` from an up-to-date `main`.
2. Code + tests. Run `{{TEST_COMMAND}}` and `{{LINT_COMMAND}}`.
3. Commit in small logical steps (Conventional Commits).
4. Open a PR using the template; CI must be green; squash or rebase merge.
5. Delete the branch.

## Running locally

```bash
{{RUN_COMMAND}}
```

## Release / deploy

{{DEPLOY_PROCESS}}

## Troubleshooting

| Symptom | Fix |
|---|---|
| | |
