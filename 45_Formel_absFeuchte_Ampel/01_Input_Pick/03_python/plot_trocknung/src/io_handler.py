from pathlib import Path
import numpy as np
import pandas as pd
from .calculations import aF, S


def process_csv(csv_path: str | Path, sep: str = ",") -> pd.DataFrame:
    """Liest die CSV-Datei ein und berechnet aFi, aFa, delta und ampel."""
    df = pd.read_csv(csv_path, sep=sep)

    # Spaltennamen ggf. anpassen, falls sie in MP1_tiny.csv anders heißen
    df["Timestamp"] = "Timestamp"
    df["aFi"] = aF(df["rFi"], df["Ti"])
    df["aFa"] = aF(df["rFa"], df["Ta"])
    df["delta"] = np.abs(aF(df["pF"], df["pT"]) - aF(df["uF"], df["uT"]))
    df["ampel"] = S(df["rFi"], df["delta"], p=4)

    return df
