package demo;

/**
 * Converts temperatures between Celsius and Fahrenheit.
 */
public final class TemperatureConverter {
    private static final double FAHRENHEIT_OFFSET = 32.0;
    private static final double FAHRENHEIT_RATIO = 9.0 / 5.0;

    private TemperatureConverter() {
        // Static utility class: not meant to be instantiated.
    }

    public static double celsiusToFahrenheit(double celsius) {
        return celsius * FAHRENHEIT_RATIO + FAHRENHEIT_OFFSET;
    }

    public static double fahrenheitToCelsius(double fahrenheit) {
        return (fahrenheit - FAHRENHEIT_OFFSET) / FAHRENHEIT_RATIO;
    }
}
