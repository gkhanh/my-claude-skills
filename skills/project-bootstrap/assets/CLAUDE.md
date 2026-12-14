# {{PROJECT_NAME}}

{{ONE_SENTENCE_PURPOSE}}

Type: {{PROJECT_TYPE}} · Stack: {{STACK}}
Mode: {{MODE}}   <!-- ship | learn — see ~/.claude/CLAUDE.md -->

## Commands

```bash
{{SETUP_COMMAND}}        # first-time setup
{{RUN_COMMAND}}          # run locally
{{TEST_COMMAND}}         # all tests
{{LINT_COMMAND}}         # lint / format check
```

## Where things are

- Architecture, components, key flows: `docs/architecture.md`
- Dev workflow, branching, release: `docs/workflow.md`
- What is tested where: `docs/test-plan.md`
- Why things are the way they are: `docs/decisions/`

## Domain rules (must hold)

- {{DOMAIN_RULE_1}}
- {{DOMAIN_RULE_2}}

## Conventions in this repo

- Code is organised by feature; see the layout section in `docs/architecture.md`.
- Commits: Conventional Commits, scopes: {{COMMIT_SCOPES}}.
- {{REPO_SPECIFIC_CONVENTION}}

## Do not

- Commit secrets; config comes from env vars ({{ENV_FILE_EXAMPLE}}).
- {{REPO_SPECIFIC_DONT}}
