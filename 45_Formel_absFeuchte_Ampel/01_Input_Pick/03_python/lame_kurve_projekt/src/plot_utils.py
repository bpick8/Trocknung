import os
import numpy as np
import matplotlib as mpl
import matplotlib.pyplot as plt

def save_latex_plot(
    x, y, a, b, p, 
    isoline_levels=(0.45, 0.65),
    output_dir="",
    filename="lame_kurve"
):
    """Erstellt einen Plot ohne Titel/Legende und speichert ihn als .pgf für LaTeX."""
    os.makedirs(output_dir, exist_ok=True)
    
    # PGF-Backend für native LaTeX-Kompatibilität konfigurieren
    plt.rcParams.update({
        "pgf.texsystem": "pdflatex",
        "font.family": "serif",
        "text.usetex": True,
        "pgf.rcfonts": False
    })
 
    fig, ax = plt.subplots(figsize=(6.0, 3.8))

    # 1. Gitter für die Heatmap im 1. Quadranten erstellen
    grid_res = 400
    X, Y = np.meshgrid(
        np.linspace(0, a, grid_res),
        np.linspace(0, b, grid_res)
    )

    # Normalisierter Wert (0 im Ursprung, 1 auf der Lamé-Kurve)
    Z = ((X / a)**p + (Y / b)**p)**(1 / p)
    Z_masked = np.ma.masked_where(Z > 1.0, Z)

    # 2. Heatmap zeichnen
    levels = np.linspace(0, 1, 100)   
    heatmap = ax.contourf(
        X, Y, Z_masked,
        levels=levels,
        cmap="RdYlGn_r",
        vmin=0,
        vmax=1,
        rasterized=True  # Verhindert riesige .pgf-Dateien & TeX-Speicherfehler
    )

    # 3. Gestrichelte Isolinien einzeichnen und beschriften
    contours = ax.contour(
        X, Y, Z_masked,
        levels=isoline_levels,
        colors="black",
        linestyles="--",
        linewidths=1.0,
        alpha=0.8
    )
    ax.clabel(contours, inline=True, fontsize=8, fmt="%.2f")

    # Farbskala hinzufügen
    cbar = fig.colorbar(heatmap, ax=ax, ticks=[0, *isoline_levels, 1])
    cbar.set_label(r"Relativer Wert $z(x,y)$")

    # 4. Lamé-Kurve selbst einzeichnen (ohne Legende / Kasten)
    ax.plot(x, y, color="darkred", linewidth=2)
    
    # Feste Achsenlimits setzen
    ax.set_xlim(0, 110)
    ax.set_ylim(0, 5)
    
    ax.set_xlabel(r"$x$")
    ax.set_ylabel(r"$y$")
    ax.grid(True, linestyle=":", alpha=0.4, color="black")
    
    plt.tight_layout()
    
    # Als .pgf für LaTeX speichern
    print(f"Speichere Grafik als .pgf unter: {output_dir}/{filename}.pgf")


    pgf_path = os.path.join(output_dir, f"{filename}.pgf")
    fig.savefig(pgf_path, format="pgf", bbox_inches="tight")
    plt.close(fig)
    
    return pgf_path
