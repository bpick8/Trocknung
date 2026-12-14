import numpy as np


class MollierPhysics:
    """Thermodynamische Berechnungen für feuchte Luft (Mollier-h,x-Diagramm)."""

    def __init__(self, p_total: float = 101325.0):
        """
        :param p_total: Gesamtdruck in Pascal (Standard: 101325 Pa = 1013.25 mbar)
        """
        self.p_total = p_total
        self.cp_l = 1.006       # Spez. Wärmekapazität trockene Luft [kJ/(kg·K)]
        self.cp_d = 1.86        # Spez. Wärmekapazität Wasserdampf [kJ/(kg·K)]
        self.r0 = 2501.0        # Verdampfungsenthalpie bei 0 °C [kJ/kg]
        self.r_l = 287.058      # Spez. Gaskonstante trockene Luft [J/(kg·K)]
        self.r_d = 461.52       # Spez. Gaskonstante Wasserdampf [J/(kg·K)]
        self.m_ratio = 0.62198  # Verhältnis der Molmassen (M_Wasser / M_Luft)

    def saturation_pressure(self, t_celsius: np.ndarray | float) -> np.ndarray | float:
        """Sättigungsdampfdruck p_s in Pascal nach Magnus-Formel."""
        t = np.asarray(t_celsius)
        p_s = np.where(
            t >= 0,
            611.2 * np.exp((17.62 * t) / (243.12 + t)),
            611.2 * np.exp((22.46 * t) / (272.62 + t)),
        )
        return p_s

    def absolute_humidity(self, t_celsius: np.ndarray | float, rh: float) -> np.ndarray | float:
        """Berechnet die absolute Feuchte x [kg/kg] aus Temperatur und rel. Feuchte (0..1)."""
        p_s = self.saturation_pressure(t_celsius)
        p_d = rh * p_s
        # Verhindert Division durch Null nahe dem Siedepunkt
        p_d = np.minimum(p_d, self.p_total * 0.99)
        return self.m_ratio * (p_d / (self.p_total - p_d))

    def enthalpy(self, t_celsius: np.ndarray | float, x: np.ndarray | float) -> np.ndarray | float:
        """Berechnet die spezifische Enthalpie h [kJ/kg trockene Luft]."""
        return self.cp_l * t_celsius + x * (self.r0 + self.cp_d * t_celsius)

    def temperature_from_hx(self, h: np.ndarray | float, x: np.ndarray | float) -> np.ndarray | float:
        """Berechnet die Temperatur t [°C] aus Enthalpie h und absoluter Feuchte x."""
        return (h - self.r0 * x) / (self.cp_l + self.cp_d * x)

    def density(self, t_celsius: np.ndarray | float, x: np.ndarray | float) -> np.ndarray | float:
        """Berechnet die Dichte der feuchten Luft rho [kg/m³]."""
        t_kelvin = t_celsius + 273.15
        return (self.p_total / (self.r_l * t_kelvin)) * ((1.0 + x) / (1.0 + (x / self.m_ratio)))

    def to_plot_y(self, t_celsius: np.ndarray | float, x: np.ndarray | float) -> np.ndarray | float:
        """
        Schiefwinklige Transformation für die Y-Koordinate im Plot:
        Zieht die Verdampfungswärme (r0 * x) ab, sodass Isenthalpen (h = const.)
        von links oben nach rechts unten verlaufen.
        """
        h = self.enthalpy(t_celsius, x)
        return h - self.r0 * x
