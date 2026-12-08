import numpy as np
from scipy.integrate import quad

def generate_lame_points(a: float, b: float, p: float, num_points: int = 1000):
    """Generiert x- und y-Koordinaten der Superellipse nur für den 1. Quadranten."""
    t = np.linspace(0, np.pi / 2, num_points)
    x = a * (np.cos(t) ** (2 / p))
    y = b * (np.sin(t) ** (2 / p))
    return x, y
