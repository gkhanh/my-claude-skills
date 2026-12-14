# Migration playbook — module → service (strangler style)

Each step ends deployable and reversible. Never combine steps in one PR.

## Step 1 — Boundary in code
- Define the module's public interface (Java: one facade/service package;
  Python: `public.py`).
- Replace every outside access to its internals/tables with calls to that
  interface.
- Enforce: ArchUnit (Java) / import-linter (Python) rule in CI.
- Done when: rule is green and no cross-module joins remain.

## Step 2 — Async contract
- For calls that don't need an immediate answer, publish an event instead
  (outbox table in the same transaction as the state change).
- Consumers are idempotent (processed-event table or natural idempotency key).
- Version event schemas (`payment.succeeded.v1`); add fields, never repurpose.
- Done when: the module can be slow or down for a minute without callers failing.

## Step 3 — Split data
- Move the module's tables to their own schema, then their own database.
- Replace remaining joins with: API call, event-fed local read model, or
  duplicated reference data.
- Backfill + dual-write only if unavoidable, with a reconciliation check.
- Done when: the module's DB credentials are the only ones that can read its tables.

## Step 4 — Split the deployable
- Same code, new entrypoint + container + pipeline.
- Route traffic behind a feature flag / gateway rule; run old and new paths,
  compare results (shadow traffic or reconciliation), then cut over.
- Add per-service dashboards, alerts, runbook before cut-over.
- Done when: 100 % traffic on the new path for an agreed period with no incidents.

## Step 5 — Delete the old path
- Remove dead code, flags, old tables. Leaving both alive is the most common failure.
- Update `docs/architecture.md`; mark the ADR accepted.

## Reverse direction (service → module)
Same steps backwards: route calls in-process, merge data into a schema of
the monolith, keep the event contract until all consumers are migrated.
