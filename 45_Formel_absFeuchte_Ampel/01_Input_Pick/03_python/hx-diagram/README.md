# hx-Diagram in python

## Struktur
mollier_hx/
├── main.py
├── requirements.txt
└── src/
    ├── __init__.py
    ├── thermodynamics.py
    └── plotter.py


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
python main.py
```
Die fertigen Grafiken werden im Ordner `output/plots/` gespeichert.

## Einbindung in LaTeX

Für die `.pdf`-Datei (empfohlen):
```latex
\(\usepackage{graphicx} \%\) Im Dokument:
\includegraphics[width=0.8\textwidth]{output/plots/mollier_hx_diagramm.pdf}
```
