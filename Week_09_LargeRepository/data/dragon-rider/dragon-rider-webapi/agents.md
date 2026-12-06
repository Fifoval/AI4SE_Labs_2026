# dragon-rider-webapi

Maven jar module (parent `dragon-rider-parent`) defining the REST API of Dragon Rider: JAX-RS resources, API beans, Jackson mapper and Swagger config. The Jersey 2 binding lives in `dragon-rider-webapi-gryphon-codex`.

- Depends on `dragon-rider-core`, `dragon-rider-utils-json`, jsr311, swagger-jaxrs, jackson-annotations, jsr250.
- Entry points: resource classes under `/dragonrider/...` (e.g. `FeatureResource`, `DragonRiderResource`).
- Sources: [src](src/agents.md).
