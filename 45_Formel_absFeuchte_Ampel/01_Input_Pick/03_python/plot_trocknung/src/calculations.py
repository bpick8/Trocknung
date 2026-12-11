import numpy as np


def aF(rF: float | np.ndarray, T: float | np.ndarray) -> float | np.ndarray:
    """Berechnet die absolute Feuchte aF aus relativer Feuchte rF (%) und Temperatur T (°C)."""

    calcValue = ((((rF / 100) * (6.112 * np.power(2.7182881, (17.62 * T) / (243.12 + T)) * 100.0)) / 461.5 / (T + 273)) * 1000) / 1.2
    print(f"calcValue = {calcValue}")

    return calcValue


def aF_tmp(rF: float | np.ndarray | pd.Series, T: float | np.ndarray | pd.Series) -> float | np.ndarray | pd.Series:
    """Berechnet die absolute Feuchte aF (in g/m³) aus rF (%) und Temperatur T (°C)."""
    
    # Sättigungsdampfdruck in hPa (Magnus-Formel)
    e_s = 6.112 * np.exp((17.62 * T) / (243.12 + T))
    
    # Aktueller Dampfdruck in hPa
    e = (rF / 100.0) * e_s
    
    # Absolute Feuchte in g/m³ (e * 100 wandelt hPa in Pa um, * 1000 wandelt kg in g um)
    calc_value = (e * 100.0 * 1000.0) / (461.5 * (T + 273.15))
    
    # Falls du g/kg (spezifische Feuchte / Mischungsverhältnis) willst, hier noch "/ 1.2" anfügen
    return calc_value


def S(
    rFi: float | np.ndarray | pd.Series,
    delta: float | np.ndarray | pd.Series,
    p: int | float = 4,
) -> float | np.ndarray| pd.Series:
    """Berechnet den Ampel-Kennwert S."""
    return np.power( 
        np.power(rFi / 100.0, p) + np.power(delta / 6, p), 
        1.0 / p
        ) 
