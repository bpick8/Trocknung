from src import (
    plot_abs_humidity_density,
    plot_abs_humidity_pressure,
    plot_comparison,
)


def main() -> None:
    print("Starte Generierung aller 3 Einzelplots...")
    plot_abs_humidity_density(output_path="../../04_latex/plots/V_konstante_dichte.png")
    plot_abs_humidity_pressure(output_path="../../04_latex/plots/V_druckabhaengige_formel_101325.png", p=101325.0)
    plot_abs_humidity_pressure(output_path="../../04_latex/plots/V_druckabhaengige_formel_80325.png", p=80325.0)
    plot_comparison(output_path="../../04_latex/plots/V_vergleich_101325.png", p=101325.0)
    plot_comparison(output_path="../../04_latex/plots/V_vergleich_80325.png", p=80325.0)
    print("Fertig!")


if __name__ == "__main__":
    main()
