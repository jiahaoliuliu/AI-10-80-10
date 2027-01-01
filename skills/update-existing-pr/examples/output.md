# Simulated result

Updated the behavior and testing sections of [draft #12](https://example.invalid/team/reports/pulls/12). Verified fix/retry at def5678 against release/2 at fed4321. The author’s checklist and new note are intact. No commit, push or review action was needed. CI is queued for def5678.

## Verified body

```markdown
## Behavior

Retry up to twice after transient export timeouts. Permanent errors stop immediately.

## Testing

The retry-limit and permanent-error tests passed at def5678.

## Review note

- [x] Product confirmed the timeout policy.

Keep the final failure visible.
```
