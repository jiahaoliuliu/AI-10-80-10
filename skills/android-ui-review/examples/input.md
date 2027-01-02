# Favorites on Android

Extend UI-1 for B to H. On the same app variant and emulator profile with a narrow window and Favorites off, runtime captures show the product title now truncates. At H ProductRow renders a fixed-width Box and Spacer regardless of the flag. Only the inner IconButton is conditional. The existing Robolectric test checks the icon is absent. No traversal evidence exists.
