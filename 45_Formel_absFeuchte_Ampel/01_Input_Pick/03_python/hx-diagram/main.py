from src import MollierPhysics, MollierPlotter


def main():
    # Gesamtdruck in Pascal (101325 Pa = Normaldruck; z.B. 85000 Pa für Unterdruck)
    pressure_pa = 101325.0

    # Physik-Modell und Plotter initialisieren
    physics = MollierPhysics(p_total=pressure_pa)
    plotter = MollierPlotter(
        physics=physics,
        x_max=0.030,  # Bis 0.030 kg/kg (30 g/kg)
        t_min=-20.0,  # Minimale Temperatur in °C
        t_max=70.0    # Maximale Temperatur in °C
    )

    # Diagramm als Vektor-PDF (ideal für LaTeX!) speichern und anzeigen
    plotter.plot(output_file="../../04_latex/plots/mollier_hx_diagramm.pdf", show=True)


if __name__ == "__main__":
    main()
