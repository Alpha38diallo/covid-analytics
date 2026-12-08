import pandas as pd


def main():
    print("Loading dataset...")

    df = pd.read_csv(
        "data/raw/daily-new-confirmed-covid-19-deaths-per-million-people.csv"
    )

    print(f"Original shape: {df.shape}")

    # Rename columns
    df = df.rename(
        columns={
            "Entity": "country",
            "Code": "country_code",
            "Day": "date",
            "New deaths (per 1M)": "new_deaths_per_million"
        }
    )

    # Convert date column
    df["date"] = pd.to_datetime(df["date"])

    # Remove aggregated rows without country code
    before = len(df)

    df = df.dropna(subset=["country_code"])

    removed = before - len(df)

    print(f"Removed aggregate rows: {removed}")

    # Sort values
    df = df.sort_values(
        by=["country", "date"]
    ).reset_index(drop=True)

    print(f"Final shape: {df.shape}")

    # Save cleaned dataset
    output_path = "data/processed/covid_cleaned.csv"

    df.to_csv(
        output_path,
        index=False
    )

    print(f"Dataset saved to: {output_path}")


if __name__ == "__main__":
    main()