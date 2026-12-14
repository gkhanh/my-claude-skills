# Architecture — {{PROJECT_NAME}}

## 1. Context

Who uses the system, what it talks to (external APIs, PSPs, model providers).

```mermaid
flowchart LR
  user[{{MAIN_USER}}] --> system[{{PROJECT_NAME}}]
  system --> ext[{{EXTERNAL_SYSTEM}}]
```

## 2. Components

| Component | Responsibility | Tech | Owns data |
|---|---|---|---|
| {{COMPONENT}} | | | |

## 3. Code layout

{{LAYOUT_SUMMARY}} (rules: see `docs/decisions/0001-*`).

## 4. Data

Main entities, where each is stored, who may write it.

## 5. Key flows

Describe the 2–3 most important flows step by step (sequence diagram if useful),
including what happens on failure / retry.

## 6. Non-functional requirements

| Concern | Target | How it is met |
|---|---|---|
| Expected load | {{EXPECTED_SCALE}} | |
| Latency | | |
| Security / auth | | |
| Observability | | |

## 7. Known limits and next steps

What does not scale yet, and which signal would make us change it.
