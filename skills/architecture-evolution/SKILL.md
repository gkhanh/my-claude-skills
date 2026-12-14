---
name: architecture-evolution
description: Decides when and how a codebase's structure should change as it grows — layered app to modular monolith to separate services (and back), splitting modules or databases, extracting a worker, and recording the decision as an ADR. Use for "should this be a microservice", "the project is getting big", "how do we split this", "monolith vs microservices", restructuring a repo, or writing an architecture decision record.
---

# Architecture Evolution

Structure follows **measured pressure**, not ambition. Each step toward more
distribution adds cost: deploys, network failures, eventual consistency.

## 1. Find the current stage (read the code, docs may be outdated)

| Stage | Shape |
|---|---|
| 0 Script | one file or flat folder |
| 1 Layered app | one deployable, packaged by feature |
| 2 Modular monolith | one deployable, enforced module boundaries, own tables |
| 3 Services | separate deployables, own database each, async events |

## 2. Look for signals. No evidence, no move.

| Signal | Typical move |
|---|---|
| Unrelated features keep touching the same files (`git log --name-only`) | split into modules |
| A module reads another module's tables or internals | add a public interface and enforce it |
| One part needs very different scaling or runtime (queue lag, GPU) | extract that part, often just a worker |
| Different release cadence, or a separate team | extract along that line |
| A non-critical part takes down a critical one | extract behind an async boundary |
| Card data, personal data or residency rules | extract with its own store and access policy |

Merge back when two services always deploy together, or most requests need a
synchronous chain across services.

Try these first: index or query fix, cache, read replica, background job,
partitioning, or modules inside the monolith.

"Big companies do it" is not a reason. "I want to learn it" is valid if said openly.

## 3. Propose, then record

1. Give 2–3 options including "do nothing yet", with what gets easier, what gets
   harder and the effort. Recommend one and the signal that would change it.
2. After the user decides, write the decision record in `docs/adr/` if the repo
   has it, else `docs/decisions/NNNN-<title>.md`, with: Status, Date, Context
   (with numbers), Options, Decision, Consequences, Revisit when.

## 4. Extract in reversible steps, one per PR

1. Boundary in code, enforced in CI (ArchUnit for Java, import-linter for Python).
2. Async contract: outbox table, idempotent consumers, versioned events.
3. Split data: own schema, then own database; no cross-module joins.
4. Split the deployable; shift traffic gradually with dashboards and a runbook.
5. Delete the old path. Leaving both alive is the most common failure.
