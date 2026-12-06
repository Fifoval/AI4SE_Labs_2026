# runeward (core flipping)
Aspect-based feature flipping on Spring beans.
- `Flip`: annotation marking a method/class to be flipped by feature.
- `FeatureAdvisor`: AOP `MethodInterceptor` choosing the implementation based on feature state.
- `FeatureAutoProxy`: `AbstractAutoProxyCreator` that proxies `@Flip` beans.
- `ContextLocation`: enum for where the context is read from.
