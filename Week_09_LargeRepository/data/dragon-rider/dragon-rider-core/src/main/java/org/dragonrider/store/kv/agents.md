# store/kv
Key-value store abstraction.
- `KeyValueDriver` - driver interface for a key-value backend.
- `KeyValueRelicVault`, `KeyValuePropertyStore`, `KeyValueEventRepository` - feature, property and audit event storage on top of the driver.
Part of [store](../agents.md).
