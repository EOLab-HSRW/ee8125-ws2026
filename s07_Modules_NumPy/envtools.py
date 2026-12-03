"""envtools – small helper functions from session 5, as a module.

Use it in a notebook in the same folder with
    import envtools
    envtools.dew_point_c(20, 60)
"""
import math

A_MAGNUS = 17.62
B_MAGNUS = 243.12  # °C


def c_to_f(temp_c):
    """Convert °C to °F."""
    return temp_c * 9 / 5 + 32


def dew_point_c(temp_c, rh_pct):
    """Dew point (°C) from temperature (°C) and relative humidity (%), Magnus formula."""
    gamma = math.log(rh_pct / 100) + A_MAGNUS * temp_c / (B_MAGNUS + temp_c)
    return B_MAGNUS * gamma / (A_MAGNUS - gamma)


def classify_pm25(value):
    """EU air quality class of a PM2.5 daily mean (µg/m³)."""
    for limit, label in [(10, "good"), (20, "fair"), (25, "moderate"), (50, "poor")]:
        if value <= limit:
            return label
    return "very poor"
