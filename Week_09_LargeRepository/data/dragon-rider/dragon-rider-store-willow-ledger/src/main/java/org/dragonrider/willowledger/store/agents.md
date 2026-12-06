# willowledger.store
Spring JDBC (`JdbcTemplate`) store implementations, plain SQL against a relational DB.
- `TreasuryLedger` extends `AbstractRelicVault` (features); `CustodyLedger` extends `AbstractPropertyStore` (properties); `AuditLedger` extends `AbstractEventRepository` (events).
- `package-info.java` - package docs.
- Subfolders: [dto](dto/agents.md), [rowmapper](rowmapper/agents.md).
- Table schema lives in test resources (`ff-store.sql` etc.).
