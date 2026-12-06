# org.dragonrider.web.api (webapi)

Container-independent REST API definition for Dragon Rider (JAX-RS annotations, Swagger, Jackson).

- `DragonRiderJacksonMapper`: Jackson `ContextResolver<ObjectMapper>` extending the core custom object mapper.
- `DragonRiderSwaggerConfiguration`: Swagger/API documentation configuration.
- Subpackages: [resources](resources/agents.md) (REST endpoints), [resources/domain](resources/domain/agents.md) (API beans), [security](security/agents.md) (security context).
