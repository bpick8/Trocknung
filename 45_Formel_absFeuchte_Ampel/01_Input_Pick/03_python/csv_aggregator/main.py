from pathlib import Path
from aggregator import aggregate_hourly


def main() -> None:
    base_dir = Path(__file__).parent
    input_file = base_dir / "data/MP1.csv"
    output_file = base_dir / "data/MP1_tiny.csv"

    # Bei Bedarf sep=";" anpassen, falls deine CSV Semikolons nutzt
    df_result = aggregate_hourly(
        input_path=input_file,
        output_path=output_file,
        sep=";",
    )

    print(f"Erfolgreich verarbeitet ({len(df_result)} Stunden-Einträge):")
    print(df_result.head())


if __name__ == "__main__":
    main()
