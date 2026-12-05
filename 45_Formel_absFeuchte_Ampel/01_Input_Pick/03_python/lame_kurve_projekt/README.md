# Lamé Kurve in python

    lame_kurve_projekt/
    ├── README.md                 # Projektdokumentation (Markdown ist Standard, .txt geht aber auch)
    ├── requirements.txt          # Benötigte Python-Bibliotheken (numpy, scipy, matplotlib)
    ├── .gitignore                # Ignoriert temporäre Dateien (z.B. __pycache__, venv)
    ├── config/
    │   └── parameters.json       # Ausgelagerte Parameter (a, b, p, m) für einfache Anpassung
    ├── src/
    │   ├── __init__.py           # Macht 'src' zu einem Python-Paket
    │   ├── main.py               # Hauptskript zum Ausführen der Berechnung & Grafik-Erstellung
    │   ├── math_utils.py         # Mathematische Funktionen (z.B. Flächenberechnung, Kurvenpunkte)
    │   └── plot_utils.py         # Funktionen für die Erstellung von LaTeX-kompatiblen Grafiken
    └── output/
        └── plots/                # Zielordner für die generierten Grafiken (.pdf, .pgf, .eps)


# Lamé-Kurve: Flächenberechnung & Visualisierung

Dieses Projekt berechnet die Fläche einer Lamé-Kurve (Superellipse) und exportiert eine hochauflösende Vektorgrafik zur direkten Einbindung in LaTeX.

## Installation

1. Repository klonen oder herunterladen.

2. Powershell
   ```powershell
   Set-ExecutionPolicy -ExecutionPolicy Bypass -Scope Process
   ````

2. Virtuelle Umgebung erstellen (optional, aber empfohlen):
   1. Windows
   ```bash
   python -m venv venv
   venv\Scripts\activate     # Windows
   ```
   2. LINUX
   ```bash
   python -m venv venv
   source venv/bin/activate  # Linux/macOS
   ```
3. Abhängigkeiten installieren:
   ```bash
   pip install -r requirements.txt
   ```

## Nutzung

Passe bei Bedarf die Parameter in `config/parameters.json` an und starte das Hauptprogramm:
```bash
python src/main.py
```
Die fertigen Grafiken werden im Ordner `output/plots/` gespeichert.

## Einbindung in LaTeX

Für die `.pdf`-Datei (empfohlen):
```latex
\(\usepackage{graphicx} \%\) Im Dokument:
\includegraphics[width=0.8\textwidth]{output/plots/lame_kurve.pdf}
```
