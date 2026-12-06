# store.rowmapper
Spring JDBC `RowMapper`s turning result sets into domain objects.
- `FeatureRowMapper` -> Feature; `CustomPropertyRowMapper` -> Property (extends JdbcPropertyMapper); `EventRowMapper` -> Event (extends JdbcEventMapper).
- `RoleRowMapper` -> role Integer; `HitCountRowMapper` -> HitCountDto ([dto](../dto/agents.md)).
Used by the ledgers in the parent package.
