# Suggested title

[TASK-17] Prevent duplicate report exports while a submission is pending

# Suggested body

## 🎯 Context

A second click during a slow submission could queue a duplicate export.

**General logic** — Each tab allows one pending submission. Once the service responds, the user can submit again, including after a rejection.

## 🛠️ What changed

The client ignores additional Export clicks until the first request finishes.

## 📸 Visual evidence

Before — two queued jobs. After — one queued job.

## ✅ Acceptance criteria

- [x] One job per pending submission in the same tab (duplicate-click integration test).
- [ ] Retry after rejection awaits the export-ui job.

## 🧠 Technical decisions

The client can suppress repeated clicks in one tab. It cannot prevent duplicate submissions from separate tabs.

### Sequence diagram

```mermaid
sequenceDiagram
    participant U as User
    participant C as Client
    participant S as Export service
    U->>C: Click Export
    C->>S: Submit export
    opt Another click while pending
        U->>C: Click Export again
        C->>C: Ignore click
    end
    alt Accepted
        S-->>C: Job queued
    else Rejected
        S-->>C: Submission rejected
        C-->>U: Enable retry
    end
```

## 🧪 Testing

### Automated tests

The duplicate-click integration test passed at `b741e25`. The retry-after-rejection case is deferred to `export-ui`.

### How to test

Delay the export response in a test environment and click Export twice. Expect a single job. Simulate a rejection on a new submission and check that Export becomes available again.

## 🚩 Feature toggles

The existing `reports_enabled` switch defaults to false. Enabling it exposes reports. Disabling it hides reports.

## ⚠️ Risks and rollback

Reverting the click guard restores the previous behavior. Hiding reports does not cancel queued exports.

---

**Private note for the author** — The comparison excludes unrelated local edits. Keep this note outside the PR.
