# dragon-rider-webapi-gryphon-codex

Maven jar module: Jersey 2 (JAX-RS) binding of the REST API defined in `dragon-rider-webapi`. Adds the application config, API-key and security filters, and HTTP client stores (`RelicVaultHttp`, `PropertyStoreHttp`).

- Depends on `dragon-rider-webapi`, `dragon-rider-utils-json`, Jersey, Jackson, Swagger; test deps include `dragon-rider-test`, Grizzly, Spring test, Mockito.
- Entry point: `DragonRiderApiApplicationGryphonCodex` (extend it to build an application).
- Sources: [src](src/agents.md).
