# Example review request

Review the draft comparison B to C for Favorites. The change touches a shared queue and an Android Compose screen. The project requires one request during rotation, one persisted save after process restoration and no saves when the Boolean toggle is off. TalkBack feedback is advisory.

- On C, a debug Robolectric UI test rotates the screen while the response is held. It sees “Saving…” and the test server records one request.
- In the same comparison, FavoritesRoute.kt:42 calls enqueueSave directly for a notification. A trace using synthetic data confirms an enqueue with the toggle disabled. The ordinary button respects the toggle. Disabled behavior must prevent enqueue.
- A screenshot shows the filled heart. No speech recording, restored-process trace or database results are available.

What needs attention before my internal sign-off?
