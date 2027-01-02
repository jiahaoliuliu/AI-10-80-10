# Runtime and report evidence

Match the exact commit or merge parents to the production build, test artifact, module, flavor, build type, source set, runner, test parameters, filters, shards and results. Check custom task wiring. A build-only task, cached artifact without provenance, skipped shard or green aggregate cannot prove a particular test ran.

Classify by assertion. A Robolectric screen interaction is UI evidence on a simulated runtime. A database round trip under that runner is integration evidence. An instrumented pure calculation remains a logic check. Describe the runtime separately. Do not require repeated device execution when existing proof satisfies the actual obligation.

Check supplied JaCoCo, Kover or other reports for instrumentation scope, matching source and class versions, variant exclusions, generated code, merged overlap and changed lines. Compare line, branch and function measures against applicable repository rules. Inspect synthetic or compiler-generated branches before inferring a missing user behavior. Never manufacture a threshold.

Retain failed attempts, quarantines and missing cases. Distinguish an explicit skip from a pending job, confirmed zero selection from an unavailable report, and environment failure from an assertion failure. Check whether a CI task actually includes deferred local cases. An instrumentation job alone cannot establish that a local JVM suite ran.
