# org.dragonrider.oraclebrew
Drools rules-engine strategy for deciding whether a feature is toggled.
- `DragonRiderOracleBrewService` - final, serializable service wrapping Drools.
- `DragonRiderOracleBrewRequest` - request/fact object passed to the rules.
- `DragonRiderOracleBrewToggleDoctrine` extends `RevolvingDoctrine` - strategy hooking the rules into core.
- `package-info.java` - package docs.
