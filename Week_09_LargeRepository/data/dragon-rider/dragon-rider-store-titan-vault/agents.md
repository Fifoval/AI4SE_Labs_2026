# dragon-rider-store-titan-vault
Persistence backend for DragonRider using Couchbase (`java-client`, `JsonDocument`); NoSQL buckets, no SQL schema.
- Depends on dragon-rider-core and dragon-rider-utils-json; tests use dragon-rider-test, junit, logback.
- Provides feature and property stores (event repository not yet implemented, see README.md).
- Entry points: `TitanVaultConnection`, `PropertyStoreTitanVault`, `RelicVaultTitanVault`.
- README.md documents setup (Flushable buckets for properties/features).
- Sources: [src](src/agents.md)
