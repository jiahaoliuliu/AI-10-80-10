# Favorites through recreation

Review B to H. Requirement R2 says rotating while a save is pending must preserve the pending indicator and send only one request. In the app debug variant at H the Robolectric UI test FavoritesScreenTest.rotate holds a response, taps Save, recreates the activity and verifies the visible pending indicator. It releases the response without inspecting the request log. The server fixture records every request. The matching JVM report shows the case passed. No other request-count coverage was found.
