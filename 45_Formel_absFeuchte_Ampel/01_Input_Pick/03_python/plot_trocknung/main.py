from pathlib import Path
from src import process_csv, plot_S


def main() -> None:
    base_dir = Path(__file__).parent
    input_file = base_dir / "data" / "MP1_tiny.csv"
    output_file = base_dir / "data" / "MP1_tiny_ergebnis.csv"

    print("START")

    # CSV verarbeiten (bei Bedarf sep=";" anpassen)
    df = process_csv(input_file, sep=";")

    print("df")

    print("Berechnete Werte (erste 5 Zeilen):")
    print(df[["Timestamp","aFi", "aFa", "delta", "ampel"]].head())

    # Ergebnis speichern
    df.to_csv(output_file, index=False)

    # S-Funktion inklusive Messpunkte plotten
    plot_S(df=df, p=4)


if __name__ == "__main__":
    main()
