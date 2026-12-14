# Layout — microservices monorepo

Example: Marketplace Payment & Billing (payment, wallet, ledger,
reconciliation, payout, notification; Kafka; Postgres per service; K8s). That
repo keeps modules at its root as its `PLAN.md` says; do not move them.

Before choosing this layout, check `architecture-evolution` skill: a modular
monolith is the default. If microservices are chosen to learn or to mirror a
target company's stack, say so honestly in ADR-0001.

## Repo

```
<repo>/
├── services/
│   └── <service>/              # one build module per service, own Dockerfile
├── libs/
│   ├── contracts/              # event + API contracts ONLY (records, schemas, versions)
│   └── testing/                # shared Testcontainers setup
├── frontend/
├── deploy/
│   ├── docker-compose.yml      # local: brokers, DBs, auth server
│   └── helm/<service>/
├── docs/architecture.md        # + one section per service
└── <standard form>
```

Why `libs/` holds only contracts: a shared library with business logic couples
every service's release. Contracts are the only thing services must agree on.

## Inside one service (hexagonal-lite)

```
<service>/src/main/java/com/<owner>/<service>/
├── <feature>/
│   ├── api/              # REST controllers / Kafka listeners (inbound adapters)
│   ├── application/      # use cases, transactions, orchestration
│   ├── domain/           # rules, no framework imports
│   └── infrastructure/   # DB repos, producers, external clients (outbound adapters)
└── shared/
resources/db/migration/   # Flyway, owned by this service only
```

Rules:
- Each service owns its database. No other service reads its tables.
- State change + event: write to an `outbox` table in the same transaction.
- Consumers are idempotent (store processed event ids); poison messages → DLQ.
- Calls that need an instant answer = sync API with timeout + retry budget;
  everything else = events.
- Enforce layer rules with an ArchUnit test in every service:

```java
@AnalyzeClasses(packages = "com.<owner>.<service>")
class ArchitectureTest {
  @ArchTest
  static final ArchRule domainIsPure = noClasses()
      .that().resideInAPackage("..domain..")
      .should().dependOnClassesThat()
      .resideInAnyPackage("org.springframework..", "jakarta.persistence..");

  @ArchTest
  static final ArchRule apiDoesNotUseInfrastructure = noClasses()
      .that().resideInAPackage("..api..")
      .should().dependOnClassesThat().resideInAPackage("..infrastructure..");
}
```
- Contract tests in `libs/contracts`: producer JSON must deserialize into
  every consumer's type.

## docs per service

Add to `docs/architecture.md` one table row per service: responsibility,
owns data, publishes events, consumes events, sync dependencies.

## CI

Matrix job per service, triggered only when `services/<s>/**` or `libs/**`
changed. Image tag = service + version.
