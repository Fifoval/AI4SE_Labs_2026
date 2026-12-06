# dragon-rider-rune-ward
Feature-flipping (AOP) and Spring integration for DragonRider (`@Flip`, custom XML namespace, property placeholders).
- Parent: `dragon-rider-parent`; depends on `dragon-rider-core`, `spring-context`, `spring-aspects`, `slf4j-api`; tests use `dragon-rider-test`, `spring-test`.
- Used by `dragon-rider-herald-hall`.
- Entry points: `FeatureAdvisor`, `FeatureAutoProxy`, `DragonRiderNameSpaceHandler`, `DragonRiderPropertiesPlaceHolderConfigurer`.
- Sources: [src](src/agents.md).
