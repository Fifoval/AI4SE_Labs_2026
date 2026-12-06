# runeward/test/context
Test fixtures for context-based feature flipping.
- `ContextService`: service interface; `ContextServiceEnglishImpl` / `ContextServiceFrenchImpl`: language implementations.
- `ContextStrategy`: strategy choosing the implementation from a runtime context.
