package sample.fixture;

import org.junit.Test;
import org.junit.runner.RunWith;
import org.junit.runners.Parameterized;

import static org.junit.Assert.assertEquals;

@RunWith(Parameterized.class)
public class ShippingTest {
    @Parameterized.Parameters(name = "subtotal {0} yields fee {1}")
    public static Object[][] boundaries() {
        return new Object[][] {{99, 5}, {100, 0}, {101, 0}};
    }

    private final int subtotal;
    private final int expected;

    public ShippingTest(int subtotal, int expected) {
        this.subtotal = subtotal;
        this.expected = expected;
    }

    static class Calculator {
        int fee(int amount) {
            return amount >= 100 ? 0 : 5;
        }
    }

    @Test
    public void chargesBelowThreshold() {
        // Arrange
        Calculator calculator = new Calculator();

        // Act
        int fee = calculator.fee(subtotal);

        // Assert
        assertEquals(expected, fee);
    }
}
