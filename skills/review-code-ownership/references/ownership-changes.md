# Evaluate the change

Build an inventory with exact repository-relative path, status and original path where available. Preserve case, spaces and special characters. Treat paths as data. Include source, tests, resources, docs, build configuration, migrations, schemas, generated output and the ownership policy itself. Record exempt paths with the governing rule.

For each applicable path compare target rules against the proposed path and projected rules against its integrated destination. Use a verified integration tree when available. Otherwise model target plus the proposed delta and state any uncertainty, especially after divergence or conflicts. The source branch alone may omit target changes.

- **Added** — evaluate the new path under both policies. Identify fallback coverage and any demand for a dedicated owner.
- **Modified** — separate existing gaps from responsibility changed by this patch.
- **Renamed or moved** — compare old-path ownership, current routing for the destination and projected destination ownership. Flag silent transfers even when content is identical. If move detection is uncertain retain both path records.
- **Deleted** — retain the former assignment for review. Mark the destination absent. Inspect obsolete exact matches, empty sections, reserved future paths and remaining peers before suggesting removal.
- **Policy changed** — review additions, deletions, source precedence, altered defaults, changed exclusions and self-protection. Expand the affected set beyond the PR inventory.

Identify inherited changes in stacked work separately while preserving the full target comparison. Retain related implementation and test paths as distinct records even if grouped under one cause.
