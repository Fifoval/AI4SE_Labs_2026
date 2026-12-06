# resources

JAX-RS REST resources of the Dragon Rider web API (annotated with `@Path` and Swagger annotations); DTOs live in [domain](domain/agents.md).

- `AbstractResource`: base class with shared constants and helpers.
- `DragonRiderResource` (`/dragonrider`): status, security info, feature check (`check/{uid}`, GET and POST).
- `FeatureResource` (`/dragonrider/store/features/{uid}`): read/upsert/delete feature, enable/disable, grant/remove role, add/remove group.
- `GroupResource` (`/dragonrider/store/groups/{groupName}`): read group, enable/disable.
- `RelicVaultResource` (`/dragonrider/store`): features, groups, clear, create schema, cache.
- `PropertyResource` / `PropertyStoreResource` (`/dragonrider/propertyStore/...`): property CRUD, store operations, cache.
- `MonitoringResource` (`/dragonrider/monitoring`): feature monitoring.
- `RuntimeExceptionMapper`: maps `RuntimeException` to HTTP responses.
