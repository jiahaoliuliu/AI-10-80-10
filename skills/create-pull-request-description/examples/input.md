# Example request

Draft a title and description for TASK-17 against release/2. Keep the approved comparison. No repository template applies. Mermaid is supported.

The verified diff at b741e25 fixes duplicate report exports. Before, clicking Export twice while the first submission was pending created two jobs. The client now ignores subsequent clicks until the export service accepts or rejects the submission. A rejection re-enables Export. The change only affects the current tab. Cross-tab coordination is excluded. The existing reports_enabled switch defaults to false and controls access to reports.

The approved comparison reads “Before — two queued jobs. After — one queued job.” Acceptance criteria are one job per pending submission and retry after rejection. The duplicate-click integration test passed at b741e25. The retry-after-rejection case awaits the export-ui job. There are unrelated local edits.
