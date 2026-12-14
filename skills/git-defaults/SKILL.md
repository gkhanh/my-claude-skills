---
name: git-defaults
description: Khanh's default git rules, for repos without their own — Conventional Commits with module scopes, splitting changes into logical commits, branch naming, PR descriptions, versioning and changelogs, commit-lint setup. Use whenever committing, writing a commit message or PR description, naming a branch, cleaning up history before a PR, tagging a release, or setting up commit linting. A repo's own git skill or CLAUDE.md git rules replace these.
---

# Git Defaults

**Check the repo first.** If its `CLAUDE.md` or `.claude/skills/` sets git rules,
follow those wherever they differ from this file.

## Commit message

```
<type>(<scope>)<!>: <imperative summary, lower case, no period>

<body: why — the problem, the reason for this approach, rejected alternative>

<footer: BREAKING CHANGE: ...  |  Refs: #12>
```

- The whole first line is 72 characters or fewer.
- Types: `feat` `fix` `refactor` `perf` `test` `docs` `style` `build` `ci` `chore` `revert`.
- Scope is a module or feature name from the repo; omit it for repo-wide changes.
- `!` plus a `BREAKING CHANGE:` footer when an API, event or config changes incompatibly.
- Body required when the why is not obvious.
- No AI attribution and no `Co-authored-by` for AI tools.

| Instead of | Write |
|---|---|
| `update README` | `docs: add local setup to readme` |
| `add email otp when no auth app` | `feat(auth): send otp by email without authenticator app` |
| one commit for a whole app | one commit per feature |

## When asked to commit

1. Read `git status` and `git diff`. Never stage with `-A` blindly; check for
   secrets, `.env`, build output and data files.
2. Group changes into logical units, one reason to change each, each passing tests.
3. Show the list of commits first if there is more than one.
4. Commit, then confirm with `git log --oneline`.

## Branches, PRs, review

- `main` is always deployable; every change goes through a branch and a PR.
- Names: `feat/`, `fix/`, `hotfix/` (urgent production fix), `chore/`, `docs/`.
- Branches live 2–3 days at most; rebase on `main` before the PR; delete after merge.
- Add `develop` or `release/*` only when there is a real release train.
- PR text: what and why, how it was tested.
- Keep PRs under about 400 changed lines. Solo, re-read your diff before merging.
- In review, separate "must fix" from `nit:` and give the why for each.

## Versions

- SemVer: MAJOR breaking, MINOR feature, PATCH fix; `0.x` while unstable.
- Generate the changelog from commits (release-please or git-cliff).

## Enforcing the rules

A `commit-msg` hook locally (commitlint where the repo has Node, otherwise
`pre-commit` with `conventional-pre-commit`, or a small shell hook), plus the same
check in CI. Hooks can be skipped, so CI is the real gate.
