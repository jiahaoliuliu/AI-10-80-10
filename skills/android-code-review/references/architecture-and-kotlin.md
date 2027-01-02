# Architecture and Kotlin

Trace one changed user action from input to state, data boundary and rendered output. Compare the dependency direction and ownership with the closest maintained feature. Respect MVVM, MVI, Clean Architecture and project-specific designs. Identify a concrete consequence before proposing a different abstraction.

- Check module visibility and public API changes, including Java callers, consumers of defaults, nullability contracts and generated bindings. Watch for platform types, unsafe casts and non-null assertions reachable from optional inputs. Explain which value violates the assumption.
- For ViewModels identify the actual owner (screen, activity, navigation graph or shared parent). Trace initialization, new arguments and multiple simultaneous instances. Check whether stale state crosses accounts, destinations or instances.
- Follow who can mutate state. A read-only collection interface can still expose mutable backing data. Check snapshots, equality and in-place changes that hide UI updates. Review public setters, mutable flows, reducers and handling of one-time effects.
- Check whether rendering starts work or contains business decisions that bypass the state owner. Look for retained Activity, Fragment, view, binding or short-lived callback references in longer-lived objects.
- Inspect exception boundaries, lost causes and fallback values that turn failures into apparent success. Flag complexity when duplicated branches disagree or make a requirement untestable. Treat naming and preferred style as suggestions.

For a suspected stale state bug identify the previous owner, triggering transition, value observed and expected reset. Suggest a test with two distinct instances or inputs.
