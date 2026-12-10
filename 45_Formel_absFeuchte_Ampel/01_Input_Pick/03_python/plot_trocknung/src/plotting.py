from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.dates as mdates
import matplotlib.pyplot as plt
from .calculations import S


def plot_S(
    df: pd.DataFrame | None = None,
    p: int | float = 4,
    output_path: str | Path | None = "plot_S.png",
) -> None:
    """Plottet S(rFi, delta) für 0 < rFi < 100 und 0 < delta < y_max und speichert optional als PNG."""
    y_max = 7.2
    rfi_vals = np.linspace(0.001, 99.999, 300)
    delta_vals = np.linspace(0.001, y_max - 0.001, 300)

    # X-Achse: RFI, Y-Achse: DELTA
    RFI, DELTA = np.meshgrid(rfi_vals, delta_vals)
    Z = np.clip(S(RFI, DELTA, p=p), 0, 1)

    fig, ax = plt.subplots(figsize=(11, 6))

    # Farbfläche & Höhenlinien (RFI als X, DELTA als Y)
    mesh = ax.pcolormesh(RFI, DELTA, Z, shading="auto", cmap="RdYlGn_r")
    #contours = ax.contour(RFI, DELTA, Z, levels=[0.45, 0.65], colors="black", linewidths=1.2, alpha=1)
    #ax.clabel(contours, inline=True, fontsize=8, fmt="%.2f")

    cbar = fig.colorbar(mesh, ax=ax)
    cbar.set_label(f"Ampelwert S (p={p})")

    main_contours = ax.contour(
        RFI, DELTA, Z,
        levels=[0.45, 0.65, 0.99],  # Grenzwerte für Ampelstatus
        colors=["green", "yellow", "red"],
        linewidths=2.0,
    )
    ax.clabel(main_contours, inline=True, fontsize=9, fmt="S = %.2f")

    # Falls Messdaten übergeben wurden, diese als Punkte im Plot markieren
    if df is not None and {"delta", "rFi", "Timestamp"}.issubset(df.columns):
        # Zeitstempel sicher in Datetime und dann in Matplotlib-Zahlen umwandeln
        timestamps = pd.to_datetime(df["Timestamp"])
        time_num = mdates.date2num(timestamps)

        scatter = ax.scatter(
            df["rFi"],
            df["delta"],
            c=time_num,
            #cmap="viridis_r",          # Kontrastreiche Farbskala (z. B. viridis, plasma, cool)
            cmap="Blues",
            edgecolor="black",       # Dunkler Rand hebt die Punkte gut vom Hintergrund ab
            linewidth=0.4,
            s=25,
            label="Messpunkte",
            zorder=5,
        )

        # Dünne Linie im Hintergrund zeichnen
        #ax.plot(df["rFi"], df["delta"], color="gray", linewidth=0.8, alpha=0.5, zorder=1)

        # Zweite Farbskala (Colorbar) für den Zeitverlauf hinzufügen
        cbar_time = fig.colorbar(scatter, ax=ax, pad=0.02)
        cbar_time.set_label("Zeitstempel")
        cbar_time.ax.yaxis.set_major_formatter(mdates.DateFormatter("%d.%m. %H:%M"))
        cbar_time.ax.yaxis.set_major_locator(mdates.AutoDateLocator())
        cbar_time.ax.invert_yaxis()  # Dreht die Achse um: älteste Zeit oben, neueste unten

        ax.legend(loc="upper right")

    ax.set_xlim(0, 100)
    ax.set_ylim(0, y_max)
    ax.set_xlabel("rFi (%)")
    ax.set_ylabel("delta (|aF(pF, pT) - aF(uF, uT)|)")
    ax.set_title(f"Verlauf von S(rFi, delta) mit p = {p}")

    plt.tight_layout()

    # Als hochauflösendes PNG speichern (zwingend VOR plt.show()!)
    if output_path is not None:
        out = Path(output_path)
        out.parent.mkdir(parents=True, exist_ok=True)  # Erstellt Zielordner, falls nicht vorhanden
        fig.savefig(out, dpi=300, bbox_inches="tight")

    plt.show()
    plt.close(fig)
