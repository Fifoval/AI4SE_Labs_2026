# dragon-rider-store-wyvern-spring
Persistence backend for DragonRider on Elasticsearch (elasticsearch, Jest client, httpclient, gson; spring-data-elasticsearch for tests). Search-engine store, no SQL.
- Depends on dragon-rider-core; tests use dragon-rider-test, junit, logback.
- Entry points: `WyvernSpringConnection`, `PropertyStoreWyvernSpring`, `RelicVaultWyvernSpring`, `EventRepositoryWyvernSpring`.
- Sources: [src](src/agents.md)
