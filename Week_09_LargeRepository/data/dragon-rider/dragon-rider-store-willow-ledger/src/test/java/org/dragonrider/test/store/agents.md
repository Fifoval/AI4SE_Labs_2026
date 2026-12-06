# test.store
JUnit tests of the JDBC ledgers, run on embedded HSQLDB with Spring test context.
- `WillowLedgerPropertyStoreTest`, `WillowLedgerPropertyStorePrefixTest` - property store (without/with table prefix).
- `WillowLedgerRelicVaultTest`, `WillowLedgerRelicVaultPrefixTest`, `WillowLedgerRelicVaultTestInitXml` - feature store.
- `WillowLedgerEventRepositoryTest` - event repository; `TestWillowLedgerErrors` - error cases.
- `WillowLedgerEmbedDataSourceStoreTest`, `WillowLedgerXMLDataSourceStoreTest`, `WillowLedgerStoresCreateSchema` - datasource wiring and schema creation.
SQL and Spring XML: see test resources.
