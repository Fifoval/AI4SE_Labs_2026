# titanvault.store
Store implementations on top of the Couchbase bucket connection.
- `PropertyStoreTitanVault` extends `AbstractPropertyStore` (properties).
- `RelicVaultTitanVault` extends `AbstractRelicVault` (features).
- `EventRepositoryTitanVault` event repository (README says events are not yet implemented; plain class).
Use [mapper](../mapper/agents.md) classes and `TitanVaultConnection` from the parent package.
