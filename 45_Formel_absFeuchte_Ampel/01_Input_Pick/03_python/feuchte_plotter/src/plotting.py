from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
from .physics import abs_humidity_density, abs_humidity_pressure


def _prepare_output(output_path: str | Path) -> Path:
    out_file = Path(output_path)
    out_file.parent.mkdir(parents=True, exist_ok=True)
    return out_file


def plot_abs_humidity_density(output_path: str | Path = "plots/1_konstante_dichte.png") -> None:
    """
    Plot 1: Absolute Feuchte über konstante Luftdichte.
    """
    theta = np.linspace(-10, 40, 500)
    rf_levels = [20, 40, 60, 80, 100]
    out_file = _prepare_output(output_path)

    fig, ax = plt.subplots(figsize=(9, 6))
    colors = plt.cm.viridis(np.linspace(0.15, 0.9, len(rf_levels)))

    for rf, color in zip(rf_levels, colors):
        af = abs_humidity_density(rf, theta)
        ax.plot(theta, af, label=f"rF = {rf} %", color=color, linewidth=2.2)

    ax.set_title(
        r"1) Absolute Feuchte $aF(rF, \vartheta)$ – Konstante Dichte ($\rho = 1{,}204\,\mathrm{kg/m^3}$)",
        fontsize=12,
        fontweight="bold",
        pad=12,
    )
    ax.set_xlabel(r"Temperatur $\vartheta$ [°C]", fontsize=11)
    ax.set_ylabel(r"Absolute Feuchte $aF$ [g/kg]", fontsize=11)
    ax.set_xlim(-10, 40)
    ax.set_ylim(bottom=0)
    ax.grid(True, linestyle="--", alpha=0.6)
    ax.legend(loc="upper left", title="Relative Feuchte")

    plt.tight_layout()
    plt.savefig(out_file, dpi=300)
    plt.close(fig)
    print(f"Plot 1 gespeichert unter: {out_file.resolve()}")


def plot_abs_humidity_pressure(
    output_path: str | Path = "plots/2_druckabhaengige_formel.png",
    p: float = 101325.0,
) -> None:
    """
    Plot 2: Druckabhängige Formel für die absolute Feuchte.
    """
    theta = np.linspace(-10, 40, 500)
    rf_levels = [20, 40, 60, 80, 100]
    out_file = _prepare_output(output_path)

    fig, ax = plt.subplots(figsize=(9, 6))
    colors = plt.cm.plasma(np.linspace(0.1, 0.85, len(rf_levels)))

    for rf, color in zip(rf_levels, colors):
        af = abs_humidity_pressure(rf, theta, p=p)
        ax.plot(theta, af, label=f"rF = {rf} %", color=color, linewidth=2.2)

    p_hpa = p / 100.0
    ax.set_title(
        rf"2) Absolute Feuchte $aF(\vartheta, rF, p)$ – Druckabhängige Formel ($p = {p_hpa:.2f}\,\mathrm{{hPa}}$)",
        fontsize=12,
        fontweight="bold",
        pad=12,
    )
    ax.set_xlabel(r"Temperatur $\vartheta$ [°C]", fontsize=11)
    ax.set_ylabel(r"Absolute Feuchte $aF$ [g/kg]", fontsize=11)
    ax.set_xlim(-10, 40)
    ax.set_ylim(bottom=0)
    ax.grid(True, linestyle="--", alpha=0.6)
    ax.legend(loc="upper left", title="Relative Feuchte")

    plt.tight_layout()
    plt.savefig(out_file, dpi=300)
    plt.close(fig)
    print(f"Plot 2 gespeichert unter: {out_file.resolve()}")


def plot_comparison(
    output_path: str | Path = "plots/3_vergleich.png",
    p: float = 101325.0,
) -> None:
    """
    Plot 3: Direkter Kurvenvergleich (oben) und absolute Abweichung Delta aF (unten).
    """
    theta = np.linspace(-10, 40, 500)
    rf_levels = [20, 50, 80, 100]
    out_file = _prepare_output(output_path)

    fig, (ax_top, ax_bot) = plt.subplots(
        2, 1, figsize=(10, 8), sharex=True, gridspec_kw={"height_ratios": [2, 1]}
    )
    colors = plt.cm.tab10(np.linspace(0, 0.4, len(rf_levels)))

    for rf, color in zip(rf_levels, colors):
        af_dens = abs_humidity_density(rf, theta)
        af_pres = abs_humidity_pressure(rf, theta, p=p)
        diff = af_pres - af_dens

        # Oben: Direkter Vergleich (durchgezogen = druckabhängig, gestrichelt = konstante Dichte)
        ax_top.plot(theta, af_pres, color=color, linewidth=2.2, label=f"rF = {rf} % (Druck)")
        ax_top.plot(theta, af_dens, color=color, linewidth=1.8, linestyle="--")

        # Unten: Differenz (Druckformel minus Dichte-Näherung)
        ax_bot.plot(theta, diff, color=color, linewidth=2.0, label=f"rF = {rf} %")

    # Dummy-Eintrag für Linienstil-Erklärung in der Legende
    ax_top.plot([], [], color="black", linewidth=2.2, linestyle="-", label="Druckabhängige Formel")
    ax_top.plot([], [], color="black", linewidth=1.8, linestyle="--", label="Konstante Dichte")

    ax_top.set_title(
        r"3) Vergleich beider Formeln für $aF$ ($p = 1013{,}25\,\mathrm{hPa}$, $\rho = 1{,}204\,\mathrm{kg/m^3}$)",
        fontsize=12,
        fontweight="bold",
        pad=12,
    )
    ax_top.set_ylabel(r"Absolute Feuchte $aF$ [g/kg]", fontsize=11)
    ax_top.set_ylim(bottom=0)
    ax_top.grid(True, linestyle="--", alpha=0.6)
    ax_top.legend(loc="upper left", ncol=2, fontsize=9)

    # Unterer Subplot (Abweichung)
    ax_bot.axhline(0, color="gray", linewidth=1)
    ax_bot.set_title(r"Abweichung $\Delta aF = aF_{\mathrm{Druck}} - aF_{\mathrm{Dichte}}$", fontsize=11)
    ax_bot.set_xlabel(r"Temperatur $\vartheta$ [°C]", fontsize=11)
    ax_bot.set_ylabel(r"$\Delta aF$ [g/kg]", fontsize=11)
    ax_bot.set_xlim(-10, 40)
    ax_bot.grid(True, linestyle="--", alpha=0.6)
    ax_bot.legend(loc="upper left", ncol=2, fontsize=9)

    plt.tight_layout()
    plt.savefig(out_file, dpi=300)
    plt.close(fig)
    print(f"Plot 3 (Vergleich) gespeichert unter: {out_file.resolve()}")
