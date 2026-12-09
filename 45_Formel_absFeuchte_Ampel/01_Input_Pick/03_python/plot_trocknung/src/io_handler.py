from pathlib import Path
import numpy as np
import pandas as pd
from .calculations import aF, S


def process_csv(csv_path: str | Path, sep: str = ",") -> pd.DataFrame:
    """Liest die CSV-Datei ein und berechnet aFi, aFa, delta und ampel."""

    print(f"process_csv: csv_path={csv_path}, sep={sep}")

    df = pd.read_csv(csv_path, sep=sep, decimal=",")

    # Spaltennamen ggf. anpassen
    df["aFi"] = aF(df["rFi"], df["Ti"])
    df["aFa"] = aF(df["rFa"], df["Ta"])
    df["delta"] = np.abs(df["aFi"] - df["aFa"])
    df["ampel"] = S(df["rFi"], df["delta"], p=4)

    return df
