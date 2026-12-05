import json
import os
from math_utils import generate_lame_points
from plot_utils import save_latex_plot

def main():
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    config_path = os.path.join(base_dir, "config", "parameters.json")
    
    with open(config_path, "r", encoding="utf-8") as f:
        params = json.load(f)

    a, b, p = params["a"], params["b"], params["p"]

    # Punkte generieren und Grafik mit Heatmap für LaTeX speichern
    x, y = generate_lame_points(a, b, p)
    output_dir = os.path.join(base_dir, "../../04_latex/plots")
    
    saved_file = save_latex_plot(x, y, a, b, p, output_dir=output_dir)
    
    print(f"Grafik erfolgreich gespeichert unter: {saved_file}")

if __name__ == "__main__":
    main()
