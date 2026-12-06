# titanvault.mapper
Converters between DragonRider domain objects and Couchbase `JsonDocument`s.
- `FeatureTitanVaultMapper` implements `FeatureMapper<JsonDocument>`.
- `PropertyTitanVaultMapper` implements `PropertyMapper<JsonDocument>`.
Used by the stores in [store](../store/agents.md); JSON handling builds on dragon-rider-utils-json.
