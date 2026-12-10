# Plot Messdaten

Powershell

```powershell
Set-ExecutionPolicy -ExecutionPolicy Bypass -Scope Process
````

```bash
python -m venv venv
venv\Scripts\activate     # Windows
```


````powershell
.\venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
````

````powershell
.\venv\Scripts\Activate.ps1
python -m pip install --proxy http://sia-lb.telekom.de:8080 -r requirements.txt
````



````powershell
python main.py
````