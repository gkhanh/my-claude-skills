# My projects — repo-specific rules

Copy the matching block into that repo's `CLAUDE.md` (Domain rules /
Conventions / scopes). These rules belong to one repo only — never to the
global CLAUDE.md.

## Marketplace Payment & Billing — microservices, Java

- Stack: Java 21, Spring Boot 3, Kafka, PostgreSQL (one DB per service) +
  Flyway, Keycloak (OIDC), Angular, JUnit 5 + Testcontainers, Docker,
  Kubernetes (kind locally) + Helm, GitHub Actions, Prometheus/Grafana/OpenTelemetry.
- Services / commit scopes: `payment`, `executor`, `wallet`, `ledger`,
  `recon`, `payout`, `notification`, `events`, `frontend`, `infra`, `ci`, `deps`.
- Domain rules:
  - Money in VND as `long` (no minor unit). Never `double`/`float`.
  - Platform fee 5 % per payment order, rounded down; implemented in one
    domain class (e.g. `PlatformFeePolicy`) and unit-tested.
  - One payment order per seller in a cart.
  - Every PSP call, webhook and Kafka consumer is idempotent (idempotency key
    / processed-event table). State change + event via outbox.
  - Ledger is double-entry: every transaction's debits = credits, append-only.
  - Seller/user identity comes from the JWT (Keycloak roles → Spring
    authorities), never from request bodies or path params.
  - Refunds full/partial ≤ 30 days; payouts weekly, available balance
    ≥ 100.000 ₫, funds held 7 days.
- Architecture: stage 3 on purpose (learning + bank-style stack) — ADR-0001
  must say a real 1-person product would start as a modular monolith.
- Mode: `learn` for system design pieces, `ship` for boilerplate.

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

## finance-expense-tracker — web fullstack

- Stack: Spring Boot + MongoDB + Angular, Docker Compose, deployed on a VM.
- Scopes: `auth`, `expense`, `revenue`, `report`, `frontend`, `infra`, `ci`, `deps`.
- Known gaps (from audit): no backend tests, package `com.example`,
  non-conventional commit history (leave history, fix going forward).

## mbfs-dataset-crawler — Python tool / ML

- Stack: Python CLI pipeline, ONNX detection models, pytest.
- Scopes: `cli`, `sources`, `processors`, `store`, `models`, `docs`, `ci`.
- Known gaps: `.onnx` models tracked in git (move to LFS / object storage).
