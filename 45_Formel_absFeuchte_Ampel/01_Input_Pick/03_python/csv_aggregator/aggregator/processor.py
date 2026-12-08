from pathlib import Path
import pandas as pd


def aggregate_hourly(
    input_path: str | Path,
    output_path: str | Path,
    sep: str = ",",
) -> pd.DataFrame:
    """Liest eine CSV-Datei ein und behält pro Stunde die erste Zeile."""
    df = pd.read_csv(input_path, sep=sep)

    # Zeitstempel (erste Spalte) + die ersten 4 Messwert-Spalten auswählen
    df = df.iloc[:, :5].copy()
    time_col = df.columns[0]

    # Zeitstempel parsen und chronologisch sortieren
    df[time_col] = pd.to_datetime(df[time_col])
    df = df.sort_values(time_col)

    # Auf volle Stunde abrunden und jeweils die erste Zeile übernehmen
    result = (
        df.groupby(df[time_col].dt.floor("h"), as_index=False)
        .first()
    )

    result.to_csv(output_path, sep=sep, index=False)
    return result
