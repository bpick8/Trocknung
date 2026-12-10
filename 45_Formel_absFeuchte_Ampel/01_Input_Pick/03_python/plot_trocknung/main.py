from pathlib import Path
from src import process_csv, plot_S


def main() -> None:
    base_dir = Path(__file__).parent
    input_file = base_dir / "data" / "MP1_tiny.csv"
    #input_file = base_dir / "data" / "tmp.csv"
    output_file = base_dir / "data" / "MP1_tiny_ergebnis.csv"
    plot_file = base_dir / "../../04_latex/plots" / "Messdaten.png"

    # CSV verarbeiten (bei Bedarf sep=";" anpassen)
    df = process_csv(input_file, sep=";")

    # Behält nur die geraden Zeilen (Index 1, 3, 5, ...)
    df = df.iloc[1::3]

    #print("Berechnete Werte (erste 5 Zeilen):")
    #print(df[["Timestamp","aFi", "aFa", "delta", "ampel"]].head())

    # Ergebnis speichern
    df.to_csv(output_file, sep=";", index=False)

    # S-Funktion inklusive Messpunkte plotten
    plot_S(df=df, p=4, output_path=plot_file)
    
    print("main 5")


if __name__ == "__main__":
    main()
