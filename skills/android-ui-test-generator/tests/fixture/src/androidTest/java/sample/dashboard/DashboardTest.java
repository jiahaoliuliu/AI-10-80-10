package sample.dashboard;

import android.content.Intent;
import androidx.test.core.app.ActivityScenario;
import androidx.test.core.app.ApplicationProvider;
import androidx.test.ext.junit.runners.AndroidJUnit4;
import org.junit.Test;
import org.junit.runner.RunWith;

import static androidx.test.espresso.Espresso.onView;
import static androidx.test.espresso.action.ViewActions.click;
import static androidx.test.espresso.assertion.ViewAssertions.doesNotExist;
import static androidx.test.espresso.assertion.ViewAssertions.matches;
import static androidx.test.espresso.matcher.ViewMatchers.isDisplayed;
import static androidx.test.espresso.matcher.ViewMatchers.withText;

@RunWith(AndroidJUnit4.class)
public class DashboardTest {
    private Intent dashboard() {
        return new Intent(ApplicationProvider.getApplicationContext(), Dashboard.class);
    }

    @Test public void standardAccountExcludesPremiumExport() {
        // Arrange
        Intent input = dashboard().putExtra("premium", false);
        try (ActivityScenario<Dashboard> screen = ActivityScenario.launch(input)) {
            // Act
            onView(withText("Open menu")).perform(click());

            // Assert
            onView(withText("Standard access")).check(matches(isDisplayed()));
            onView(withText("Premium export")).check(doesNotExist());
        }
    }

    @Test public void premiumAccountShowsExport() {
        // Arrange
        Intent input = dashboard().putExtra("premium", true);
        try (ActivityScenario<Dashboard> screen = ActivityScenario.launch(input)) {
            // Act
            onView(withText("Open menu")).perform(click());

            // Assert
            onView(withText("Premium export")).check(matches(isDisplayed()));
        }
    }

    @Test public void missingConfigurationDefaultsToStandard() {
        // Arrange
        try (ActivityScenario<Dashboard> screen = ActivityScenario.launch(dashboard())) {
            // Act
            onView(withText("Open menu")).perform(click());

            // Assert
            onView(withText("Standard access")).check(matches(isDisplayed()));
            onView(withText("Premium export")).check(doesNotExist());
        }
    }
}
