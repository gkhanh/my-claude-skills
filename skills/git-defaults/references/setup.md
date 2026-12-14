# Enforcing commit rules

## Repo with a root package.json (JS/TS or monorepo tooling)

```bash
npm i -D @commitlint/cli @commitlint/config-conventional husky
npx husky init
echo 'npx --no -- commitlint --edit "$1"' > .husky/commit-msg
```

`commitlint.config.mjs`:

```js
export default {
  extends: ['@commitlint/config-conventional'],
  rules: {
    'header-max-length': [2, 'always', 72],
    'scope-enum': [2, 'always', ['auth', 'expense', 'report', 'frontend', 'ci', 'deps']],
  },
};
```

## Repo without Node (Java / Python)

Don't add a package.json just for linting. Use `pre-commit`:

```yaml
# .pre-commit-config.yaml
repos:
  - repo: https://github.com/compilerla/conventional-pre-commit
    rev: v4.0.0   # `pre-commit autoupdate` for latest
    hooks:
      - id: conventional-pre-commit
        stages: [commit-msg]
```

```bash
pipx install pre-commit
pre-commit install --hook-type commit-msg
```

## CI gate (works everywhere, no extra dependency)

```yaml
commit-messages:
  if: github.event_name == 'pull_request'
  runs-on: ubuntu-latest
  steps:
    - uses: actions/checkout@v4
      with: { fetch-depth: 0 }
    - env:
        BASE_REF: ${{ github.base_ref }}
      run: |
        pattern='^(feat|fix|docs|style|refactor|perf|test|build|ci|chore|revert)(\([a-z0-9-]+\))?!?: .+$'
        subjects=$(git log --format=%s "origin/$BASE_REF..HEAD" | grep -v '^Merge' || true)
        bad=$( { echo "$subjects" | grep -vE "$pattern" || true; echo "$subjects" | awk 'length($0) > 72'; } | grep . || true)
        if [ -n "$bad" ]; then echo "$bad"; exit 1; fi
```

## Changelog / release

- `release-please` (GitHub Action): opens a release PR with version bump +
  CHANGELOG from commits; supports monorepos with per-package versions.
- `git-cliff`: single binary, generates CHANGELOG.md from commits locally or in CI.

## Fixing history before a PR (own branch only, never on main)

```bash
git rebase -i origin/main      # reword / squash / split commits
git push --force-with-lease
```
