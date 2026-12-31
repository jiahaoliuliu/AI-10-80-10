package sample.dashboard;

import android.content.Intent;
import androidx.test.core.app.ActivityScenario;
import androidx.test.core.app.ApplicationProvider;
import androidx.test.ext.junit.runners.AndroidJUnit4;
import org.junit.Test;
import org.junit.runner.RunWith;
import org.robolectric.annotation.Config;

import static androidx.test.espresso.Espresso.onView;
import static androidx.test.espresso.action.ViewActions.click;
import static androidx.test.espresso.assertion.ViewAssertions.matches;
import static androidx.test.espresso.matcher.ViewMatchers.isDisplayed;
import static androidx.test.espresso.matcher.ViewMatchers.withText;

@RunWith(AndroidJUnit4.class)
@Config(sdk = 31, qualifiers = "en")
public class DashboardRecreationTest {
    @Test public void premiumAccessSurvivesRecreation() {
        // Arrange
        Intent input = new Intent(ApplicationProvider.getApplicationContext(), Dashboard.class)
                .putExtra("premium", true);
        try (ActivityScenario<Dashboard> screen = ActivityScenario.launch(input)) {
            // Act
            screen.recreate();
            onView(withText("Open menu")).perform(click());

            // Assert
            onView(withText("Premium export")).check(matches(isDisplayed()));
        }
    }
}
