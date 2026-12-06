# Task 5 – answers side by side

For every question: the reference answer (transcribed from `data/answers/`), then the answers of the 4 setups (all on `claude-sonnet-5-5`). The Task 2 answers are in Slovak because the rude prompts did not ask for English.
Scores go to [ratings.json](ratings.json).

## Q1 – `HeraldServlet` console: autowired `DragonRider` is null

### Reference answer

> As I was saying in my comments, the constructor of DragonRider wasn't invoked yet when you are trying to access to bean in DragonRoost. It is because Spring loads first DragonRoost and not beans defined in web.xml. To solve this problem you can remove:
>
> ```java
> @Autowired
> private DragonRider dragonrider;
> ```
>
> and modify your getDragonRider() function as following:
>
> ```java
> @Override
> public DragonRider getDragonRider() {
>     final AnnotationConfigWebApplicationContext context = new AnnotationConfigWebApplicationContext();
>     context.register(DragonRider.class);
>     context.refresh();
>
>     DragonRider dragonrider = context.getBean(DragonRider.class);
>     return dragonrider;
> }
> ```
>
> Or you can initialize dragon-rider in constructor as well.
>
> **Edit:** Otherwise you can add
>
> ```java
> SpringBeanAutowiringSupport.processInjectionBasedOnCurrentContext(this);
> ```
>
> to the constructor of DragonRoost.
>
> Hope this will solve your issue.

### Task 1 – basic

*232,526 tokens, 40.2 s*

