---
name: architecture-evolution
description: Decides when and how a codebase's structure should change as it grows — layered app to modular monolith to separate services (and back), splitting modules or databases, extracting a worker, and recording the decision as an ADR. Use for "should this be a microservice", "the project is getting big", "how do we split this", "monolith vs microservices", restructuring a repo, or writing an architecture decision record.
---

# Architecture Evolution

Structure follows **measured pressure**, not ambition. Every step toward more
distribution adds cost (deploys, network failures, eventual consistency,
debugging across processes). Take a step only when a signal says the current
structure costs more than that.

## 1. Locate the current stage

| Stage | Shape |
|---|---|
| 0 Script | one file / flat folder |
| 1 Layered app | one deployable, package by feature |
| 2 Modular monolith | one deployable, modules with enforced boundaries, own tables, in-process events |
| 3 Services | separate deployables, own DB each, async events between them |

Read the code (not only the docs) to decide the stage. Docs may be outdated.

## 2. Check signals

Use the table in `references/signals.md`. For each signal give the evidence
(git log, metric, incident, team fact). No evidence → no move.
Also check the "move down" signals: merging services back is a valid outcome.

Not valid reasons: "big companies do it", "it might grow", "looks better".
Valid but must be stated honestly: "learning goal" or "mirror a target
company's stack" for a portfolio project.

## 3. Propose, then record

1. Present 2–3 options (including "do nothing yet") with trade-offs:
   what gets easier, what gets harder, operating cost, effort.
2. Recommend one, with the signal that would change the recommendation.
3. After the user decides, write the decision record (in `docs/adr/` if the
   repo has it, else `docs/decisions/NNNN-<title>.md`) using
   `assets/adr-template.md`, and update `docs/architecture.md`.

## 4. Execute in reversible steps

Follow `references/migration-playbook.md`. Order is always:
boundary in code → async contract → split data → split deployable → delete
old path. One step per PR, each step deployable on its own.

## 5. Scale problems that do not need a new architecture

Measure first (p95 latency, DB CPU, slow query log, queue lag). Most load
problems are solved by an index, a cache, a read replica, batching, or moving
slow work to a background worker — see "Before restructuring" in
`references/signals.md`.
