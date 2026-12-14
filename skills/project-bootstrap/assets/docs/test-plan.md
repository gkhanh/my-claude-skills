# Test plan — {{PROJECT_NAME}}

## Levels

| Level | Scope | Tools | Runs in CI | Needs Docker/network |
|---|---|---|---|---|
| Unit | domain rules, pure functions | {{UNIT_TOOLS}} | yes | no |
| Integration | DB, broker, external clients (faked) | {{INTEGRATION_TOOLS}} | yes | Docker |
| System / E2E | full flow through the API or UI | {{E2E_TOOLS}} | on main | yes |

## What must be tested

| Area | Critical cases |
|---|---|
| {{CRITICAL_AREA}} | happy path, invalid input, duplicate/retry, failure of dependency |

## How to run

```bash
{{TEST_COMMAND}}
```

## Test data and fixtures

Where fixtures live, how they are created, what must never be real data.
