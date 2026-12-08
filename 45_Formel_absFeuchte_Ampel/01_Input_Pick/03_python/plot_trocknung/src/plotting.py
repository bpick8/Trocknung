import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from .calculations import S


def plot_S(df: pd.DataFrame | None = None, p: int | float = 4) -> None:
    """Plottet S(rFi, delta) für 0 < delta < 4 und 0 < rFi < 100."""
    delta_vals = np.linspace(0.001, 3.999, 300)
    rfi_vals = np.linspace(0.001, 99.999, 300)

    DELTA, RFI = np.meshgrid(delta_vals, rfi_vals)
    Z = S(RFI, DELTA, p=p)

    fig, ax = plt.subplots(figsize=(9, 6))

    # Farbfläche & Höhenlinien
    mesh = ax.pcolormesh(DELTA, RFI, Z, shading="auto", cmap="RdYlGn_r")
    contours = ax.contour(DELTA, RFI, Z, levels=10, colors="black", linewidths=0.7, alpha=0.6)
    ax.clabel(contours, inline=True, fontsize=8, fmt="%.2f")

    cbar = fig.colorbar(mesh, ax=ax)
    cbar.set_label(f"Ampelwert S (p={p})")

    # Falls Messdaten übergeben wurden, diese als Punkte im Plot markieren
    if df is not None and {"delta", "rFi"}.issubset(df.columns):
        ax.scatter(
            df["delta"],
            df["rFi"],
            color="blue",
            edgecolor="white",
            s=35,
            label="Messwerte (MP1_tiny.csv)",
            zorder=5,
        )
        ax.legend(loc="upper right")

    ax.set_xlim(0, 4)
    ax.set_ylim(0, 100)
    ax.set_xlabel("delta (|aF(pF, pT) - aF(uF, uT)|)")
    ax.set_ylabel("rFi (%)")
    ax.set_title(f"Verlauf von S(rFi, delta) mit p = {p}")

    plt.tight_layout()
    plt.show()
