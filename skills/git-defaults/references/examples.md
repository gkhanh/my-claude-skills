# Commit examples

## Rewrites of real-style messages

| Before | After |
|---|---|
| `Full stack finance tracker app completed` | Should have been ~10 commits, e.g. `feat(expense): add create and list endpoints`, `feat(auth): add jwt login`, `feat(frontend): add expense form`, `build: add docker-compose for mongo, api and web` |
| `add email send otp when user dont have ggoogle auth app` | `feat(auth): send otp by email when user has no authenticator app` |
| `update README` | `docs: add demo link and local setup to readme` |
| `Refactor OAuthService to return user info and handle avatar updates` | Two changes → `refactor(auth): return user info from oauth service` + `feat(auth): update avatar from google profile` |
| `Remove internet_archive references and related code from sources, tests, and documentation` | `refactor(sources)!: remove internet archive source` + body: why it was removed; footer `BREAKING CHANGE: "internet_archive" is no longer a valid source in datasets.yaml` |

## With body

```
fix(ledger): reject entry when debit and credit totals differ

A partial refund created a credit without the matching debit because the
fee line was computed after the amount check. Validate the balanced entry
set as a whole before persisting.

Refs: #42
```

```
perf(extraction): cache ocr output by document hash

Re-running review on the same upload called OCR again (~4 s, paid API).
Cache key is sha256 of the file; entries expire after 30 days.
```

## Splitting a mixed working tree

Changed: `PaymentService.java` (bug fix + rename), `README.md`, `build.gradle` (new dep for the fix).

1. `refactor(payment): rename calc to computeFee` — rename only
2. `fix(payment): round platform fee down to whole vnd` — fix + dependency + test
3. `docs: document fee rounding rule`
