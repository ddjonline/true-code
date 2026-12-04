package demo;

import static org.junit.jupiter.api.Assertions.assertEquals;

import org.junit.jupiter.api.Test;

class TemperatureConverterTest {
    @Test
    void celsiusToFahrenheit_freezingPoint() {
        assertEquals(32.0, TemperatureConverter.celsiusToFahrenheit(0.0), 0.0001);
    }

    @Test
    void celsiusToFahrenheit_boilingPoint() {
        assertEquals(212.0, TemperatureConverter.celsiusToFahrenheit(100.0), 0.0001);
    }

    @Test
    void fahrenheitToCelsius_freezingPoint() {
        assertEquals(0.0, TemperatureConverter.fahrenheitToCelsius(32.0), 0.0001);
    }

    @Test
    void conversions_roundTrip() {
        assertEquals(37.0, TemperatureConverter.fahrenheitToCelsius(
                TemperatureConverter.celsiusToFahrenheit(37.0)), 0.0001);
    }
}
