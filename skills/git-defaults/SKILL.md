---
name: git-defaults
description: Khanh's default git rules, for repos without their own — Conventional Commits with module scopes, splitting changes into logical commits, branch naming, PR descriptions, versioning and changelogs, commit-lint setup. Use whenever committing, writing a commit message or PR description, naming a branch, cleaning up history before a PR, tagging a release, or setting up commit linting. A repo's own git skill or CLAUDE.md git rules replace these.
---

# Git Defaults

**Check the repo first.** If its `CLAUDE.md` or `.claude/skills/` sets git
rules (branches, commit cadence, message format), follow those wherever they
differ from this file.

Goal: anyone (including me in 6 months, or an interviewer) can read `git log`
and understand what changed and why, and tools can build the changelog.

## Commit message

```
<type>(<scope>)<!>: <imperative summary, lower case, no period>

<body: WHY — the problem, the reason for this approach, rejected alternative>

<footer: BREAKING CHANGE: ...  |  Refs: #12>
```

- The whole first line is 72 characters or fewer.
- Types: `feat` `fix` `refactor` `perf` `test` `docs` `style` `build` `ci` `chore` `revert`.
- Scope = a module/service/feature name from the repo's `CLAUDE.md` scope list
  (e.g. `payment`, `ledger`, `auth`, `extraction`, `frontend`, `ci`, `deps`).
  Omit the scope when the change is truly repo-wide.
- `!` + `BREAKING CHANGE:` footer when an API, event schema, CLI flag or
  config key changes incompatibly.
- Body is required when the "why" is not obvious from the summary.
- No AI attribution, no `Co-authored-by` for AI tools.

## When asked to commit

1. `git status` and `git diff` (staged + unstaged). Never stage with `-A`
   blindly: check for secrets, `.env`, build output, model/data files.
2. Group the changes into logical units (one reason to change each). A unit
   must build and pass tests on its own. If unrelated changes are mixed in
   one file, stage hunks (`git add -p`) or tell the user.
3. Write one message per unit; show the plan (list of commits) before
   committing if there is more than one.
4. Commit, then `git log --oneline -n <k>` to confirm.

Good vs bad: see `references/examples.md`.

## Branches and PRs

- `main` is always deployable and never committed to directly — every change
  goes through a branch + PR. Branches: `feat/<desc>`, `fix/<desc>`,
  `hotfix/<desc>` (urgent production fix), `chore/<desc>`, `docs/<desc>`
  (kebab-case, ≤ 5 words).
- Branches live ≤ 2–3 days; rebase on `main` before opening the PR.
- Solo / small team → trunk-based (`main` + short branches). Add `develop` or
  `release/*` only when there is a real release train that needs it
  (e.g. a company repo that already uses Git Flow — then follow the repo).
- PR description = the repo's PR template: what + why, how tested, checklist.
- Merge with squash (when the branch history is noisy) or rebase (when each
  commit is already clean). Delete the branch after merge.

## Code review

- Keep PRs small (< ~400 changed lines). Solo: re-read your own diff on
  GitHub the next day before merging, as if someone else wrote it.
- When reviewing: separate "must fix" (bug, security, data loss) from `nit:`,
  and give the why for each comment.

## Versioning

- SemVer: MAJOR = breaking, MINOR = feat, PATCH = fix. `0.x` while unstable.
- Monorepo with independent services: tags `<service>-vX.Y.Z`.
- Changelog generated from commits (release-please or git-cliff), not by hand.

## Setting up enforcement

Local hook + CI check, details in `references/setup.md`. Local hooks can be
skipped with `--no-verify`; CI is the real gate.
