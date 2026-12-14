# Layout — web fullstack (one backend + one frontend)

Examples: finance-expense-tracker (Spring Boot + MongoDB + Angular),
Loan Origination (FastAPI + React — see also `layout-python.md` for the backend).

## Repo

```
<repo>/
├── backend/                 # or the existing name (e.g. finance_tracker/) — don't rename just for style
├── frontend/
├── docker-compose.yml       # DB + backend + frontend for local run
├── .env.example
└── <standard form>
```

## Backend — Spring Boot (package by feature, layers inside)

```
com/<owner>/<app>/                 # real group id, not com.example
├── expense/                       # feature
│   ├── api/                       # @RestController, request/response DTOs, validation
│   ├── application/               # use cases (@Service), transactions
│   ├── domain/                    # entities, value objects, rules — no Spring imports
│   └── infrastructure/            # repositories, external clients, mappers
├── auth/
├── report/
└── shared/                        # config, security, error handling, common types
```

When the app is small, `controller/ service/ repository/ model/` inside each
feature is fine (that is layer-in-feature too). Move to the 4 names above when a
feature gets domain rules worth testing alone.

Rules:
- Controllers call services, never repositories.
- DTOs at the API edge; never return persistence entities from controllers.
- Feature A does not use feature B's repository; call B's service.
- Money: integer minor units or `BigDecimal` with explicit scale — never `double`.
- Tests: `src/test/java/...` mirrors main. Domain → JUnit; API → `@WebMvcTest`;
  persistence → `@DataMongoTest` / `@DataJpaTest` with Testcontainers.

## Frontend — Angular (React is analogous)

```
src/app/
├── core/          # singletons: auth service, interceptors, guards, layout shell
├── shared/        # dumb reusable components, pipes, UI primitives
└── features/
    ├── expenses/  # pages + components + feature service + routes for one feature
    ├── revenue/
    └── reports/
```

Rules:
- One feature = one folder, lazy-loaded route.
- API calls live in the feature's service, not in components.
- Env-specific URLs from environment config, not hard-coded.

## CI

Job per side: backend build + test, frontend lint + test + build, commit lint.
Build Docker images only on `main`.
