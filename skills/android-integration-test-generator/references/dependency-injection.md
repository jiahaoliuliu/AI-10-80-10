# Dependency graphs

Discover the existing Hilt, Dagger, Koin or custom test entry point, test application, runner and scope owners. Resolve through the real graph. Override only external edges with existing test mechanisms. Constructing the object directly bypasses graph wiring.

For incorrect bindings, resolve a qualified dependency through its consumer and observe the expected effect. For scope lifetime, compare resolutions within one owner and across recreated owners according to the contract. Keep configuration changes and process restart distinct. Close test scopes, dispose graphs and restore overrides on every exit. Serialize cases that must share a global container.
