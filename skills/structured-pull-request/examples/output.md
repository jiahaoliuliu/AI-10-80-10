# Prepared locally

Suggested title — [TASK-42] Keep a pending favorite visible when the screen reopens

No remote changes or live CI checks. The proposed body follows.

---

## 🎯 Context

When a slow save appeared to disappear, people could tap again and send a duplicate request. They need to know their first tap registered.

**General logic** — Each item can have one save in progress. A reopened screen follows that save. A successful response confirms the favorite. A rejection leaves the earlier list intact.

## 🛠️ What changed

- Keep the pending state visible when the screen reopens.
- Ignore repeated taps for the same item until the save finishes.

## 📸 Visual evidence

Before and after — pending indicator on screen reopen.

## ✅ Acceptance criteria

- [x] Repeated taps trigger one request per item (duplicate tap test).
- [x] The new screen shows the in-flight save (reopen test).
- [x] Rejection preserves existing favorites (repository test).

## 🧠 Technical decisions

The save coordinator outlives the screen, so it can retain the operation without starting a second one. It now needs to clear pending state on both success and failure. Offline sync stays out of scope.

### Sequence diagram

```mermaid
sequenceDiagram
    participant UI as Screen
    participant C as Save coordinator
    participant S as Service
    UI->>C: Save item A
    C->>S: Send one request
    UI->>C: Reopen and observe A
    C-->>UI: Saving
    opt Another tap while pending
        UI->>C: Save A again
        C-->>UI: Still saving
    end
    alt Accepted
        S-->>C: Success
        C-->>UI: Saved
    else Rejected
        S-->>C: Failure
        C-->>UI: Keep existing favorites and offer retry
    end
```

## 🧪 Testing

### Automated tests

Local suite passed on `abc1234`, including duplicate taps, reopening and rejection. The narrow-screen case awaits the draft CI job.

### Manual validation

Spoken feedback still needs a listener’s assessment (advisory).

### How to test

Enable Favorites with a synthetic account. Hold the save response, tap once and reopen the screen. Check that progress remains visible. Tap again, release the response and confirm a single save.

## 🚩 Feature toggles

`favorites_enabled` defaults to false. Enabling it exposes Favorites. Disabling it hides the feature.

## ⚠️ Risks and rollback

A stale pending entry could block retries. Disable Favorites to stop new interactions. This leaves saved data intact. Revert the change to restore the previous handling.

## 🔍 Review focus

Check per-item isolation, cleanup after rejection and whether reopening can inadvertently start another save.
