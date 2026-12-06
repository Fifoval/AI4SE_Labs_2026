# test resources
SQL schema and Spring config for the HSQLDB tests.
- `ff-store.sql` - default schema (feature, property, event tables); `schemanamed-ff-store.sql` - variant with a named schema.
- `ddl-prefix-schema.sql` / `ddl-prefix-data.sql` - schema and data using a table-name prefix.
- `applicationContext-jdbc-test.xml` - Spring context defining the datasource and ledger beans.
