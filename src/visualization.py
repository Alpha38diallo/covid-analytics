import os

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns


# Style
sns.set_style("whitegrid")
plt.rcParams["figure.figsize"] = (12, 6)


def main():

    print("Loading dataset...")

    df = pd.read_csv(
        "data/processed/covid_cleaned.csv",
        parse_dates=["date"]
    )

    output_dir = "dashboard/assets"
    os.makedirs(output_dir, exist_ok=True)

    # =====================================================
    # 1. Top 10 Average Deaths
    # =====================================================

    top_avg = (
        df.groupby("country")["new_deaths_per_million"]
        .mean()
        .sort_values(ascending=False)
        .head(10)
        .sort_values()
    )

    plt.figure(figsize=(12, 6))

    ax = sns.barplot(
        x=top_avg.values,
        y=top_avg.index,
        palette="Reds_r"
    )

    plt.title(
        "Top 10 Countries by Average Daily Deaths per Million",
        fontsize=14,
        weight="bold"
    )

    plt.xlabel("Average Deaths per Million")
    plt.ylabel("Country")

    for i, value in enumerate(top_avg.values):
        ax.text(
            value + 0.03,
            i,
            f"{value:.2f}",
            va="center",
            fontsize=10,
            fontweight="bold"
        )

    plt.tight_layout()

    plt.savefig(
        f"{output_dir}/01_top10_average_deaths.png",
        dpi=300,
        bbox_inches="tight"
    )

    plt.close()

    # =====================================================
    # 2. Top 10 Peak Deaths
    # =====================================================

    top_peak = (
        df.groupby("country")["new_deaths_per_million"]
        .max()
        .sort_values(ascending=False)
        .head(10)
        .sort_values()
    )

    plt.figure(figsize=(12, 6))

    ax = sns.barplot(
        x=top_peak.values,
        y=top_peak.index,
        palette="Oranges_r"
    )

    plt.title(
        "Top 10 Countries by Peak Daily Deaths per Million",
        fontsize=14,
        weight="bold"
    )

    plt.xlabel("Peak Daily Deaths per Million")
    plt.ylabel("Country")

    for i, value in enumerate(top_peak.values):
        ax.text(
            value + 1,
            i,
            f"{value:.1f}",
            va="center",
            fontsize=10,
            fontweight="bold"
        )

    plt.tight_layout()

    plt.savefig(
        f"{output_dir}/02_top10_peak_deaths.png",
        dpi=300,
        bbox_inches="tight"
    )

    plt.close()

    # =====================================================
    # 3. Global Daily Trend
    # =====================================================

    world_daily = (
        df.groupby("date")["new_deaths_per_million"]
        .sum()
    )

    plt.figure(figsize=(14, 6))

    plt.plot(
        world_daily.index,
        world_daily.values,
        color="crimson",
        linewidth=1.5
    )

    plt.title(
        "Global Daily COVID Death Trend",
        fontsize=14,
        weight="bold"
    )

    plt.xlabel("Date")
    plt.ylabel("Deaths per Million (Aggregated)")

    plt.tight_layout()

    plt.savefig(
        f"{output_dir}/03_global_daily_trend.png",
        dpi=300
    )

    plt.close()

    # =====================================================
    # 4. Distribution
    # =====================================================

    p99 = df["new_deaths_per_million"].quantile(0.99)

    filtered_df = df[
        df["new_deaths_per_million"] <= p99
    ]

    plt.figure(figsize=(12, 6))

    sns.histplot(
        filtered_df["new_deaths_per_million"],
        bins=50,
        kde=True,
        color="darkred"
    )

    plt.title(
        "Distribution of Daily Deaths per Million (99th Percentile)",
        fontsize=14,
        weight="bold"
    )

    plt.xlabel("Deaths per Million")
    plt.ylabel("Frequency")

    plt.tight_layout()

    plt.savefig(
        f"{output_dir}/04_distribution_deaths.png",
        dpi=300
    )

    plt.close()

    # =====================================================
    # 5. Monthly Trend
    # =====================================================

    monthly = (
        df.groupby(
            pd.Grouper(
                key="date",
                freq="M"
            )
        )["new_deaths_per_million"]
        .sum()
    )

    plt.figure(figsize=(14, 6))

    plt.plot(
        monthly.index,
        monthly.values,
        color="navy",
        linewidth=2
    )

    plt.title(
        "Monthly Global COVID Death Trend",
        fontsize=14,
        weight="bold"
    )

    plt.xlabel("Date")
    plt.ylabel("Monthly Deaths per Million")

    plt.tight_layout()

    plt.savefig(
        f"{output_dir}/05_monthly_trend.png",
        dpi=300
    )

    plt.close()

    # =====================================================
    # 6. Major Countries Comparison (Small Multiples)
    # =====================================================

    major_countries = {
        "France": "#0055A4",
        "Germany": "#FFCE00",
        "United Kingdom": "#CF142B",
        "United States": "#3C3B6E"
    }

    fig, axes = plt.subplots(
        len(major_countries),
        1,
        figsize=(14, 12),
        sharex=True
    )

    for ax, (country, color) in zip(
        axes,
        major_countries.items()
    ):

        country_data = (
            df[
                (df["country"] == country)
                & (df["date"] <= "2023-12-31")
            ]
            .sort_values("date")
        )

        rolling_avg = (
            country_data["new_deaths_per_million"]
            .rolling(7)
            .mean()
        )

        ax.plot(
            country_data["date"],
            rolling_avg,
            color=color,
            linewidth=3
        )

        ax.fill_between(
            country_data["date"],
            rolling_avg,
            color=color,
            alpha=0.25
        )

        ax.set_title(
            country,
            fontsize=12,
            fontweight="bold",
            loc="left"
        )

        ax.set_ylabel("Deaths/M")
        ax.grid(alpha=0.3)

        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)

    fig.suptitle(
        "Major Countries Comparison (7-Day Average)",
        fontsize=18,
        fontweight="bold"
    )

    plt.tight_layout()

    plt.savefig(
        f"{output_dir}/06_major_countries_comparison.png",
        dpi=300,
        bbox_inches="tight"
    )

    plt.close()

    # =====================================================
    # 7. Top 5 Most Impacted Countries (Small Multiples)
    # =====================================================

    top5_countries = {
        "Peru": "#0057B8",
        "Bulgaria": "#00966E",
        "North Macedonia": "#FFCC00",
        "France": "#EF4135",
        "Bosnia and Herzegovina": "#6A0DAD"
    }

    fig, axes = plt.subplots(
        len(top5_countries),
        1,
        figsize=(14, 14),
        sharex=True
    )

    for ax, (country, color) in zip(
        axes,
        top5_countries.items()
    ):

        country_data = (
            df[
                (df["country"] == country)
                & (df["date"] <= "2023-12-31")
            ]
            .sort_values("date")
        )

        rolling_avg = (
            country_data["new_deaths_per_million"]
            .rolling(7)
            .mean()
        )

        ax.plot(
            country_data["date"],
            rolling_avg,
            color=color,
            linewidth=3
        )

        ax.fill_between(
            country_data["date"],
            rolling_avg,
            color=color,
            alpha=0.25
        )

        ax.set_title(
            country,
            fontsize=12,
            fontweight="bold",
            loc="left"
        )

        ax.set_ylabel("Deaths/M")
        ax.grid(alpha=0.3)

        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)

    fig.suptitle(
        "Top 5 Most Impacted Countries (7-Day Average)",
        fontsize=18,
        fontweight="bold"
    )

    plt.tight_layout()

    plt.savefig(
        f"{output_dir}/07_top5_countries_comparison.png",
        dpi=300,
        bbox_inches="tight"
    )

    plt.close()

    # =====================================================
    # 8. Correlation Heatmap
    # =====================================================

    heatmap_countries = [
        "Peru",
        "Bulgaria",
        "France",
        "Germany",
        "United Kingdom",
        "United States"
    ]

    pivot_df = (
        df[df["country"].isin(heatmap_countries)]
        .pivot(
            index="date",
            columns="country",
            values="new_deaths_per_million"
        )
    )

    plt.figure(figsize=(10, 8))

    sns.heatmap(
        pivot_df.corr(),
        annot=True,
        cmap="coolwarm",
        fmt=".2f"
    )

    plt.title(
        "Country Correlation Heatmap",
        fontsize=14,
        weight="bold"
    )

    plt.tight_layout()

    plt.savefig(
        f"{output_dir}/08_correlation_heatmap.png",
        dpi=300
    )

    plt.close()

    print("\n✅ All visualizations generated successfully!")
    print(f"Saved to: {output_dir}")


if __name__ == "__main__":
    main()