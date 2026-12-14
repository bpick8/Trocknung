import numpy as np


def partial_pressure(rf: float | np.ndarray, theta: float | np.ndarray) -> float | np.ndarray:
    """
    Berechnet den Wasserdampfpartialdruck e(rF, theta) in Pa (bzw. J/m^3)
    nach der Magnus-Formel.
    """
    return (rf / 100.0) * 611.2 * np.exp((17.62 * theta) / (theta + 243.12))


def abs_humidity_density(rf: float | np.ndarray, theta: float | np.ndarray) -> float | np.ndarray:
    """
    1. Formel: Absolute Feuchte aF(rF, theta) in g/kg unter Verwendung
    einer konstanten Luftdichte (1.204 kg/m^3).
    """
    e = partial_pressure(rf, theta)
    r_v = 461.52      # Spezifische Gaskonstante Wasserdampf in J/(kg*K)
    rho_air = 1.204   # Referenzdichte trockener Luft in kg/m^3

    return (e / (r_v * (theta + 273.15))) * (1000.0 / rho_air)


def abs_humidity_pressure(
    rf: float | np.ndarray,
    theta: float | np.ndarray,
    p: float = 101325.0,
) -> float | np.ndarray:
    """
    2. Formel: Druckabhängige absolute Feuchte (Mischungsverhältnis) aF(theta, rF, p) in g/kg.
    """
    e = partial_pressure(rf, theta)
    return 622.0 * (e / (p - e))
