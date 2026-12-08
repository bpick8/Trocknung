import numpy as np


def aF(rF: float | np.ndarray, T: float | np.ndarray) -> float | np.ndarray:
    """Berechnet die absolute Feuchte aF aus relativer Feuchte rF (%) und Temperatur T (°C)."""
    exponent = (17.62 * T) / (243.12 + T)
    dampfdruck = (rF / 100.0) * (6.112 * np.power(2.7182881, exponent) * 100.0)
    return ((dampfdruck / 461.5 / (T + 273.0)) * 1000.0) / 1.2


def S(
    rFi: float | np.ndarray,
    delta: float | np.ndarray,
    p: int | float = 4,
) -> float | np.ndarray:
    """Berechnet den Ampel-Kennwert S."""
    return np.power(np.power(rFi / 100.0, p) + np.power(delta, p), 1.0 / p)
