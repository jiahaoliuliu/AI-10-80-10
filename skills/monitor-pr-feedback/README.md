# Monitor PR feedback

Ask “What changed on PR 42?” for a private snapshot or “Watch PR 42 for feedback” for an adaptive watch. No companion skill is required. The monitor reports what reviewers said and what changed. The Step 9 coordinator handles technical analysis, decisions and final verification.

A watch requires authenticated reads, persistent scheduling and private notification delivery. Otherwise you receive a snapshot or a checklist of missing information. By default, monitoring ends within seven days. Routine checks run every five minutes during activity, every 30 minutes while waiting and hourly outside known working hours. Available events prompt immediate checks. You can override timing or cancel early.

See the [instructions](SKILL.md), [watch policy](watch.md), [Favorites example](examples/favorites.md) and [behavioral scenarios](tests/scenarios.md).

The monitor reports conflict evidence to the coordinator. Only the authorized resolution owner can rebase.
