# Daten Aggrgator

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
   venv\Scripts\activate   
   ```
   2. LINUX
   ```bash
   python -m venv venv
   source venv/bin/activate  
   ```
3. Abhängigkeiten installieren:
   ```bash
   python -m pip install -r requirements.txt
   ```

## Nutzung

Passe bei Bedarf die Parameter in `config/parameters.json` an und starte das Hauptprogramm:
```bash
python main.py
```