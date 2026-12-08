import pandas as pd


def main():
    print("=" * 60)
    print("COVID ANALYTICS - EXPLORATORY DATA ANALYSIS")
    print("=" * 60)

    # Load cleaned dataset
    df = pd.read_csv(
        "data/processed/covid_cleaned.csv",
        parse_dates=["date"]
    )

    print("\nDATASET OVERVIEW")
    print("-" * 60)

    print(f"Rows: {len(df):,}")
    print(f"Countries: {df['country'].nunique():,}")
    print(f"Start Date: {df['date'].min().date()}")
    print(f"End Date: {df['date'].max().date()}")

    print("\nDEATHS STATISTICS")
    print("-" * 60)

    print(df["new_deaths_per_million"].describe())

    print("\nTOP 10 COUNTRIES BY AVERAGE DAILY DEATHS PER MILLION")
    print("-" * 60)

    top_avg = (
        df.groupby("country")["new_deaths_per_million"]
        .mean()
        .sort_values(ascending=False)
        .head(10)
    )

    print(top_avg.round(3))

    print("\nTOP 10 COUNTRIES BY PEAK DAILY DEATHS PER MILLION")
    print("-" * 60)

    top_peak = (
        df.groupby("country")["new_deaths_per_million"]
        .max()
        .sort_values(ascending=False)
        .head(10)
    )

    print(top_peak.round(3))

    print("\nTOP 10 COUNTRIES BY TOTAL DEATH BURDEN")
    print("-" * 60)

    top_total = (
        df.groupby("country")["new_deaths_per_million"]
        .sum()
        .sort_values(ascending=False)
        .head(10)
    )

    print(top_total.round(3))

    print("\nTOP 5 MOST IMPACTED COUNTRIES (AVERAGE)")
    print("-" * 60)

    top5 = (
        df.groupby("country")["new_deaths_per_million"]
        .mean()
        .sort_values(ascending=False)
        .head(5)
    )

    print(top5.round(3))

    print("\nGLOBAL DAILY TREND")
    print("-" * 60)

    world_daily = (
        df.groupby("date")["new_deaths_per_million"]
        .sum()
    )

    print(
        f"Maximum Global Daily Value: "
        f"{world_daily.max():.3f}"
    )

    print(
        f"Average Global Daily Value: "
        f"{world_daily.mean():.3f}"
    )

    max_day = world_daily.idxmax().date()

    print(
        f"Highest Day: {max_day} "
        f"({world_daily.max():.3f})"
    )

    print("\nMAJOR COUNTRIES COMPARISON")
    print("-" * 60)

    major_countries = [
        "France",
        "Germany",
        "United Kingdom",
        "United States"
    ]

    major_summary = (
        df[df["country"].isin(major_countries)]
        .groupby("country")["new_deaths_per_million"]
        .agg(
            Average="mean",
            Maximum="max",
            Total="sum"
        )
        .round(3)
    )

    print(major_summary)

    print("\nCOUNTRIES WITH HIGHEST VOLATILITY")
    print("-" * 60)

    volatility = (
        df.groupby("country")["new_deaths_per_million"]
        .std()
        .sort_values(ascending=False)
        .head(10)
    )

    print(volatility.round(3))

    print("\nMONTHLY GLOBAL SUMMARY")
    print("-" * 60)

    monthly_global = (
        df.groupby(
            pd.Grouper(
                key="date",
                freq="M"
            )
        )["new_deaths_per_million"]
        .sum()
    )

    print(
        f"Months analyzed: {len(monthly_global)}"
    )

    print(
        f"Highest month value: "
        f"{monthly_global.max():.3f}"
    )

    print(
        f"Lowest month value: "
        f"{monthly_global.min():.3f}"
    )

    print("\nANALYSIS COMPLETED")
    print("=" * 60)


if __name__ == "__main__":
    main()