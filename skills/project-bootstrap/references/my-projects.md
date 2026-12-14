# My projects — repo-specific rules

Copy the matching block into that repo's `CLAUDE.md` (Domain rules /
Conventions / scopes). These rules belong to one repo only — never to the
global CLAUDE.md.
The repo's own files win: this is a summary and can be out of date.

## Marketplace Payment & Billing — microservices, Java

- Stack: Java 21, Spring Boot 4.1, Maven, Kafka, PostgreSQL (one DB per
  service) + Flyway, Keycloak, Stripe (test mode), Angular, JUnit 5 +
  Testcontainers, Docker Compose, kind + Helm, GitHub Actions.
- Commit rules and scopes: the repo's `git-commit-rules` skill.
- Domain rules:
  - Money in VND as `long`. Never `double`, `float` or `BigDecimal`.
  - Platform fee 5 % per payment order, rounded down, only via `common` `Money`.
  - One payment order per seller in a checkout.
  - Every Stripe call, webhook and Kafka consumer is idempotent; state change +
    event via outbox. Ledger is double-entry and append-only.
  - Ownership comes from the JWT `sub`, never from ids sent by the client.
  - Refunds within 30 days; weekly payouts from 100,000 ₫; funds held 7 days.
- Architecture: separate services on purpose (learning + bank-style stack).
- Mode: `ship`, explaining each step.

## Loan Origination & Document Intelligence — Python + React + AWS

- Stack: Python (FastAPI) + async worker, PostgreSQL + Alembic, S3,
  OCR/LLM extraction, React + TypeScript, AWS with IaC, GitHub Actions.
- Modules / commit scopes: `applications`, `documents`, `extraction`,
  `review`, `frontend`, `infra`, `ci`, `deps`.
- Domain rules:
  - Application status is an explicit state machine
    (`DRAFT → SUBMITTED → EXTRACTING → IN_REVIEW → APPROVED | REJECTED`);
    illegal transitions raise and are unit-tested.
  - OCR/LLM never runs inside an HTTP request (202 + job id, worker does it).
  - LLM output is untrusted: validate with pydantic; store raw output,
    prompt version, model id.
  - Every human review decision writes an append-only audit row
    (who, when, what, why).
  - Documents contain PII: no PII in logs; S3 objects private + encrypted.
- Architecture: stage 2 modular monolith; first extraction candidate is the
  extraction worker.

## NeoBank (repo `finance-expense-tracker`) — personal banking, Java

- Stack: Java 25, Spring Boot 4, Gradle, PostgreSQL + Flyway, Kafka, Redis,
  Angular, JUnit 5 + Testcontainers, Docker Compose.
- Commit rules, branches and scopes: the repo's `git-workflow` skill.
- Domain rules:
  - Money is `long` minor units plus a currency code, only through
    `libs/common-money`.
  - Ledger is append-only and every journal entry sums to 0.
  - Balances never go negative; every write API takes an idempotency key.
- Mode: `ship`, explaining each step.

## mbfs-dataset-crawler — Python tool / ML

- Stack: Python CLI pipeline, ONNX detection models, pytest.
- Scopes: `cli`, `sources`, `processors`, `store`, `models`, `docs`, `ci`.
- Known gaps: `.onnx` models tracked in git (move to LFS / object storage).
