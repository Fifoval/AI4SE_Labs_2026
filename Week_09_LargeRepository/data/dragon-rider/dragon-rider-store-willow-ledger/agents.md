# dragon-rider-store-willow-ledger
Relational persistence backend for DragonRider via Spring JDBC (spring-jdbc, spring-context); plain SQL, verified on embedded HSQLDB (SQL scripts in test resources).
- Depends on dragon-rider-core; tests use dragon-rider-test, spring-test, hsqldb, junit.
- Entry points: `TreasuryLedger` (features), `CustodyLedger` (properties), `AuditLedger` (events).
- Table prefix and named schema variants are covered by the test SQL files.
- Sources: [src](src/agents.md)
