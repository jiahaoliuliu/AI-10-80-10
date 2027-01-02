# Dependencies and build

Start with affected consumers, source sets, build types and product flavors. Compare the target branch with the candidate using existing configuration, resolved reports and packaged evidence. Never execute Gradle or modify baselines from this skill.

- Identify Hilt, Dagger, Koin or manual wiring. Trace binding selection, qualifiers, factories, initialization order, graph cycles and replacement bindings in tests. Check whether a singleton retains a short-lived dependency or shares state across users. Verify production wiring independently of test doubles.
- Inspect new libraries, version catalogs, plugin and toolchain compatibility, duplicate or transitive dependencies, dependency direction, exported versus internal APIs and generated sources. Flag changed build work with a concrete cause. Request comparable build measurements before quantifying cost.
- Check API guards and fallback behavior against minimum and target SDK. Inspect resource qualifiers, manifest merges, permissions and variant overrides. Verify that debug-only configuration is absent from relevant release paths.
- For reflection, serialization, generated registrations or resource lookups check R8 and resource shrinking, keep rules and the packaged release path. A passing debug build does not verify a minified release.
- Discover existing Android Lint, Detekt and ktlint tasks or equivalents. Compare reports for the same module and variant. Inspect baseline additions, excluded paths, lowered severity and new suppressions. Check justification and scope. Report absent mandatory evidence separately from a confirmed violation. Never suggest hiding a failure to obtain green CI.