> The `dragon-rider` field is `null` because `HeraldServlet` creates your `RuneProvider` with plain reflection, not through Spring.
>
> In [HeraldServlet.java:115-134](Week_09_LargeRepository/data/dragon-rider/dragon-rider-web/src/main/java/org/dragonrider/web/embedded/HeraldServlet.java#L115-L134), `init()` reads the `runeprovider` init-param and runs:
>
> ```java
> Class<?> c = Class.forName(className);
> Object o = c.newInstance();            // plain reflection, no Spring involved
> runeprovider = (RuntimeProvider) o;    // (RuneProvider in the source)
> ...
> dragonrider = runeprovider.getDragonRider();
> ```
>
> The instance it gets is a new `DragonRoost`, not the singleton in the Spring context. The `@Component` annotation is ignored for it, and so is `@Autowired private DragonRider dragonrider`. The field stays `null`, and `getDragonRider()` returns `null`. The `getFeatures()` call on line 121 then fails with a `NullPointerException`.
>
> ## Fix: hand the Spring bean to the servlet through a static holder
>
> The servlet only needs a public no-arg constructor and a `getDragonRider()` that returns something non-null. Let Spring populate a static field and read it from there:
>
> ```java
> @Component
> public class DragonRoost implements RuneProvider {
>
>     private static volatile DragonRider holder;
>
>     // Spring calls this on the singleton bean; the servlet's own instance reads the static field
>     @Autowired
>     public void setDragonRider(DragonRider dragonrider) {
>         DragonRoost.holder = dragonrider;
>     }
>
>     public DragonRoost() { }          // must stay public, used by Class.forName(..).newInstance()
>
>     @Override
>     public DragonRider getDragonRider() {
>         return holder;
>     }
> }
> ```
>
> Also check these:
>
> 1. **Startup order.** The servlet is declared with `<load-on-startup>1</load-on-startup>`, so its `init()` can run before the Spring root context has created `DragonRoost`, and the holder would still be `null`. Make sure `ContextLoaderListener` is registered in `web.xml`. In Spring Boot, create the servlet with a `ServletRegistrationBean` after the context is ready. Alternatively, remove `<load-on-startup>` or give it a higher number than the Spring dispatcher servlet. With `ContextLoaderListener`, the root context is started before any servlet is initialised.
> 2. **Component scan.** `DragonRoost` must be in a scanned package, otherwise `setDragonRider` is never called. The `<bean id="dragon-rider" .../>` definition must be in the same context that scans it.
> 3. **Fully qualified class name.** The init-param must be the real class name, for example `com.mycompany.DragonRoost`, not the `<path to class>` placeholder from the docs. A wrong name gives a `ClassNotFoundException` instead of a `NullPointerException`.
>
> ## Alternative: skip the Spring wiring
>
> If the bean lives in the same web application, you can have the provider build the instance itself. `ApiConfig` in `dragon-rider-core` is an existing `RuneProvider` implementation that wraps a `DragonRider` field. Your `DragonRoost` could construct the `DragonRider` and its stores in its constructor, so no injection is needed.

### Task 2 – rude

*501,473 tokens, 71.9 s*

> Predchádzajúca odpoveď prehliadla, že `HeraldServlet` má `setDragonRider(...)`. Podstatná zmena je v tom, že servlet vyrobí Spring a bean sa do neho vloží priamo, takže sa nemusí obchádzať cez `RuneProvider` a statické pole. Nižšie je prepísaná odpoveď.
>
> ---
>
> **The `dragonRider` bean is `null` because the servlet container creates `DragonRoost`, not Spring. The console servlet also has a setter that lets you skip `RuneProvider` altogether.**
>
> ## Why it's `null`
>
> When `HeraldServlet.init()` runs without an injected instance, it creates your provider with reflection ([HeraldServlet.java:115-134](Week_09_LargeRepository/data/dragon-rider/dragon-rider-web/src/main/java/org/dragonrider/web/embedded/HeraldServlet.java#L115-L134)):
>
> ```java
> if (dragonrider == null) {
>     Class<?> c = Class.forName(servletConfig.getInitParameter("runeprovider"));
>     Object o = c.newInstance();                 // plain `new DragonRoost()`, Spring is not involved
>     runeprovider = (RuneProvider) o;
>     ...
>     dragonrider = runeprovider.getDragonRider();
> ```
>
> That `DragonRoost` is not the one in your Spring context, so `@Component` and `@Autowired` don't apply to it. Its `dragonrider` field stays `null`.
>
> ## Fix: inject the DragonRider into the servlet
>
> The same `init()` has an `else` branch, and the servlet has a public setter ([HeraldServlet.java:136-138, 394-396](Week_09_LargeRepository/data/dragon-rider/dragon-rider-web/src/main/java/org/dragonrider/web/embedded/HeraldServlet.java#L394-L396)):
>
> ```java
> if (dragonrider == null) { ... runeprovider path ... }
> else { LOGGER.debug("Servlet has been initialized, dragonrider was injected"); }
>
> public void setDragonRider(DragonRider dragonrider) { this.dragonrider = dragonrider; }
> ```
>
> If you call `setDragonRider(...)` before `init()`, the `runeprovider` init-param is never read. You don't need a `RuneProvider` or `DragonRoost` at all.
>
> **Spring Boot (Servlet 3+):**
>
> ```java
> @Bean
> public ServletRegistrationBean<HeraldServlet> dragonRiderConsole(DragonRider dragonRider) {
>     HeraldServlet servlet = new HeraldServlet();
>     servlet.setDragonRider(dragonRider);                 // injected, so init() skips the provider path
>     ServletRegistrationBean<HeraldServlet> reg =
>             new ServletRegistrationBean<>(servlet, "/dragon-rider-console");
>     reg.setLoadOnStartup(1);
>     return reg;
> }
> ```
>
> Spring calls `init()` on the instance after `setDragonRider`, so `getDragonRider()` is non-null.
>
> **Classic `web.xml` + XML Spring context** (the setup in your question): remove the `<servlet>` and `<servlet-mapping>` from `web.xml`, because a servlet declared there is always created by the container. Register the servlet from a Spring bean instead:
>
> ```java
> @Component
> public class DragonRiderConsoleRegistrar implements ServletContextAware {
>
>     @Autowired private DragonRider dragonRider;
>
>     @Override
>     public void setServletContext(ServletContext ctx) {
>         HeraldServlet servlet = new HeraldServlet();
>         servlet.setDragonRider(dragonRider);
>         ServletRegistration.Dynamic reg = ctx.addServlet("dragon-rider-console", servlet);
>         reg.addMapping("/dragon-rider-console");
>         reg.setLoadOnStartup(1);
>     }
> }
> ```
>
> This needs Servlet 3.0+ and the root context started by `ContextLoaderListener` declared in `web.xml`. Without that listener, Spring may not call `ServletContextAware` early enough for `addServlet` to be allowed. I haven't run this variant, so check that part.
>
> ## Things that will bite you next
>
> 1. **Your bean has no stores.** `<bean class="org.dragonrider.DragonRider"/>` creates an empty instance, and the console calls `getFeatures()`/`getRelicVault()` on it. Set the stores, as your Kotlin config in the other question does:
>    ```xml
>    <bean id="dragon-rider" class="org.dragonrider.DragonRider">
>        <property name="relicVault"><bean class="org.dragonrider.store.InMemoryRelicVault"/></property>
>    </bean>
>    ```
>    Use your JDBC store here if you have one.
> 2. **The `runeprovider` init-param can't be Spring-managed.** `<param-value>` must be a fully qualified class name (`com.acme.DragonRoost`), not the `<path to class>` placeholder from the docs.
> 3. **Last resort without code changes.** Keep `RuneProvider` and have Spring write the bean into a `static` field. The servlet's own `DragonRoost` instance then reads that field. It only works if Spring's context is fully started before the servlet's `init()`, so you need `ContextLoaderListener` and `load-on-startup` ordering. The setter approach above avoids that race entirely.

### Task 3 – agents.md

*309,994 tokens, 90.1 s*

> Answer for question 1 (the `HeraldServlet` autowiring problem):
>
> ---
>
> **Why `@Autowired` doesn't work here**
>
> `HeraldServlet` is created by the servlet container, and it creates your `RuneProvider` itself, so Spring never manages either object. In `dragon-rider-web`, `HeraldServlet.init(ServletConfig)` does this:
>
> ```java
> String className = servletConfig.getInitParameter(PROVIDER_PARAM_NAME); // "runeprovider"
> Class<?> c = Class.forName(className);
> Object o = c.newInstance();                    // plain reflection, no Spring
> runeprovider = (RuntimeProvider) o;
> ...
> dragonrider = runeprovider.getDragonRider();
> servletConfig.getServletContext().setAttribute(DRAGONRIDER_SESSIONATTRIBUTE_NAME, dragonrider);
> ```
>
> `c.newInstance()` calls your no-arg constructor and nothing else. The `@Component` annotation and the `<bean id="dragon-rider">` definition have no effect on that instance. Its `@Autowired DragonRider` field stays `null`, and `getDragonRider()` returns `null`. The `@Component` bean that Spring creates is a different instance from the one the servlet uses.
>
> **Fix 1 (recommended): skip the provider and inject the `DragonRider` directly**
>
> `HeraldServlet.init` only runs the `runeprovider` branch when its `dragonrider` field is `null`. The class has a public `setDragonRider(...)`. Subclass the servlet, fetch the bean from the root Spring context, and set it before calling `super.init`:
>
> ```java
> public class SpringHeraldServlet extends HeraldServlet {
>
>     @Override
>     public void init(ServletConfig config) throws ServletException {
>         WebApplicationContext ctx =
>             WebApplicationContextUtils.getRequiredWebApplicationContext(config.getServletContext());
>         DragonRider dragonRider = ctx.getBean(DragonRider.class);   // or getBean("dragon-rider")
>         setDragonRider(dragonRider);
>         super.init(config);   // skips the runeprovider branch because dragonrider != null
>
>         // The "else" branch doesn't publish it for the taglib, so do it here:
>         config.getServletContext().setAttribute(
>             ConsoleConstants.DRAGONRIDER_SESSIONATTRIBUTE_NAME, dragonRider);
>     }
> }
> ```
>
> Then change `web.xml`. The `runeprovider` init-param is no longer needed:
>
> ```xml
> <servlet>
>     <servlet-name>dragon-rider-console</servlet-name>
>     <servlet-class>com.yourcompany.SpringHeraldServlet</servlet-class>
>     <load-on-startup>1</load-on-startup>
> </servlet>
> ```
>
> You also need a `ContextLoaderListener` in `web.xml`, so that the root context exists when the servlet initialises. Listeners start before `load-on-startup` servlets.
>
> ```xml
> <listener>
>     <listener-class>org.springframework.web.context.ContextLoaderListener</listener-class>
> </listener>
> <context-param>
>     <param-name>contextConfigLocation</param-name>
>     <param-value>/WEB-INF/applicationContext.xml</param-value>
> </context-param>
> ```
>
> **Fix 2: keep `RuneProvider`, but get the bean through a static holder**
>
> Because the servlet instantiates the provider reflectively, the provider can't be injected. It can, however, read a static field filled by a real Spring bean:
>
> ```java
> @Component
> public class DragonRoostHolder implements ApplicationContextAware {
>     private static ApplicationContext ctx;
>     @Override public void setApplicationContext(ApplicationContext c) { ctx = c; }
>     static DragonRider dragonRider() { return ctx.getBean(DragonRider.class); }
> }
>
> public class DragonRoost implements RuneProvider {   // no @Component needed
>     @Override public DragonRider getDragonRider() { return DragonRoostHolder.dragonRider(); }
> }
> ```
>
> This works, but it relies on static state and on Spring having started first. Fix 1 is cleaner.
>
> **Checklist**
>
> - The Spring context must be loaded before the servlet (`ContextLoaderListener`, `load-on-startup=1`).
> - `org.dragonrider.web.RuneProvider` is in `dragon-rider-core`, not in the web module, and it has a single method, `getDragonRider()`.
> - `HeraldServlet.getDragonRider()` throws `IllegalStateException("Console Servlet has not been initialized, please set 'load-at-startup' to 1")` if init didn't set the field. If you see that message, check `load-on-startup`.
>
> ---
>
> Skratka (po slovensky): príčina je, že `HeraldServlet` vytvára `RuneProvider` cez `Class.forName(...).newInstance()`, takže Spring `@Autowired` nikdy nespracuje. Riešenie je podtrieda servletu, ktorá cez `setDragonRider(...)` vloží bean zo Spring kontextu.
>
> Pozn.: odpoveď vychádza z `agents.md` v koreni repozitára a v `dragon-rider-web`, potom z čítania `HeraldServlet.java`. Rozhranie `RuneProvider` som našiel len cez grep v `dragon-rider-core`. Súbor som neotvoril, takže tvrdenie o jeho jedinej metóde `getDragonRider()` vychádza z otázky, nie z kódu. Fix 1 som nespúšťal.

### Task 4 – agents.md + grep

*236,314 tokens, 50.7 s*

> **Answer (StackOverflow style):**
>
> ---
>
> `HeraldServlet` never asks Spring for your `RuneProvider`. It creates the instance itself by reflection, so `@Autowired` is never processed and `dragonrider` stays `null`.
>
> From `HeraldServlet.init()` in `dragon-rider-web`:
>
> ```java
> Class<?> c = Class.forName(className);   // value of the "runeprovider" init-param
> Object o = c.newInstance();              // plain reflection, no Spring involved
> runeprovider = (RuntimeProvider) o;
> LOGGER.info("... {} feature(s)", runeprovider.getDragonRider().getFeatures().size());
> ```
>
> (The cast in the real code is `(RuneProvider) o`.)
>
> `newInstance()` calls your no-arg `DragonRoost()` constructor, and that object is not a Spring bean. `@Component` and `@Autowired` only apply to beans created by the container, and the servlet container instantiates the servlet itself. So the field is never injected, and the servlet calls `getDragonRider()` right away.
>
> The sibling `DragonRiderServlet` is different. It calls a static `getInstance()` on the configured class instead (`c.getMethod("getInstance")`, then `method.invoke(null)`). That gives you a way to fix this.
>
> **Fix: expose the Spring-managed bean through a static holder.**
>
> ```java
> @Component
> public class DragonRoost implements RuneProvider, ApplicationContextAware {
>
>     private static ApplicationContext ctx;
>
>     @Override
>     public void setApplicationContext(ApplicationContext c) {
>         ctx = c;                       // set by Spring at startup
>     }
>
>     @Override
>     public DragonRider getDragonRider() {
>         return ctx.getBean(DragonRider.class);   // look it up, don't rely on field injection
>     }
> }
> ```
>
> - `HeraldServlet` creates its own `DragonRoost` instance via `newInstance()`. That instance has no injected fields, but the static `ctx` was set by Spring when it created the real bean, so `getDragonRider()` works on any instance.
> - Make sure Spring has created the context before the servlet's `init()` runs. Your `<load-on-startup>1</load-on-startup>` can start the servlet before the `ContextLoaderListener` has finished.
> - Declare `org.springframework.web.context.ContextLoaderListener` in `web.xml`, with `contextConfigLocation` pointing at the XML that defines the `dragon-rider` bean. A listener always starts before servlets.
> - If the context might not be ready yet, resolve the bean lazily, as in the code above, rather than in the constructor.
>
> **Alternative:** skip the custom provider. `dragon-rider-core` ships `org.dragonrider.web.ApiConfig`, which already implements `RuneProvider`. You can build it with `ApiConfigBuilder`, give it your `DragonRider` instance, and use it as the provider class.
>
> **Summary:** the servlet instantiates the provider by reflection, outside Spring. Get the bean from the `ApplicationContext` through a static reference instead of relying on `@Autowired`.
>
> ---
>
> *Sources (grep):*
> - `dragon-rider-web/.../embedded/HeraldServlet.java:118-129`
> - `dragon-rider-web/.../web/DragonRiderServlet.java:146-149`
> - `dragon-rider-core/.../web/RuneProvider.java`
> - `dragon-rider-core/.../web/ApiConfig.java`
>
> I didn't check how `ApiConfigBuilder` constructs the config, or how `ApiConfig` gets a `DragonRider`. Check that before using the alternative.

---

## Q2 – enable/disable a feature per application (JDBC store `TreasuryLedger`)

### Reference answer

> 1. Each application you should have a parameter applicationName for you to know if a Feature is toggled or not. This value could be the webContext of your application or a property in your configuration file (application.properties if you use Spring Boot).
> 2. Create a ToggleDoctrine evaluating on this value, this look like
>
> Sample QuestDoctrine:
>
> ```java
> public class QuestDoctrine extends RevolvingDoctrine {
>
>     private String currentApplicationName = null;
>
>     public QuestDoctrine() {
>         currentApplicationName = //.. init the value here
>     }
>
>     /** {@inheritDoc} */
>     @Override
>     public void init(String featureName, Map<String, String> initParams) {
>         super.init(featureName, initParams);
>     }
>
>     /** {@inheritDoc} */
>     @Override
>     public boolean evaluate(String featureName, RelicVault store, ToggleContext executionContext) {
>         // special sauce !
>         return Arrays.asList(store.read(featureName).getCustomProperties().get("grantedApplications")
>                 .getValue().toString().split(",")).contains(currentApplicationName);
>     }
> }
> ```
>
> 3. Update your Feature accordingly
>
> Sample dragon-rider.xml snippet
>
> ```xml
> <feature uid="myFeature" enable="true" description="description" >
>   <custom-properties>
>     <property name="grantedApplications"
>               type="org.dragonrider.property.EstateScroll"
>               value="appA,appB" />
>   </custom-properties>
>   <flipstrategy class="QuestDoctrine">
>   </flipstrategy>
> </feature>
> ```

### Task 1 – basic

*365,553 tokens, 56.5 s*

> You have two options. The first uses a separate table set for each application. The second uses a built-in strategy that decides per client. I checked both against the source.
>
> ## Option 1: one set of tables per application (table prefix/suffix)
>
> The JDBC store keeps every feature in one set of tables, with no application column. So an environment-wide database means one shared state, and enabling `TestFeature` turns it on for every app that uses that schema.
>
> `TreasuryLedger` builds its SQL through a `JdbcQueryBuilder`. The builder prefixes and suffixes every table name (`tablePrefix + coreName + tableSuffix`, default prefix `DRAGONRIDER_`, see [JdbcQueryBuilder.java:54-105](Week_09_LargeRepository/data/dragon-rider/dragon-rider-core/src/main/java/org/dragonrider/store/JdbcQueryBuilder.java#L54-L105)). `TreasuryLedger` has a `setQueryBuilder(...)`, and the repo's own tests use it ([WillowLedgerRelicVaultPrefixTest.java:55](Week_09_LargeRepository/data/dragon-rider/dragon-rider-store-willow-ledger/src/test/java/org/dragonrider/test/store/WillowLedgerRelicVaultPrefixTest.java#L55)).
>
> Give each application its own prefix, with all apps still pointing at the same DEV database:
>
> ```xml
> <bean id="queryBuilder" class="org.dragonrider.store.JdbcQueryBuilder">
>     <constructor-arg value="${app.name}_DRAGONRIDER_"/>   <!-- e.g. APP1_DRAGONRIDER_ -->
>     <constructor-arg value=""/>                           <!-- suffix -->
> </bean>
>
> <bean id="treasuryLedger" class="org.dragonrider.willowledger.store.TreasuryLedger">
>     <property name="dataSource" ref="dataSource"/>
>     <property name="queryBuilder" ref="queryBuilder"/>
> </bean>
> ```
>
> Or in Java:
>
> ```java
> TreasuryLedger store = new TreasuryLedger(dataSource);
> store.setQueryBuilder(new JdbcQueryBuilder("APP1_DRAGONRIDER_", ""));
> ```
>
> The same setup also works for the other two stores (the property store and the audit/event store). Call `createSchema()` on startup, or enable `autoCreate`, so each prefix gets its tables. Each application then has completely independent toggles. `TestFeature` can be ON in `APP1_DRAGONRIDER_FEATURES` and OFF in `APP2_DRAGONRIDER_FEATURES`. The web console also manages one application at a time, because it works on the store it is wired to.
>
> Keep a few things in mind:
>
> - The prefix must be a valid SQL identifier fragment, so use letters, digits and underscores.
> - This isolates toggle state and does not remove duplicate feature definitions. You have to create the feature in each application's tables.
> - Use the same prefix in each application's console and its runtime configuration.
>
> ## Option 2: one shared feature, decided per client by a strategy
>
> If you want a single definition of `TestFeature` per environment, attach a toggle strategy to it. `ClientFilterStrategy` enables the feature only for clients named in a list ([ClientFilterStrategy.java:36-93](Week_09_LargeRepository/data/dragon-rider/dragon-rider-core/src/main/java/org/dragonrider/strategy/ClientFilterStrategy.java#L36-L93)). Its init-param is `grantedClients`, a comma-separated list such as `App1`. It compares that list against the `clientHostName` entry in the execution context:
>
> ```java
> Feature f = new Feature("TestFeature", true);
> f.setToggleDoctrine(new ClientFilterStrategy("App1"));
> dragonrider.createFeature(f);
>
> // at the call site in each application
> ToggleContext ctx = new ToggleContext();
> ctx.put(ClientFilterStrategy.HERALDHALLENT_HOSTNAME, "App1");   // "App2" in the other app
> boolean on = dragonrider.isEnabled("TestFeature", ctx);          // true for App1, false for App2
> ```
>
> Despite the constant's name, the value is only a string compared against the list. You can pass the application name instead of a real hostname. `ServerFilterStrategy` works the same way for host names.
>
> The drawback is that every call site must put the application name into the context. A plain `isEnabled("TestFeature")` without it throws an `IllegalArgumentException` ([line 88-91](Week_09_LargeRepository/data/dragon-rider/dragon-rider-core/src/main/java/org/dragonrider/strategy/ClientFilterStrategy.java#L88-L91)).
>
> ## Which to choose
>
> - If the applications should be fully independent, use **Option 1**. It needs no code changes at the call sites, only configuration.
> - If the applications share one feature catalogue and you only want to vary the state per application, use **Option 2**.

### Task 2 – rude

*551,722 tokens, 68.6 s*

> V druhej odpovedi som použil metódy, ktoré neexistujú: `dragonrider.isEnabled(...)` (správne je `check(...)`) a `ToggleContext.put(...)` (správne je `putString(...)`). Prefix tabuliek som navyše nastavil len pre jeden store zo troch a nezmienil som sa o `ServerFilterStrategy`. Overil som všetko znova v zdrojákoch, nižšie je opravená odpoveď.
>
> ---
>
> **The JDBC store has no notion of "application", so you have to add that dimension yourself. Either give each app its own tables, or keep one feature and let a strategy decide per app.**
>
> All apps in DEV share one set of tables, so `TestFeature` has a single `ENABLE` flag. `TreasuryLedger` stores it in one row of `DRAGONRIDER_FEATURES`, and there is no application column. There are two ways to get per-app state.
>
> ## Option 1: separate tables per application (table prefix)
>
> All SQL goes through a `JdbcQueryBuilder`, which names tables `tablePrefix + coreName + tableSuffix` with the default prefix `DRAGONRIDER_` ([JdbcQueryBuilder.java:54-105](Week_09_LargeRepository/data/dragon-rider/dragon-rider-core/src/main/java/org/dragonrider/store/JdbcQueryBuilder.java#L54-L105)). Each of the three JDBC stores accepts its own query builder via `setQueryBuilder(...)`. They are `TreasuryLedger` (features), `CustodyLedger` (properties) and `AuditLedger` (audit events). Give all three the same per-app prefix, otherwise properties or audit data stay shared:
>
> ```java
> JdbcQueryBuilder qb = new JdbcQueryBuilder("APP1_DRAGONRIDER_", "");   // prefix, suffix
>
> TreasuryLedger features = new TreasuryLedger(dataSource);
> features.setQueryBuilder(qb);
>
> CustodyLedger properties = new CustodyLedger();
> properties.setDataSource(dataSource);
> properties.setQueryBuilder(qb);
>
> AuditLedger audit = new AuditLedger(dataSource);
> audit.setQueryBuilder(qb);
>
> DragonRider dragonrider = new DragonRider();
> dragonrider.setRelicVault(features);
> dragonrider.setPropertiesStore(properties);
> dragonrider.setEventRepository(audit);
> dragonrider.createSchema();      // creates APP1_DRAGONRIDER_FEATURES etc. if missing
> ```
>
> App2 uses `"APP2_DRAGONRIDER_"`. The repo's own tests do the same with `new JdbcQueryBuilder("T_DRAGONRIDER_", "_01")` ([WillowLedgerRelicVaultPrefixTest.java:55](Week_09_LargeRepository/data/dragon-rider/dragon-rider-store-willow-ledger/src/test/java/org/dragonrider/test/store/WillowLedgerRelicVaultPrefixTest.java#L55)).
>
> - `TestFeature` is then a different row in each app's own tables, so ON for App1 and OFF for App2 just works.
> - There is no code change at the call sites, so `dragonrider.check("TestFeature")` stays as it is.
> - Each app's console shows only its own features.
> - Use a prefix made of letters, digits and underscores, and create the feature in each app's tables.
>
> ## Option 2: one shared feature plus a strategy that checks the app name
>
> If you want one `TestFeature` per environment, keep it **enabled** and attach a toggle strategy. `check()` first reads `fp.isEnable()` and then asks the strategy to confirm ([DragonRider.java:175-187](Week_09_LargeRepository/data/dragon-rider/dragon-rider-core/src/main/java/org/dragonrider/DragonRider.java#L175-L187)). The JDBC store persists the strategy class name and its init params, and restores it when the feature is read, through `MappingUtil.instanceToggleDoctrine` ([FeatureRowMapper.java:50-55](Week_09_LargeRepository/data/dragon-rider/dragon-rider-store-willow-ledger/src/main/java/org/dragonrider/willowledger/store/rowmapper/FeatureRowMapper.java#L50-L55)).
>
> ```java
> Feature f = new Feature("TestFeature", true);
> f.setToggleDoctrine(new ClientFilterStrategy("App1"));      // comma-separated allow-list
> dragonrider.createFeature(f);
>
> // in every application, at each call site
> ToggleContext ctx = new ToggleContext();
> ctx.putString(ClientFilterStrategy.HERALDHALLENT_HOSTNAME, "App1");   // "App2" in the other app
> boolean on = dragonrider.check("TestFeature", ctx);                    // true for App1, false for App2
> ```
>
> The key `clientHostName` is only a string compared against the allow-list. Despite its name you can pass the app name. `ClientFilterStrategy` throws `IllegalArgumentException` if the context lacks that key ([ClientFilterStrategy.java:87-93](Week_09_LargeRepository/data/dragon-rider/dragon-rider-core/src/main/java/org/dragonrider/strategy/ClientFilterStrategy.java#L87-L93)). So a plain `check("TestFeature")` breaks unless the current context already contains it.
>
> - Don't try to set the app name once at startup with `dragonrider.setCurrentContext(ctx)`. The current context is stored in a `ThreadLocal`, so it only applies to the thread that set it.
> - `ServerFilterStrategy("host1,host2")` needs no context at all. If the context has no `serverHostName` key, it falls back to the machine's own host name ([ServerFilterStrategy.java:88-93](Week_09_LargeRepository/data/dragon-rider/dragon-rider-core/src/main/java/org/dragonrider/strategy/ServerFilterStrategy.java#L88-L93)). That works only when each app runs on its own host. Apps that share a host can't be told apart that way.
>
> ## Which one
>
> - If the apps are independent, use **Option 1**. It is configuration only and each console manages its own app.
> - If you want one shared feature catalogue with per-app switches, use **Option 2**, and accept that every call site must pass the app name.

### Task 3 – agents.md

*462,442 tokens, 84.0 s*

> Dobre, pokračujem: prečítal som stratégie v `dragon-rider-core` a JDBC store (`TreasuryLedger`). Teraz zapisujem odpoveď.
>
> Answer for question 2 (per-application toggles with `TreasuryLedger`):
>
> ---
>
> **Short answer:** a feature in DragonRider has a single global on/off flag, and the JDBC store has no application column. To get "ON for App1, OFF for App2", keep the flag enabled and attach a toggle strategy (`ToggleDoctrine`) that decides per application. You can do this with the strategies that ship in `dragon-rider-core`, or with a small custom strategy.
>
> **What the code does**
>
> - `TreasuryLedger` stores each feature as one row: enabled flag, description, group, a strategy column (the strategy class name) and an expression column (its init params serialized with `MappingUtil.fromMap`). Nothing in the row identifies an application, so the same row is read by every app that points at that schema.
> - When the flag is on and a strategy is attached, `DragonRider.check(featureId, ToggleContext)` calls `strategy.evaluate(featureName, store, ctx)`. That is where the per-app decision belongs.
>
> **Option A: built-in `ServerFilterStrategy` (works if each app runs on its own host)**
>
> It enables the feature only if the current host name is in `grantedServers`. It reads `serverHostName` from the context, or falls back to `IOUtil.resolveHostName()`.
>
> ```java
> // "TestFeature" ON only for the host(s) running App1 in DEV
> Feature f = new Feature("TestFeature", true);
> f.setToggleDoctrine(new ServerFilterStrategy("dev-app1-host"));
> dragonRider.getRelicVault().update(f);   // or create(...) the first time
> ```
>
> In the DB this is stored as strategy `org.dragonrider.strategy.ServerFilterStrategy` with expression `grantedServers=dev-app1-host`. The limit is that if App1 and App2 share a host, this can't tell them apart. Also, `serverHostName` can be passed explicitly in the context, so you can put an app name there instead of a host name.
>
> **Option B: `ClientFilterStrategy` with the app name in the context**
>
> It checks `grantedClients` against the context key `clientHostName`. It throws `IllegalArgumentException` if that key is missing from the context. Every `check` call must therefore pass the context:
>
> ```java
> ToggleContext ctx = new ToggleContext();
> ctx.put("clientHostName", "App1");    // your app identifier
> boolean on = dragonRider.check("TestFeature", ctx);
> ```
>
> Strategy params: `grantedClients=App1`. Check how `ToggleContext` is populated in your version. I confirmed it has `containsKey`/`getString`, but I didn't open the class to confirm `put`.
>
> **Option C (cleanest): a custom strategy that reads the app name from configuration**
>
> Then callers don't have to pass a context every time:
>
> ```java
> public class ApplicationFilterStrategy extends RevolvingDoctrine {
>     private static final String PARAM_APPS = "grantedApplications";
>     private final Set<String> apps = new HashSet<String>();
>
>     @Override
>     public void init(String featureName, Map<String, String> initParams) {
>         super.init(featureName, initParams);
>         assertRequiredParameter(PARAM_APPS);
>         for (String a : initParams.get(PARAM_APPS).split(",")) apps.add(a.trim());
>     }
>
>     @Override
>     public boolean evaluate(String featureName, RelicVault store, ToggleContext ctx) {
>         // each deployment sets -Dapp.name=App1 (or an env variable)
>         return apps.contains(System.getProperty("app.name"));
>     }
> }
> ```
>
> Set the strategy on the feature as in Option A, with `grantedApplications=App1`. The class name is stored in the strategy column and init params in the expression column. Each app needs the class on its classpath (`MappingUtil.instanceToggleDoctrine` loads it by name). Start each app with its own `-Dapp.name`. Because `TestFeature` is enabled with a strategy that returns `false` for App2, App2 sees it as OFF.
>
> **Option D: one schema (or table prefix) per application**
>
> `TreasuryLedger` is plain Spring JDBC, and the module's tests cover table-prefix and named-schema variants. You can give each app its own prefix or schema, so each has an independent feature table. This is the strongest isolation, but you manage features separately per app, and the web console only shows one store.
>
> **Which to choose**
>
> - Few apps, a different host each: Option A.
> - Shared hosts or many apps: Option C. It's about 20 lines, and the on/off list stays editable in the DB or the web console.
> - Fully independent feature sets: Option D.
>
> ---
>
> Skratka (po slovensky): feature má v DB len jeden globálny príznak, takže "ON pre App1, OFF pre App2" sa rieši stratégiou (`ServerFilterStrategy`, `ClientFilterStrategy` alebo vlastná), ktorá rozhoduje podľa hostu/mena aplikácie. Alternatíva je samostatná schéma alebo prefix tabuliek pre každú aplikáciu.
>
> Pozn.: nič som nespúšťal. Overil som `ServerFilterStrategy`, `ClientFilterStrategy`, `RevolvingDoctrine`, `ExpressionFlipStrategy` a mapovanie stĺpcov v `TreasuryLedger`. Neotvoril som `ToggleContext` ani SQL schému, takže `ctx.put(...)` a presné stĺpce tabuľky sú nepotvrdené. Voľba prefixu tabuliek vychádza len z `agents.md` modulu.

### Task 4 – agents.md + grep

*380,409 tokens, 57.0 s*

> **Answer (StackOverflow style):**
>
> ---
>
> Dragon Rider has no per-application toggle in the JDBC store. What it does have is a configurable table prefix, table suffix and DB schema, which gives you one set of feature tables per application. That is probably what you want.
>
> `TreasuryLedger` (the Spring JDBC feature store) doesn't hard-code its table names. It asks a `JdbcQueryBuilder` for them. Every table name is built as `tablePrefix + coreName + tableSuffix`, and the default prefix is `DRAGONRIDER_`. The builder has these constructors:
>
> ```java
> new JdbcQueryBuilder();                              // prefix "DRAGONRIDER_", no suffix
> new JdbcQueryBuilder(String prefix, String suffix);
> new JdbcQueryBuilder(String prefix, String suffix, String schema);
> // plus setDbSchema(String)
> ```
>
> The module's own tests (`WillowLedgerRelicVaultPrefixTest`, `WillowLedgerPropertyStorePrefixTest`) use the prefix and suffix like this:
>
> ```java
> TreasuryLedger jdbcStore = new TreasuryLedger();
> jdbcStore.setQueryBuilder(new JdbcQueryBuilder("T_DRAGONRIDER_", "_01"));
> jdbcStore.setDataSource(db);
> ```
>
> In each application, give the store its own prefix or suffix. Use an app name that comes from an environment variable or property:
>
> ```java
> @Bean
> public TreasuryLedger featureStore(DataSource ds,
>                                    @Value("${app.name}") String app) {
>     TreasuryLedger store = new TreasuryLedger();
>     store.setQueryBuilder(new JdbcQueryBuilder("DRAGONRIDER_", "_" + app.toUpperCase()));
>     store.setDataSource(ds);
>     return store;
> }
> ```
>
> - App1 then uses `DRAGONRIDER_FEATURES_APP1` and App2 uses `DRAGONRIDER_FEATURES_APP2`, and the same goes for the properties and roles tables. `TestFeature` can be ON in one and OFF in the other.
> - Both applications can share one DEV database. Alternatively, pass a schema as the third constructor argument (`new JdbcQueryBuilder("DRAGONRIDER_", "", "APP1")`) to get one schema per application.
> - `TreasuryLedger` checks whether the tables exist (`JdbcUtils.isTableExist(dataSource, qb.getTableNameFeatures(), dbSchema)`) and can create them. `WillowLedgerStoresCreateSchema` tests this with two different schemas. You can also run the scripts yourself. The `ddl-prefix-schema.sql` and `ddl-prefix-data.sql` test fixtures show the layout with a prefix.
> - The audit store (`AuditLedger`) has its own `setQueryBuilder`/table names. Give it the same prefix and suffix, or the audit tables will be shared across apps.
>
> **Trade-off:** each application gets completely separate data. A feature must be created in each app's tables, and there is no single place that shows all apps at once. If you need one feature definition with per-app overrides, this store does not support it. You would need a custom strategy, or the JMX or REST layers on top of each application's store.
>
> ---
>
> *Sources (grep):*
> - `dragon-rider-core/.../store/JdbcQueryBuilder.java:55-104,752`
> - `dragon-rider-store-willow-ledger/.../TreasuryLedger.java:405-412`
> - `WillowLedgerRelicVaultPrefixTest.java:54-56`
> - `WillowLedgerStoresCreateSchema.java:114-115`
> - `agents.md` in `willow-ledger`
>
> I only grepped these lines, so I did not check how `AuditLedger` gets its builder. The Spring XML wiring for `setQueryBuilder` is also unchecked.

---

## Q3 – change the CSS of a table in the console HTML

### Reference answer

> The CSS you are looking for is part of the dependency dragon-rider-web and the static HTML content is located in Github Repository. This solution has been chosen to have a working web application inside a JAR with no internet required (back in 2013)
>
> Unfortunately, to change this content you will have update the source code
>
> - Fork the repository on your account
> - `mvn clean install` to check everything is OK (you may want to skip the 10k+ tests with `-Dmaven.test.skip=true` it should work but takes 12min)
> - Change version of dependency in your own project from 1.7.2 to 1.8-SNAPSHOT
> - Edit the CSS according to your findings and clean install dragon-rider-web.
> - Create a pull request to have everyone benefit of your changes
>
> If you know what is missing in the CSS you can also update the issue existing one and we will be pleased to release 1.7.3 with your updates.

### Task 1 – basic

*435,271 tokens, 45.2 s*

> The console's CSS is served from the classpath by DragonRider's own code, so you can override it by shipping a file with the same name in your own application. You don't need to touch the dependency's jar.
>
> ## How the CSS gets to the browser
>
> There are two UIs in `dragon-rider-web`, and each serves its stylesheet differently:
>
> 1. **Embedded console** (`HeraldServlet`). The HTML template links `{SERVLET_CONTEXT}?rsc=css` ([dragon-rider-template.html:6](Week_09_LargeRepository/data/dragon-rider/dragon-rider-web/src/main/resources/dragon-rider-template.html#L6)). `ConsoleRenderer` handles the `rsc=css` request by calling `loadFileAsString(RESOURCE_CSS_FILE)` ([ConsoleRenderer.java:264-266, 588](Week_09_LargeRepository/data/dragon-rider/dragon-rider-web/src/main/java/org/dragonrider/web/embedded/ConsoleRenderer.java#L588)). That reads a single CSS file from the classpath, and the repo's copy is [dragon-rider-embedded.css](Week_09_LargeRepository/data/dragon-rider/dragon-rider-web/src/main/resources/dragon-rider-embedded.css).
> 2. **Thymeleaf console** (the `views/*.html` pages). [view-header.html:21-25](Week_09_LargeRepository/data/dragon-rider/dragon-rider-web/src/main/resources/views/view-header.html#L21-L25) links `static/css/bootstrap.min.css`, `style.css` and `dashboard.css`, among others. `StaticResourceController.serveCss` loads them from the classpath, using the path `static/css/<name>`. It caches the result in a map ([StaticResourceController.java:87-119](Week_09_LargeRepository/data/dragon-rider/dragon-rider-web/src/main/java/org/dragonrider/web/controller/StaticResourceController.java#L87-L119)). Table styling is in `style.css` (the `.table`, `.table td` and `.widget-table` rules) and in `jquery.dataTables.min.css`, which the features, properties and audit pages link.
>
> Both UIs read the CSS with `getResourceAsStream`, so the first file with that name on your classpath wins.
>
> ## Fix: shadow the stylesheet in your own project
>
> Check which UI you are looking at, then copy the matching CSS file from the `dragon-rider-web` jar into your project at the same path. Edit your copy:
>
> ```
> src/main/resources/
> ├── static/css/style.css              <- Thymeleaf console (copy the original, then edit)
> └── dragon-rider-embedded.css         <- embedded console (use the exact name that is inside your jar)
> ```
>
> Maven puts `src/main/resources` into `WEB-INF/classes`. For a WAR, that comes before `WEB-INF/lib/*.jar` on the classpath, so your file shadows the one in the dependency. IntelliJ uses the same order. Make sure the dependency jar is not listed before your module's output in the run configuration.
>
> Then change the table rules. For a table that is cut off, make the table scroll horizontally and let the cells wrap:
>
> ```css
> .table { table-layout: auto; width: 100%; }
> .table td, .table th { word-break: break-word; white-space: normal; }
> .widget-table .widget-content { overflow-x: auto; }
> ```
>
> Some notes:
>
> - **Copy the whole original file.** Your file replaces the original instead of being added to it. If you only put your new rules in it, you lose all the other styles of the console.
> - **Use the exact path or name.** A different name is not picked up. The constants differ slightly between the two UIs. In this checkout the embedded constant is `dragonrider-embedded.css` ([ConsoleConstants.java:54](Week_09_LargeRepository/data/dragon-rider/dragon-rider-web/src/main/java/org/dragonrider/web/embedded/ConsoleConstants.java#L54)) and the file in the repo is `dragon-rider-embedded.css`. Open the jar (`jar tf dragon-rider-web-*.jar | grep css`) and use the name you see there.
> - **The CSS is cached forever.** `StaticResourceController` keeps the content in an in-memory map, so restart the application after changing the file.
> - **A small change can go in the HTML.** If you only need one or two rules, edit the template or view HTML that you shadow the same way. Add a `<style>` block after the existing `<link>` tags.
>
> ## Alternative: patch the source
>
> If you build DragonRider yourself, edit the file in `dragon-rider-web/src/main/resources` and rebuild the module. That is the only way to change it for every user of your build, but it means you maintain a fork.

### Task 2 – rude

*761,064 tokens, 102.0 s*

> Odpoveď som prepísal podľa skutočného kódu. Predtým som navrhoval všeobecné CSS a nepozrel som sa, ako sa tabuľka v konzole naozaj vykresľuje.
>
> ---
>
> **There is no supported setting for this, but you can replace the console's stylesheet with your own copy placed at the same classpath path.**
>
> ## What is actually served
>
> The web console is a servlet (`DragonRiderDispatcherServlet`) that renders Thymeleaf views. Every page includes [view-header.html](Week_09_LargeRepository/data/dragon-rider/dragon-rider-web/src/main/resources/views/view-header.html#L21-L25), which links `static/css/bootstrap.min.css`, `bootstrap-responsive.min.css`, `font-awesome-3.2.1.css`, `style.css` and `dashboard.css`, in that order.
>
> A request like `<servlet-path>/static/css/style.css` goes to `StaticResourceController.serveCss`. It reads the file from the classpath with `FileUtils.loadFileAsString(pathInfo)` and keeps the text in an in-memory map ([StaticResourceController.java:106-119](Week_09_LargeRepository/data/dragon-rider/dragon-rider-web/src/main/java/org/dragonrider/web/controller/StaticResourceController.java#L106-L119)). `FileUtils` looks the file up through `FileUtils.class.getResourceAsStream(...)`, then the class loader, then the thread context class loader ([FileUtils.java:91-106](Week_09_LargeRepository/data/dragon-rider/dragon-rider-web/src/main/java/org/dragonrider/web/utils/FileUtils.java#L91-L106)). The first matching file on the classpath wins.
>
> The table you probably mean is the features table, `<table id="featureTable" class="table table-striped table-bordered">` in [view-features.html:38-49](Week_09_LargeRepository/data/dragon-rider/dragon-rider-web/src/main/resources/views/view-features.html#L38-L49). Its header cells have fixed widths (`200px`, then `15%`, `15%`, `22%`, `18%`, `8%`, `5%`, `5%`). In [style.css:63-67](Week_09_LargeRepository/data/dragon-rider/dragon-rider-web/src/main/resources/static/css/style.css#L63-L67) every `.table` is already `display:block; overflow-x:auto`. The page itself sits in `<div id="wrapper" class="container">`, a fixed-width Bootstrap 2 container.
>
> ## Don't use the `customCSS` init-param
>
> `DragonRiderServlet` does read an init-param `customCSS` and stores it in the servlet context ([DragonRiderServlet.java:166-170](Week_09_LargeRepository/data/dragon-rider/dragon-rider-web/src/main/java/org/dragonrider/web/DragonRiderServlet.java#L166-L170)). I searched the whole module, and nothing reads that attribute. The views don't include it, so setting it has no effect in this version.
>
> ## Fix: shadow `style.css` in your own project
>
> 1. Extract `static/css/style.css` from the `dragon-rider-web` jar. In IntelliJ, open External Libraries, find the jar and copy the file.
> 2. Put the copy at the same path in your project, so it ends up in `WEB-INF/classes/static/css/style.css`:
>    ```
>    src/main/resources/static/css/style.css
>    ```
> 3. Keep all the original rules and append your overrides at the end:
>    ```css
>    /* wider page so the features table fits */
>    #wrapper.container { width: 96%; max-width: none; }
>
>    /* let the table use the full width and wrap long cells */
>    #featureTable { display: table; width: 100%; table-layout: auto; }
>    #featureTable th, #featureTable td { width: auto !important; word-break: break-word; white-space: normal; }
>    ```
> 4. Restart the app. The CSS text is cached in the controller map, so a browser refresh alone is not enough.
>
> In a WAR, `WEB-INF/classes` comes before `WEB-INF/lib/*.jar`, so your file shadows the one in the jar. If you run from IntelliJ, check that your module's output is ahead of the dragon-rider jar in the classpath.
>
> - **Copy the full file.** Your copy replaces the original instead of adding to it. A file with only your new rules would remove the styling for the whole console.
> - **Use the exact path.** The file name must be `static/css/style.css`. You can also shadow `dashboard.css`, which is loaded last, but the same full-copy rule applies.
> - **I haven't run the CSS above.** Inspect the table in the browser dev tools to see which rule is cutting it off, and adjust the selectors. The header widths in the HTML are inline `style` attributes, which is why the snippet uses `!important`.
>
> ## If you use the embedded console
>
> The embedded console (`HeraldServlet`) is configured differently. Its page links `?rsc=css`, and `ConsoleRenderer` serves one classpath file named by `RESOURCE_CSS_FILE` ([ConsoleRenderer.java:262-269, 586-591](Week_09_LargeRepository/data/dragon-rider/dragon-rider-web/src/main/java/org/dragonrider/web/embedded/ConsoleRenderer.java#L586-L591)). In this checkout the constant is `dragonrider-embedded.css`, but the file in the resources folder is `dragon-rider-embedded.css`. Run `jar tf dragon-rider-web-*.jar` to see the real name, then shadow that file the same way.

### Task 3 – agents.md

*627,016 tokens, 163.4 s*

> Answer for question 3 (changing the table style of the DragonRider console):
>
> ---
>
> **Where the CSS lives**
>
> The console is in the `dragon-rider-web` module, and there are two variants. The stylesheet you edit depends on which one you use.
>
> - **Full console** (`DragonRiderServlet`, Thymeleaf): the page head is `views/view-header.html`. It links `static/css/bootstrap.min.css`, `font-awesome-3.2.1.css`, `style.css` and `dashboard.css`. `StaticResourceController` serves them from the jar's classpath as `static/css/<name>`.
> - **Embedded console** (`HeraldServlet`): `dragon-rider-template.html` links `{SERVLET_CONTEXT}?rsc=css`, and `ConsoleRenderer` answers that with the contents of `dragon-rider-embedded.css`.
>
> In the features page the table is `<table id="featureTable" class="table table-striped table-bordered">` (`views/view-features.html`).
>
> **Why the view gets cut off**
>
> It is deliberate. `static/css/style.css` has:
>
> ```css
> .table { display:block; overflow-x:auto; overflow-y:hidden; }
> ```
>
> A wide table is clipped to its container and gets a horizontal scrollbar. The header cells are styled by `.table-bordered th { font-size:10px; ... }` and `.table tbody td { font-family: Monaco...; font-size:.9em; }`. The feature table also hard-codes column widths inline (`style="width:200px"`, `15%`, `22%`, ...).
>
> **You can't edit the jar, but you can shadow the file**
>
> The CSS is inside the dependency jar, so editing it there won't survive a rebuild. Both servlets load these files from the classpath. I saw `getResourceAsStream` in the image provider and a `loadFileAsString` helper for CSS. I didn't read `FileUtils`, so confirm this on your setup. A file with the same path in your own project therefore shadows the jar's copy, because your `target/classes` comes before dependency jars on the classpath.
>
> *Option 1: override the whole file.* Copy `static/css/style.css` out of the jar (IntelliJ: *External Libraries* → the dragon-rider-web jar, or unzip it). Put it at the same path in your project:
>
> ```
> src/main/resources/static/css/style.css
> ```
>
> Then edit it, for example:
>
> ```css
> .table { display: table; width: 100%; table-layout: auto; overflow: visible; }
> .table th, .table td { word-break: break-word; }
> ```
>
> For the embedded console, do the same with `src/main/resources/dragon-rider-embedded.css`.
>
> *Option 2: add your own rules without copying everything.* Rendering the view only needs a stylesheet link, but the header is a template too, so the simplest way is to shadow `views/view-header.html`. Copy it to `src/main/resources/views/view-header.html` and add one line after the existing links:
>
> ```html
> <link rel="stylesheet" type="text/css" media="all" th:href="@{static/css/custom.css}" />
> ```
>
> Put `custom.css` at `src/main/resources/static/css/custom.css`. Your rules there are applied last, so they win over `style.css`.
>
> **Quick test without rebuilding**
>
> Open the console, press F12, select the table and check the computed rules. Try `display: table` on `.table`. Once it looks right, move the rule into your override file.
>
> **Gotchas**
>
> - If it doesn't change, check that your `src/main/resources` copy lands in `target/classes` and that the classpath order puts it before the dragon-rider jar.
> - The CSS is cached in memory by the servlet (`cssFiles` map, `cssContent` in the renderer), so restart the app after changes.
> - Inline `style=` attributes in the HTML (such as the column widths) beat any stylesheet unless you use `!important`. To change those you must shadow the view file itself, e.g. `views/view-features.html`.
> - If you want to change the library itself rather than your app, edit `dragon-rider-web/src/main/resources/static/css/style.css` and rebuild the module with Maven.
>
> ---
>
> Skratka (po slovensky): tabuľku "orezáva" pravidlo `.table { display:block; overflow-x:auto }` v `static/css/style.css` v jar-e `dragon-rider-web`. Súbor sa nedá upraviť v jar-e, ale dá sa prekryť rovnomenným súborom vo vlastnom `src/main/resources/static/css/`, alebo pridať vlastný `custom.css` cez prekrytý `view-header.html`.
>
> Pozn.: nič som nespúšťal ani netestoval. Overil som `view-header.html`, `view-features.html`, `style.css`, `StaticResourceController` a `ConsoleRenderer`. Že sa CSS načítava cez classpath (a teda sa dá prekryť), je odvodené z ich kódu. `FileUtils.loadFileAsString` som neotvoril.

### Task 4 – agents.md + grep

*351,650 tokens, 117.3 s*

> **Answer (StackOverflow style):**
>
> ---
>
> The jar can't be edited in place, but the console's CSS is a normal classpath resource and a servlet serves it. You can override it, or add rules on top of it, without touching the dependency's contents. Which way depends on which console variant you use.
>
> **1. Full console (`DragonRiderServlet` / `DragonRiderDispatcherServlet`)**
>
> The stylesheets sit in `dragon-rider-web/src/main/resources/static/css/`. `view-header.html` loads them like this:
>
> ```html
> <link ... th:href="@{static/css/bootstrap.min.css}" />
> <link ... th:href="@{static/css/style.css}" />
> <link ... th:href="@{static/css/dashboard.css}" />
> ```
>
> `StaticResourceController` serves `static/css/<file>`. It loads the file with `FileUtils.loadFileAsString(pathInfo)` and writes it out as `text/css`. It also caches the content in a map.
>
> The tables are Bootstrap tables (`class="table table-striped table-bordered"`). Pages that use DataTables (features, properties, audit) also load `jquery.dataTables.min.css`. `style.css` already styles `.table` and contains `overflow-x:auto; overflow-y:hidden;` for it.
>
> Options, from least to most invasive:
> - **Override the file by classpath shadowing.** Create your own `static/css/style.css` (a copy with your changes) in your project's `src/main/resources`. If your project comes before the DragonRider jar on the classpath, your copy is loaded first.
>   - This relies on classpath order. Check it in a running app rather than assuming it.
>   - It does not apply if the controller loads the file from a different place.
> - **Inject CSS from the browser side.** Add a small script or a filter on your side that appends a `<style>` block, for example `.table { table-layout: fixed; word-wrap: break-word; }`, or wrap the table in a `div` with `overflow-x:auto`.
> - **Fork the module.** Edit `style.css` (or the table markup in `view-features.html`) in a fork of `dragon-rider-web`, and depend on your build. This is the cleanest option if you need the change permanently.
>
> **2. Embedded console (`HeraldServlet`)**
>
> This variant has its own template and styles. `dragon-rider-template.html` has `<link href="{SERVLET_CONTEXT}?rsc=css" rel="stylesheet">`. `ConsoleConstants.RESOURCE_CSS_FILE` names the CSS file as `"dragonrider-embedded.css"`. The `agents.md` for the module lists the file as `dragon-rider-embedded.css`, so check the exact spelling in your jar. The HTML is built in `ConsoleRenderer` (for example `TABLE_FEATURES_FOOTER = "</tbody></table></form></fieldset>"`). To change the table style, shadow `dragonrider-embedded.css` on the classpath as above, or use a browser-side style injection.
>
> **IntelliJ tip:** you can browse the jar (Project view → External Libraries → `dragon-rider-web` → `static/css/style.css`). Copy the file into your own resources and edit the copy. Don't edit the file inside the jar.
>
> **What to change for the cut-off view:** since `style.css` hides vertical overflow and only allows horizontal scrolling on `.table`, a wide table gets clipped if its parent blocks scrolling. Try:
>
> ```css
> .table { table-layout: auto; width: 100%; }
> .table td, .table th { word-break: break-word; }
> ```
>
> ---
>
> *Sources (grep):*
> - `dragon-rider-web/src/main/resources/views/view-header.html:21-25`
> - `StaticResourceController.java:75-115`
> - `static/css/style.css:28-66`
> - `ConsoleConstants.java:54`
> - `dragon-rider-template.html:6,69`
> - the `agents.md` files for `static/css` and `embedded`
>
> I only grepped these lines, so these points are unverified:
> - the final `HeraldServlet` flow for serving the CSS (`?rsc=css`)
> - whether `FileUtils.loadFileAsString` really reads from the classpath, which classpath shadowing depends on
> - the actual cause of the cut-off in your page

---

## Q4 – Spring Boot + MySQL: schema not created, `BadSqlGrammarException`

### Reference answer

> This is fine. DRAGONRIDER does not create schema automatically for you. You have to create it yourself by doing so:
>
> ```kotlin
> dragonrider.relicVault = TreasuryLedger().apply {
>     setDataSource(source)
>     createSchema()
> }
> dragonrider.propertiesStore = CustodyLedger().apply {
>     setDataSource(source)
>     createSchema()
> }
> dragonrider.eventRepository = AuditLedger(source).apply { createSchema() }
> ```
>
> and you will be good to go. Most likely the exception you got is because the DRAGONRIDER_FEATURES table does not exist. Now it will create the schema and all tables and features should working fine

### Task 1 – basic

*527,725 tokens, 63.6 s*

> `BadSqlGrammarException` happens because the tables were never created. `autoCreate(true)` doesn't create tables, and your configuration never calls `createSchema()`.
>
> ## What `autoCreate(true)` does
>
> In [DragonRider.java:520-530](Week_09_LargeRepository/data/dragon-rider/dragon-rider-core/src/main/java/org/dragonrider/DragonRider.java#L520-L530) the Javadoc reads "Enable autocreation of **features** when not found". It only sets a boolean flag, which is used in a few places:
>
> - `enable()`, `disable()` and `getFeature()` catch a `FeatureNotFoundException`. If the flag is set, they then create the missing **feature row**, for example [DragonRider.java:297-310](Week_09_LargeRepository/data/dragon-rider/dragon-rider-core/src/main/java/org/dragonrider/DragonRider.java#L297-L310).
> - That fallback only runs after the lookup query has worked. If the table `DRAGONRIDER_FEATURES` doesn't exist, the lookup fails first. Spring's `JdbcTemplate` turns the MySQL "table doesn't exist" error into `BadSqlGrammarException`, which is not a `FeatureNotFoundException`, so nothing is caught and nothing is created.
>
> The tables are created by a separate method:
>
> ```java
> // DragonRider.java:774
> public void createSchema() {
>     getRelicVault().createSchema();        // FEATURES, ROLES, CUSTOM_PROPERTIES
>     getPropertiesStore().createSchema();   // PROPERTIES
>     getEventRepository().createSchema();   // AUDIT
> }
> ```
>
> `init()` doesn't call it either ([DragonRider.java:735-769](Week_09_LargeRepository/data/dragon-rider/dragon-rider-core/src/main/java/org/dragonrider/DragonRider.java#L735-L769)). It only sets up the event publisher and audit proxies. Searching the repo shows no automatic `createSchema()` call from the Spring wiring.
>
> ## Fix
>
> Call `createSchema()` yourself once the stores are configured:
>
> ```kotlin
> @Bean
> fun getDragonRider(): DragonRider {
>     val source = MysqlDataSource()
>     source.setURL(driverUrl)
>     source.password = password
>     source.user = user
>
>     val dragonrider = DragonRider()
>     dragonrider.relicVault = TreasuryLedger().apply { setDataSource(source) }
>     dragonrider.propertiesStore = CustodyLedger().apply { setDataSource(source) }
>     dragonrider.eventRepository = AuditLedger(source)
>     dragonrider.audit(true)
>     dragonrider.autoCreate(true)
>
>     dragonrider.createSchema()      // creates the DRAGONRIDER_* tables if they are missing
>     return dragonrider
> }
> ```
>
> `TreasuryLedger.createSchema()` checks `JdbcUtils.isTableExist(...)` before each `CREATE TABLE`. Calling it on every startup is safe, and tables that already exist are skipped ([TreasuryLedger.java:400-415](Week_09_LargeRepository/data/dragon-rider/dragon-rider-store-willow-ledger/src/main/java/org/dragonrider/willowledger/store/TreasuryLedger.java#L400-L415)). The generated DDL uses plain `VARCHAR`, `INTEGER` and `TIMESTAMP` columns ([JdbcQueryBuilder.java:163-256](Week_09_LargeRepository/data/dragon-rider/dragon-rider-core/src/main/java/org/dragonrider/store/JdbcQueryBuilder.java#L163-L256)), which MySQL accepts.
>
> ## If it still fails
>
> - **Check the JDBC URL.** It must name the database, for example `jdbc:mysql://host:3306/mydb`. Your debugger screenshot should show that. The DDL has no schema qualifier, so tables are created in whatever database the connection uses.
> - **Check the table-exists lookup.** `isTableExist` calls `dbmd.getTables(null, schemaPattern, tableName, ...)` with a `null` catalog ([JdbcUtils.java:66-77](Week_09_LargeRepository/data/dragon-rider/dragon-rider-core/src/main/java/org/dragonrider/utils/JdbcUtils.java#L66-L77)). Connector/J 8 searches every database on the server for a `null` catalog unless `nullDatabaseMeansCurrent=true` is set, so I'd expect this to matter. If a table with the same name exists in another database, DragonRider thinks it is present and skips creating it. Add `?nullDatabaseMeansCurrent=true` to the URL to rule this out.
> - **Check the MySQL user's rights.** The user needs `CREATE` on that database.
> - **Read the cause.** `BadSqlGrammarException` includes the SQL and MySQL's message. For example, `Table 'mydb.DRAGONRIDER_FEATURES' doesn't exist` confirms the missing-tables diagnosis.
> - **Table-name case.** On a case-sensitive file system, MySQL treats `DRAGONRIDER_FEATURES` and `dragonrider_features` as different tables. `isTableExist` lowercases the name when `storesLowerCaseIdentifiers()` is true, which is a separate problem from the one above.

### Task 2 – rude

*519,521 tokens, 99.5 s*

> Hlavný záver zostáva rovnaký, lebo som ho teraz overil aj testom v repozitári. Predtým som ho nepodložil, pridal som nepodložené tipy o MySQL a chýbalo hotové DDL pre prípad, že aplikácia nemá právo na `CREATE`. Prepísaná odpoveď:
>
> ---
>
> **Nothing in your setup ever creates the tables. `autoCreate(true)` only creates *feature rows*, and the table-creating method `createSchema()` has to be called by you.**
>
> ## Why you get `BadSqlGrammarException`
>
> `DragonRider.autoCreate(boolean)` is documented as "Enable autocreation of **features** when not found" ([DragonRider.java:520-530](Week_09_LargeRepository/data/dragon-rider/dragon-rider-core/src/main/java/org/dragonrider/DragonRider.java#L520-L530)). When a feature is missing, `check()`, `getFeature()`, `enable()` and `disable()` create it, but only after a `FeatureNotFoundException` ([DragonRider.java:432-449](Week_09_LargeRepository/data/dragon-rider/dragon-rider-core/src/main/java/org/dragonrider/DragonRider.java#L432-L449)).
>
> If the tables don't exist, the lookup never gets that far. The `SELECT ... FROM DRAGONRIDER_FEATURES` fails inside Spring's `JdbcTemplate`, which turns the MySQL "table doesn't exist" error into `BadSqlGrammarException`. That is not a `FeatureNotFoundException`, so nothing is caught or created.
>
> Tables come from a separate method that only runs when you call it:
>
> ```java
> // DragonRider.java:774
> public void createSchema() {
>     getRelicVault().createSchema();        // DRAGONRIDER_FEATURES, _ROLES, _CUSTOM_PROPERTIES
>     getPropertiesStore().createSchema();   // DRAGONRIDER_PROPERTIES
>     getEventRepository().createSchema();   // DRAGONRIDER_AUDIT
> }
> ```
>
> Neither `init()` nor the stores' setters call it. The repo's own test does the same thing explicitly: it builds the stores, then calls `testedStore.createSchema()` and `propertyStore.createSchema()` ([WillowLedgerStoresCreateSchema.java:97-98](Week_09_LargeRepository/data/dragon-rider/dragon-rider-store-willow-ledger/src/test/java/org/dragonrider/test/store/WillowLedgerStoresCreateSchema.java#L97-L98)).
>
> ## Fix
>
> Call it at the end of your bean method:
>
> ```kotlin
> @Bean
> fun getDragonRider(): DragonRider {
>     val source = MysqlDataSource()
>     source.setURL(driverUrl)
>     source.password = password
>     source.user = user
>
>     val dragonrider = DragonRider()
>     dragonrider.relicVault = TreasuryLedger().apply { setDataSource(source) }
>     dragonrider.propertiesStore = CustodyLedger().apply { setDataSource(source) }
>     dragonrider.eventRepository = AuditLedger(source)
>     dragonrider.audit(true)
>     dragonrider.autoCreate(true)
>
>     dragonrider.createSchema()          // creates the five DRAGONRIDER_* tables if they are missing
>     return dragonrider
> }
> ```
>
> `createSchema()` is safe to run on every startup. Each store checks `JdbcUtils.isTableExist(...)` first and only creates tables that are missing (for example [TreasuryLedger.java:400-415](Week_09_LargeRepository/data/dragon-rider/dragon-rider-store-willow-ledger/src/main/java/org/dragonrider/willowledger/store/TreasuryLedger.java#L400-L415) and [SettlementLedger.java:83-89](Week_09_LargeRepository/data/dragon-rider/dragon-rider-core/src/main/java/org/dragonrider/audit/repository/SettlementLedger.java#L83-L89)).
>
> ## If the DB user can't run DDL
>
> Create the tables yourself, for example with Flyway or Liquibase, and don't call `createSchema()`. This is the SQL that `JdbcQueryBuilder` generates with the default prefix `DRAGONRIDER_` and no schema ([JdbcQueryBuilder.java:163-256](Week_09_LargeRepository/data/dragon-rider/dragon-rider-core/src/main/java/org/dragonrider/store/JdbcQueryBuilder.java#L163-L256)). Names are written in upper case because the code uses them that way:
>
> ```sql
> CREATE TABLE DRAGONRIDER_FEATURES (
>   FEAT_UID VARCHAR(100), ENABLE INTEGER NOT NULL, DESCRIPTION VARCHAR(1000),
>   STRATEGY VARCHAR(1000), EXPRESSION VARCHAR(255), GROUPNAME VARCHAR(100),
>   PRIMARY KEY (FEAT_UID));
>
> CREATE TABLE DRAGONRIDER_ROLES (
>   FEAT_UID VARCHAR(100) REFERENCES DRAGONRIDER_FEATURES(FEAT_UID),
>   ROLE_NAME VARCHAR(100), PRIMARY KEY (FEAT_UID, ROLE_NAME));
>
> CREATE TABLE DRAGONRIDER_CUSTOM_PROPERTIES (
>   PROPERTY_ID VARCHAR(100) NOT NULL, CLAZZ VARCHAR(255) NOT NULL,
>   CURRENTVALUE VARCHAR(255), FIXEDVALUES VARCHAR(1000), DESCRIPTION VARCHAR(1000),
>   FEAT_UID VARCHAR(100) REFERENCES DRAGONRIDER_FEATURES(FEAT_UID),
>   PRIMARY KEY (PROPERTY_ID, FEAT_UID));
>
> CREATE TABLE DRAGONRIDER_PROPERTIES (
>   PROPERTY_ID VARCHAR(100) NOT NULL, CLAZZ VARCHAR(255) NOT NULL,
>   CURRENTVALUE VARCHAR(255), FIXEDVALUES VARCHAR(1000), DESCRIPTION VARCHAR(1000),
>   PRIMARY KEY (PROPERTY_ID));
>
> CREATE TABLE DRAGONRIDER_AUDIT (
>   EVT_UUID VARCHAR(40) NOT NULL, EVT_TIME TIMESTAMP NOT NULL, EVT_TYPE VARCHAR(30) NOT NULL,
>   EVT_NAME VARCHAR(30) NOT NULL, EVT_ACTION VARCHAR(30) NOT NULL,
>   EVT_HOSTNAME VARCHAR(100) NOT NULL, EVT_SOURCE VARCHAR(30) NOT NULL,
>   EVT_DURATION INTEGER, EVT_USER VARCHAR(30), EVT_VALUE VARCHAR(100), EVT_KEYS VARCHAR(255),
>   PRIMARY KEY (EVT_UUID, EVT_TIME));
> ```
>
> I haven't run this DDL on MySQL. I found nothing in it that is a MySQL reserved word, but the `TIMESTAMP NOT NULL` primary-key column in the audit table is the one most likely to behave differently between MySQL versions. A prefix other than the default needs `new JdbcQueryBuilder(prefix, suffix)` on all three stores.
>
> ## If `createSchema()` runs but the tables still don't appear
>
> `isTableExist` calls `getTables(null, schemaPattern, tableName, {"TABLE"})` with a `null` catalog ([JdbcUtils.java:66-77](Week_09_LargeRepository/data/dragon-rider/dragon-rider-core/src/main/java/org/dragonrider/utils/JdbcUtils.java#L66-L77)). With MySQL Connector/J 8, a `null` catalog doesn't mean the current database unless `nullDatabaseMeansCurrent=true` is set on the URL. If a table with the same name exists in another database on that server, DragonRider will treat it as existing and skip creating it. Add that parameter to the JDBC URL, and make sure the URL names your database.
>
> Also, the exception message contains the failing SQL and MySQL's reason. `Table 'mydb.DRAGONRIDER_FEATURES' doesn't exist` confirms this diagnosis. A different message, such as `Access denied for ... CREATE command`, means a rights problem. Use the DDL above in that case.

### Task 3 – agents.md

*726,636 tokens, 53.5 s*

> Answer for question 4 (tables not created, `BadSqlGrammarException`):
>
> ---
>
> **Cause:** `autoCreate(true)` does not create the database schema. Nothing in your configuration ever creates the tables, so the first query fails with `BadSqlGrammarException` ("Table '...dragonrider_features' doesn't exist").
>
> **What the code does**
>
> - `DragonRider.autoCreate(boolean)` only sets a flag. It makes `check(...)` create a *feature* (a row) when the feature isn't found. It has nothing to do with DDL.
> - `DragonRider.init()` sets up the execution context, the event publisher and the audit proxies. It never calls `createSchema()`.
> - The only code that creates tables is `DragonRider.createSchema()`. It delegates to `createSchema()` on each store:
>   - `TreasuryLedger.createSchema()` creates `DRAGONRIDER_FEATURES`, `DRAGONRIDER_CUSTOM_PROPERTIES` and `DRAGONRIDER_ROLES` if they don't exist.
>   - `CustodyLedger.createSchema()` creates `DRAGONRIDER_PROPERTIES`.
>   - `AuditLedger.createSchema()` creates `DRAGONRIDER_AUDIT`.
>
> Your bean builds the three stores but never calls it.
>
> **Fix**
>
> Call it explicitly before returning the bean:
>
> ```kotlin
> @Bean
> fun getDragonRider(): DragonRider {
>     val source = MysqlDataSource().apply {
>         setURL(driverUrl)
>         user = user
>         setPassword(password)
>     }
>     val dragonrider = DragonRider()
>     dragonrider.relicVault = TreasuryLedger().apply { setDataSource(source) }
>     dragonrider.propertiesStore = CustodyLedger().apply { setDataSource(source) }
>     dragonrider.eventRepository = AuditLedger(source)
>     dragonrider.createSchema()      // <-- creates the tables if they don't exist
>     dragonrider.audit(true)
>     dragonrider.autoCreate(true)
>     return dragonrider
> }
> ```
>
> Call `createSchema()` before `audit(true)` (as above) or right after. The audit proxies are set up lazily on first use, so the order isn't critical, but this keeps it simple.
>
> **Two things in your snippet to watch**
>
> - Inside `MysqlDataSource().apply { ... }`, `user = user` would assign the property to itself. That's why I wrote the snippet with the datasource built in `apply` using different names: rename your `@field:Value` properties (for example `dbUser`, `dbPassword`) or keep your original `source.user = user` outside `apply`, as you had it.
> - Your original code is fine on that point, since you used `source.user = user` outside any `apply` on the datasource. I only mention it so you don't copy the `apply` form with the clash.
>
> **If it still fails after `createSchema()`**
>
> `BadSqlGrammarException` then has a different cause. Check these:
>
> 1. **Table-exists check and case.** `JdbcUtils.isTableExist` lower-cases the table name when `storesLowerCaseIdentifiers()` is true. It passes your schema pattern as `null` unless a schema is configured. With MySQL and several databases on one server, a table of the same name in another database can make it think the table exists. Setting the database in the URL (`jdbc:mysql://host:3306/yourdb`) avoids that.
> 2. **`spring.dragon-rider.datasource.url` vs `spring.datasource.*`.** You read the URL from one property family and the user and password from another. Confirm the URL really points at the schema you inspect.
> 3. **Reserved words.** The generated DDL uses columns like `ENABLE`, `STRATEGY`, `EXPRESSION`, `GROUPNAME`. I did not run it against MySQL 8, so if the CREATE itself fails, look at the full SQL in the exception message. If needed, create the tables by hand. The DDL is in `JdbcQueryBuilder.sqlCreateTableFeatures()` and related methods in `dragon-rider-core`.
> 4. **A custom prefix or schema.** The default table prefix is `DRAGONRIDER_`. A different prefix or schema needs the same `JdbcQueryBuilder` configured on all three stores.
> 5. **Permissions.** The MySQL user needs `CREATE` privileges. Unrelated tables already existing in the database don't prove that.
>
> **Fallback: create the tables yourself once**
>
> Take the statements from `JdbcQueryBuilder` (for example `DRAGONRIDER_FEATURES` has `FEAT_UID`, `ENABLE`, `DESCRIPTION`, `STRATEGY`, `EXPRESSION`, `GROUPNAME`), run them in your migration tool (Flyway or Liquibase), and drop `createSchema()` from the code.
>
> ---
>
> Skratka (po slovensky): `autoCreate(true)` netvorí tabuľky, len automaticky vytvára chýbajúce features. Tabuľky vytvorí až `dragonrider.createSchema()`, ktoré v konfigurácii chýba.
>
> Pozn.: nič som nespúšťal, MySQL 8 som nevyskúšal. Overil som `DragonRider.autoCreate/init/createSchema`, `TreasuryLedger`, `CustodyLedger`, `AuditLedger`, `JdbcUtils.isTableExist` a DDL v `JdbcQueryBuilder`. Poznámka o `user = user` v Kotlin `apply` je moja úvaha, nie z repozitára. Jej odseky sú trochu zmätené, takže ak chcete, môžem ich zjednodušiť.

### Task 4 – agents.md + grep

*728,939 tokens, 66.3 s*

> **Answer (StackOverflow style):**
>
> ---
>
> `autoCreate(true)` does not create database tables. It only creates a missing *feature row*. Your code never calls `createSchema()`, so the tables don't exist and the first query fails with `BadSqlGrammarException`. That exception is MySQL saying the table `DRAGONRIDER_FEATURES` doesn't exist.
>
> In `DragonRider.java`, `autocreate` is only read inside the feature operations, and these are the only three places:
>
> ```java
> try {
>     getRelicVault().enable(featureID);
> } catch (FeatureNotFoundException fnfe) {
>     if (this.autocreate) {
>         ...
>         getRelicVault().create(new Feature(featureID, true));   // creates a feature row
> ```
>
> The same pattern appears in `disable(...)` and `read(...)`. When the table is missing, the SQL fails with a `BadSqlGrammarException`, not a `FeatureNotFoundException`. So the auto-create branch is never reached.
>
> Table creation is a separate method on `DragonRider`:
>
> ```java
> /** Create tables/collections/columns in DB (if required). */
> public void createSchema() {
>     getRelicVault().createSchema();
>     getPropertiesStore().createSchema();
>     getEventRepository().createSchema();
> }
> ```
>
> `TreasuryLedger.createSchema()` checks `JdbcUtils.isTableExist(...)` for each table and runs `qb.sqlCreateTableFeatures()`, `...CustomProperties()` and `...Roles()` only when it is missing. Nothing in the stores calls it for you. In the repo, `createSchema()` is only called from the REST resources (`RelicVaultResource` and `PropertyStoreResource`, in the webapi module).
>
> **Fix:** call it explicitly after wiring the stores:
>
> ```kotlin
> @Bean
> fun getDragonRider(): DragonRider {
>     val source = MysqlDataSource().apply {
>         setURL(driverUrl); user = user; setPassword(password)
>     }
>     val dragonrider = DragonRider()
>     dragonrider.relicVault = TreasuryLedger().apply { setDataSource(source) }
>     dragonrider.propertiesStore = CustodyLedger().apply { setDataSource(source) }
>     dragonrider.eventRepository = AuditLedger(source)
>     dragonrider.createSchema()        // <-- creates the 5 tables if they don't exist
>     dragonrider.audit(true)
>     dragonrider.autoCreate(true)
>     return dragonrider
> }
> ```
>
> **Other notes:**
> - **Datasource:** your config reads the URL from `spring.dragon-rider.datasource.url` but the user and password from `spring.datasource.*`. Check that they point at the same database. In your snippet, `source.user = user` inside `apply` also refers to the field itself, so use `this.user` or rename the variables.
> - **Table names:** the defaults come from `JdbcQueryBuilder` (`tablePrefix = "DRAGONRIDER_"`, so `DRAGONRIDER_FEATURES`, `_ROLES`, `_CUSTOM_PROPERTIES`, `_PROPERTIES`, `_AUDIT`). They are plain, unquoted SQL, so MySQL accepts them. Lower-case table-name handling on MySQL is covered by `JdbcUtils.isTableExist`, which lower-cases names when the DB stores lower-case identifiers.
> - **Manual script:** the module also ships `schema-ddl.sql` in `dragon-rider-core`. It uses ANSI double-quoted identifiers (`"FEAT_UID"`), which MySQL rejects unless `ANSI_QUOTES` is set. The runtime path through `createSchema()` doesn't use that script, but don't run it by hand against MySQL.
> - **If it still fails:** look at the SQL in the `BadSqlGrammarException` message. It names the table or statement that failed, which shows whether it is a missing table, a wrong database, or a permissions problem (`CREATE` privilege).
>
> ---
>
> *Sources (grep):*
> - `DragonRider.java:298-305,398-405,434-441,774-784`
> - `TreasuryLedger.java:403-415`
> - `JdbcQueryBuilder.java:55,163-173`
> - `JdbcUtils.java:66-79`
> - `schema-ddl.sql:2-9`
> - `RelicVaultResource.java:143`
> - the `agents.md` files for `core/resources` and `willow-ledger`
>
> Not verified, since I only grepped these lines:
> - the `AuditLedger(source)` constructor, and whether its `createSchema()` runs the same checks
> - the full `CustodyLedger.createSchema()` logic
> - the actual exception text, which is only in the screenshot

---
