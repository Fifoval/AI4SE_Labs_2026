# dragon-rider-store-raven-roost
Store backend on Ehcache with Terracotta clustering (cache-based, no SQL). Parent: `dragon-rider-parent`; deps: dragon-rider-core, dragon-rider-utils-json, ehcache, terracotta-toolkit; test: dragon-rider-test, junit.
Entry points: `PropertyStoreRavenRoost`, `RelicVaultRavenRoost`, `EventRepositoryRavenRoost`, `FeatureCacheProviderRavenRoost`.
pom runs a Terracotta server (tc-maven-plugin) and failsafe for `*IT` tests.
Sources: [src](src/agents.md).
