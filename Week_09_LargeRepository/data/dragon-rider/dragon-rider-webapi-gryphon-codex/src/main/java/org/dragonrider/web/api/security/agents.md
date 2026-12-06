# api/security

Jersey-side authentication and authorization.

- `DragonRiderAuthenticationFilter`: authentication request filter, builds the security context (`DragonRiderSecurityContext` from dragon-rider-webapi).
- `DragonRiderAuthorizationFilter`: authorization filter enforcing roles.
- `DRAGONRIDERSecurityContextAuthenticationManager`: authentication manager backed by the security context.
