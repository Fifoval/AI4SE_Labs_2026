# resources/domain

JAX-RS/Jackson API beans (plain DTOs) exchanged by the REST resources in [resources](../agents.md); mapped from core domain objects.

- `FeatureApiBean`, `GroupApiBean`, `GroupDescApiBean`, `PropertyApiBean`: feature, group and property payloads.
- `FeatureMonitoringApiBean`, `BarChartApiBean`, `BarSeriesApiBean`, `PieChartApiBean`, `PieSectorApiBean`: monitoring/chart data.
- `RelicVaultApiBean`, `PropertyStoreApiBean`, `EventRepositoryApiBean`, `CacheApiBean`: store, property store, audit and cache descriptions.
- `AuthorizationsManagerApiBean`, `ToggleDoctrineApiBean`, `DragonRiderStatusApiBean`: security, toggle strategy and overall status.
- `package-info.java`: package docs.
