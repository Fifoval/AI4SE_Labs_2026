# store
Feature storage (`RelicVault`, see [core](../core/agents.md)) implementations.
- `AbstractRelicVault` - shared logic; `InMemoryRelicVault` - in-memory store.
- `RelicLedger` - JDBC-backed store (uses schema in `src/main/resources/schema-ddl*.sql`).
- `JdbcFeatureMapper`, `JdbcEventMapper` - row mappers (see [mapper](../mapper/agents.md)).
- `JdbcQueryBuilder`, `JdbcStoreConstants` - SQL helpers and table/column names.
Subfolder: [kv](kv/agents.md).
