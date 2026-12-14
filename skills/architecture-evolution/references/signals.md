# Signals

## Move up

| Signal | Evidence to collect | Typical move |
|---|---|---|
| Unrelated features keep touching the same files | `git log --name-only` — files changed by many different feature branches | 1 → 2: split into modules |
| Module reads another module's tables / internals | grep, ArchUnit / import-linter violations | stay at 2, add a public interface, enforce it |
| One part needs very different scaling | CPU/memory/queue metrics: e.g. OCR/LLM worker saturated while API idle | 2 → 3 for that part only (often just a separate worker process) |
| Different release cadence | deploy log: module X ships daily, rest weekly; deploys block each other | extract X |
| Failure isolation | incident: non-critical part (notifications) took down critical path (payments) | extract + async boundary |
| Separate team ownership | different team, on-call, roadmap | extract along that team's boundary |
| Compliance / data boundary | PCI card data, PII, data residency | extract with its own store and access policy |
| Different runtime / language need | GPU model serving vs JVM API | separate deployable |

## Move down (merge back)

- Two services always change and deploy together.
- Most requests need a synchronous chain A → B → C (distributed monolith).
- A service has no independent load, data or team — it is a module with a network hop.

## Before restructuring — cheaper fixes

| Symptom | Try first |
|---|---|
| Slow queries | index, query plan, N+1 fix, pagination |
| Read-heavy load | cache (with explicit invalidation), read replica |
| Slow request | move work to a background job, return 202 |
| Big tables | partition by time, archive old data |
| Spiky load | queue + worker with backpressure |
| Hard-to-change code | modularise inside the monolith (stage 2) |

## Reference: my projects

- Marketplace Payment & Billing — built at stage 3 on purpose (learning +
  bank-style stack). ADR must say a real 1-person product would start at 2.
- Loan Origination — stage 2 (API + worker from one codebase). First
  extraction candidate: the extraction worker (different scaling and cost).
- NeoBank (repo `finance-expense-tracker`) — stage 2 core (modular monolith for
  everything that moves money) plus separate identity and notification services.
- mbfs-dataset-crawler — stage 1 CLI pipeline; no service split needed.
