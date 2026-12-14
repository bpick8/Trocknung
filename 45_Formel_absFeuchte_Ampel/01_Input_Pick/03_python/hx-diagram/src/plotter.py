import numpy as np
import matplotlib.pyplot as plt
from .thermodynamics import MollierPhysics


class MollierPlotter:
    """Erstellt und formatiert das Mollier-h,x-Diagramm."""

    def __init__(self, physics: MollierPhysics, x_max: float = 0.030, t_min: float = -20.0, t_max: float = 70.0):
        self.phys = physics
        self.x_max = x_max  # Maximale absolute Feuchte [kg/kg] (0.030 = 30 g/kg)
        self.t_min = t_min
        self.t_max = t_max

    def plot(self, output_file: str | None = "mollier_hx.pdf", show: bool = False):
        fig, ax = plt.subplots(figsize=(12, 15), dpi=300)

        x_grid = np.linspace(0, self.x_max, 500)
        t_grid = np.linspace(self.t_min, self.t_max, 500)

        # Sättigungskurve (rh = 1.0) als untere Grenze im Nebelgebiet berechnen
        x_sat_curve = self.phys.absolute_humidity(t_grid, 1.0)

        # Hilfsfunktion: Maskiert Werte im übersättigten Nebelgebiet (x > x_sat)
        def mask_fog(t_vals, x_vals):
            x_sat = self.phys.absolute_humidity(t_vals, 1.0)
            return np.where(x_vals <= x_sat + 1e-6, t_vals, np.nan)

        # ---------------------------------------------------------
        # 1. SCHWARZ: Senkrechte Linien -> Absolute Luftfeuchtigkeit x [kg/kg]
        # ---------------------------------------------------------
        x_lines = np.arange(0.002, self.x_max + 0.001, 0.002)
        for x_val in x_lines:
            ax.axvline(x=x_val, color="black", linestyle="-", linewidth=0.5, alpha=0.5)

        # ---------------------------------------------------------
        # 2. SCHWARZ (links oben -> rechts unten): Isenthalpen h [kJ/kg]
        # ---------------------------------------------------------
        h_values = np.arange(-10, 140, 10)
        for h_val in h_values:
            t_iso_h = self.phys.temperature_from_hx(h_val, x_grid)
            t_masked = mask_fog(t_iso_h, x_grid)
            y_vals = self.phys.to_plot_y(t_masked, x_grid)
            ax.plot(x_grid, y_vals, color="black", linestyle="--", linewidth=0.8, alpha=0.8)

            # Beschriftung der Isenthalpen am linken Rand (x = 0)
            if self.t_min <= h_val <= self.t_max:
                ax.text(
                    0.0002, h_val + 0.4, f"{h_val} kJ/kg",
                    color="black", fontsize=7, rotation=-26, va="bottom"
                )

        # ---------------------------------------------------------
        # 3. ROT: Isothermen -> Temperatur in °C
        # ---------------------------------------------------------
        t_values = np.arange(self.t_min, self.t_max + 5, 5)
        for t_val in t_values:
            x_sat = self.phys.absolute_humidity(t_val, 1.0)
            x_end = min(x_sat, self.x_max)
            if x_end > 0:
                x_line = np.linspace(0, x_end, 100)
                y_line = self.phys.to_plot_y(t_val, x_line)
                ax.plot(x_line, y_line, color="red", linestyle="-", linewidth=0.8, alpha=0.85)

                # Temperatur-Label am rechten Ende der Linie
                ax.text(
                    x_end + 0.0002, y_line[-1], f"{int(t_val)} °C",
                    color="red", fontsize=8, va="center"
                )

        # ---------------------------------------------------------
        # 4. GRÜN: Isochoren -> Dichte rho [kg/m³]
        # ---------------------------------------------------------
        X_mesh, T_mesh = np.meshgrid(x_grid, t_grid)
        RHO_mesh = self.phys.density(T_mesh, X_mesh)
        T_masked_mesh = mask_fog(T_mesh, X_mesh)
        Y_mesh = self.phys.to_plot_y(T_masked_mesh, X_mesh)

        rho_levels = np.arange(1.00, 1.40, 0.02)
        cs_rho = ax.contour(
            X_mesh, Y_mesh, RHO_mesh,
            levels=rho_levels, colors="green", linestyles="-.", linewidths=0.8
        )
        ax.clabel(cs_rho, inline=True, fontsize=7, fmt="%.2f kg/m³")

        # ---------------------------------------------------------
        # 5. BLAU: Relative Luftfeuchtigkeit phi [%]
        # ---------------------------------------------------------
        rh_values = [0.05,0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0]
        for rh in rh_values:
            x_rh = self.phys.absolute_humidity(t_grid, rh)
            valid = x_rh <= self.x_max
            y_rh = self.phys.to_plot_y(t_grid[valid], x_rh[valid])
            lw = 1.6 if rh == 1.0 else 0.9
            ax.plot(x_rh[valid], y_rh, color="blue", linewidth=lw)

            # Prozent-Beschriftung entlang der Kurve
            if np.any(valid):
                idx = int(np.sum(valid) * 0.75)
                if idx < np.sum(valid):
                    ax.text(
                        x_rh[valid][idx], y_rh[idx], f"{int(rh * 100)}%",
                        color="blue", fontsize=8, fontweight="bold" if rh == 1.0 else "normal"
                    )

        # ---------------------------------------------------------
        # Achsen- und Layout-Formatierung
        # ---------------------------------------------------------
        ax.set_xlim(0, self.x_max)
        ax.set_ylim(self.t_min, self.t_max)

        # Formatierung der X-Achse in kg/kg
        x_ticks = np.arange(0, self.x_max + 0.005, 0.005)
        ax.set_xticks(x_ticks)
        ax.set_xticklabels([f"{val:.3f}" for val in x_ticks])

        ax.set_xlabel("Absolute Luftfeuchtigkeit x [kg Wasser / kg trockene Luft]", fontsize=11, fontweight="bold")
        ax.set_ylabel("Temperatur t [°C] (bei x = 0)", fontsize=11, fontweight="bold", color="red")
        ax.set_title(
            f"Mollier-h,x-Diagramm für feuchte Luft (Gesamtdruck p = {self.phys.p_total / 100:.2f} mbar)",
            fontsize=13, fontweight="bold", pad=15
        )

        # Manuelle Legende für die Farbcodierung
        from matplotlib.lines import Line2D
        legend_elements = [
            Line2D([0], [0], color="blue", lw=1.2, label="Relative Luftfeuchtigkeit φ [%]"),
            Line2D([0], [0], color="red", lw=1.0, label="Temperatur t [°C]"),
            Line2D([0], [0], color="green", lw=1.0, ls="-.", label="Dichte ρ [kg/m³]"),
            Line2D([0], [0], color="black", lw=1.0, ls="--", label="Spez. Enthalpie h [kJ/kg] (Isenthalpen)"),
            Line2D([0], [0], color="black", lw=0.7, ls="-", label="Absolute Feuchte x [kg/kg]"),
        ]
        ax.legend(handles=legend_elements, loc="lower right", framealpha=0.95, fontsize=9)

        plt.tight_layout()

        if output_file:
            plt.savefig(output_file, format=output_file.split(".")[-1], bbox_inches="tight")
            print(f"Diagramm erfolgreich gespeichert unter: {output_file}")

        if show:
            plt.show()
