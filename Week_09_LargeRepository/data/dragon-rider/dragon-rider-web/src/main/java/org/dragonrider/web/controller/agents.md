# Controllers
Request handlers for console pages, dispatched by `DragonRiderDispatcherServlet`.
- `AbstractController`: base class.
- `HomeController`, `FeaturesController`, `FeatureUsageController`, `AuditController`, `InfosController`, `PropertiesController`, `SettingsController`, `TimeSeriesController`, `OperationsController`, `AdminConsoleController`: console pages/operations, rendering the HTML views in `src/main/resources/views`.
- `StaticResourceController`: serves static assets; `NotFoundController`: 404 page.
