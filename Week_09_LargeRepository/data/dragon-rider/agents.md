# dragon-rider (repository root)
Dragon Rider: a Java/Maven multi-module feature-toggle framework (parent `dragon-rider-parent`, `pom.xml`; JDK in `.java-version`). Core API, many storage backends, Spring/web/REST/JMX/CLI integrations. Build-support: [src](src/agents.md) (license headers).

## Core and integration modules
- [core](dragon-rider-core/agents.md) – `org.dragonrider.DragonRider`, feature/property stores, strategies, caching, audit, XML config.
- [rune-ward](dragon-rider-rune-ward/agents.md) – Spring integration: `@Flip` AOP, XML namespace, property placeholders.
- [security-spring](dragon-rider-security-spring/agents.md) – Spring Security authorization integration.
- [strategy-oracle-brew](dragon-rider-strategy-oracle-brew/agents.md) – Drools rule-based toggle strategy.
- [utils-json](dragon-rider-utils-json/agents.md) – Jackson JSON parsers/mappers for features, properties, events.
- [test](dragon-rider-test/agents.md) – shared abstract test bases for stores/cache/audit.

## Web, remote access, CLI
- [web](dragon-rider-web/agents.md) – web console: servlets, controllers, Thymeleaf views, HTML/CSS/JS assets.
- [webapi](dragon-rider-webapi/agents.md) – REST API definition (JAX-RS resources, beans, Swagger); [webapi-gryphon-codex](dragon-rider-webapi-gryphon-codex/agents.md) – Jersey binding, filters, HTTP client stores.
- [citadel-watch](dragon-rider-citadel-watch/agents.md) – JMX MBeans and remote clients.
- [herald-hall](dragon-rider-herald-hall/agents.md) – command-line interface (`MainHeraldHall`).

## Store backends (implement PropertyStore / RelicVault / event repository)
- SQL/JDBC: [willow-ledger](dragon-rider-store-willow-ledger/agents.md) (Spring JDBC, SQL scripts, HSQLDB tests).
- Document/KV/NoSQL: [shaman-scroll-v3](dragon-rider-store-shaman-scroll-v3/agents.md) (MongoDB), [dragon-hoard](dragon-rider-store-dragon-hoard/agents.md) (CouchDB), [titan-vault](dragon-rider-store-titan-vault/agents.md) (Couchbase), [wyvern-spring](dragon-rider-store-wyvern-spring/agents.md) (Elasticsearch), [phoenix-nest](dragon-rider-store-phoenix-nest/agents.md) (Redis), [council-seal](dragon-rider-store-council-seal/agents.md) (Consul), [goblin-vault](dragon-rider-store-goblin-vault/agents.md) (HBase), [sorceress-chronicle](dragon-rider-store-sorceress-chronicle/agents.md) (Cassandra, CQL DDL), [knot-weaver](dragon-rider-store-knot-weaver/agents.md) (Neo4j).
- Cache/grid: [rune-coffer](dragon-rider-store-rune-coffer/agents.md) (JCache), [storm-forge](dragon-rider-store-storm-forge/agents.md) (Hazelcast), [ember-forge](dragon-rider-store-ember-forge/agents.md) (Ignite), [raven-roost](dragon-rider-store-raven-roost/agents.md) (Ehcache/Terracotta).
- Config sources: [guild-charter](dragon-rider-store-guild-charter/agents.md) (Commons Configuration), [ember-ledger](dragon-rider-store-ember-ledger/agents.md) (Archaius), [spring-sky-charter](dragon-rider-store-spring-sky-charter/agents.md) (Spring Cloud Config).
- AWS: [titan-hold-griffin-seal](dragon-rider-store-titan-hold-griffin-seal/agents.md) (SSM), [titan-hold-phoenix-vault](dragon-rider-store-titan-hold-phoenix-vault/agents.md) (DynamoDB).

## Where to look
- Web console: `dragon-rider-web` (UI) + `dragon-rider-webapi*` (REST) + `dragon-rider-citadel-watch` (JMX).
- JDBC / SQL schema: `dragon-rider-store-willow-ledger`; core JDBC-free store interfaces in `dragon-rider-core`.
- Spring integration: `dragon-rider-rune-ward`, `dragon-rider-security-spring`, `dragon-rider-store-spring-sky-charter`.
- Security / authorization: `dragon-rider-security-spring`, auth manager in core, API-key filters in `webapi-gryphon-codex`.
- Writing store tests: `dragon-rider-test`.
