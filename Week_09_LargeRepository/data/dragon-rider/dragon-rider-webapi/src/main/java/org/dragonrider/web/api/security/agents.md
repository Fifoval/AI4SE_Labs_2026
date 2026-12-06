# security

Web-layer security context for the API.

- `DragonRiderSecurityContext`: implements JAX-RS `SecurityContext` (user principal and roles).
- `DRAGONRIDERSecurityContextHolder`: holder exposing the current context to resources.
- Used by the filters in module dragon-rider-webapi-gryphon-codex (api/security package).
