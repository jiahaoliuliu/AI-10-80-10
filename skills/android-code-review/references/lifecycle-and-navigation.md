# Lifecycle and navigation

Draw the affected transition in words: origin, payload, owner, destination, exit and re-entry. Compare normal launch, warm delivery, back navigation and task restoration when relevant.

- Separate recomposition, Fragment view recreation, activity configuration change, process recreation and a fresh launch. Identify state held in a ViewModel, saved instance state, SavedStateHandle or durable storage. Verify restoration with absent or stale state and new arguments. Do not infer persistence from rotation.
- Check work restarted from initialization, repeated navigation effects, pending operations, background/foreground transitions and callbacks that arrive after teardown.
- Trace argument encoding and decoding across Intent extras, bundles, routes, generated helpers and saved back stacks. Compare absent, explicit null, invalid and conflicting values. Verify approved defaults and safe failure behavior.
- Consider previously sent notifications, widgets, existing deep links, older senders and independently released modules. Check both new and old formats, key precedence, task launch behavior, back-stack identity and duplicate destination delivery.
- Follow permission or authentication interruptions through denial, retry, return and cancellation. Verify the intended destination and arguments survive without skipping a required check.

For pending saves, ask for separate evidence of request counts and durable effects after restoration, including the case where the server succeeded but confirmation was lost.

For a changed payload, use a previously issued notification both with the app stopped and with another destination already open. Compare legacy-only and current-only keys, conflicting keys, missing and malformed inputs. After delivery, restore the task, verify the latest intended ID, press Back and check that restoring state did not dispatch the original link again.
