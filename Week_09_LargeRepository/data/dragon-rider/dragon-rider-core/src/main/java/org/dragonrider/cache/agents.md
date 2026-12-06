# cache
Caching layer in front of stores.
- `DragonRiderCacheProxy` - proxy caching store access; `DRAGONRIDERCacheManager` - cache manager interface.
- `InMemoryCacheManager`, `InMemoryCacheEntry` - in-memory cache.
- `Store2CachePollingScheduler`, `Store2CachePollingWorker` - periodic refresh from the store.
