"""
Weather Data Analysis & API Insights
Codomax Digital Solutions - Python Internship, Module 04
"""

from pathlib import Path
import json
import requests
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

BASE_DIR = Path(__file__).resolve().parent
DATA_FILE = BASE_DIR / "data" / "weather_data.csv"
REPORT_DIR = BASE_DIR / "reports"
REPORT_DIR.mkdir(exist_ok=True)


def load_dataset():
    """Load the sample weather dataset using Pandas."""
    if not DATA_FILE.exists():
        raise FileNotFoundError(f"Dataset not found: {DATA_FILE}")
    data = pd.read_csv(DATA_FILE)
    print(f"\nLoaded {len(data)} rows and {len(data.columns)} columns.")
    return data


def clean_dataset(data):
    """Clean missing values, duplicates and data types."""
    cleaned = data.copy()
    cleaned.columns = cleaned.columns.str.strip().str.lower()
    cleaned["date"] = pd.to_datetime(cleaned["date"], errors="coerce")
    numeric_columns = ["temperature_c", "humidity_percent", "rainfall_mm", "wind_speed_kmh"]
    for column in numeric_columns:
        cleaned[column] = pd.to_numeric(cleaned[column], errors="coerce")
        cleaned[column] = cleaned[column].fillna(cleaned[column].median())
    cleaned["city"] = cleaned["city"].astype("string").str.strip()
    cleaned = cleaned.dropna(subset=["date", "city"])
    cleaned = cleaned.drop_duplicates()
    cleaned = cleaned[
        cleaned["humidity_percent"].between(0, 100)
        & cleaned["rainfall_mm"].ge(0)
        & cleaned["wind_speed_kmh"].ge(0)
    ]
    return cleaned


def analyse_dataset(data):
    """Perform descriptive analysis with Pandas and NumPy."""
    numeric = ["temperature_c", "humidity_percent", "rainfall_mm", "wind_speed_kmh"]
    summary = data[numeric].describe().round(2)
    average_temperature = float(np.mean(data["temperature_c"]))
    hottest_city = (
        data.groupby("city")["temperature_c"].mean().sort_values(ascending=False).index[0]
    )
    city_summary = data.groupby("city")[numeric].mean().round(2)
    return summary, average_temperature, hottest_city, city_summary


def create_visualizations(data):
    """Save charts using Matplotlib and Seaborn."""
    sns.set_theme(style="whitegrid")

    plt.figure(figsize=(9, 5))
    sns.barplot(data=data, x="city", y="temperature_c", estimator="mean", errorbar=None)
    plt.title("Average Temperature by City")
    plt.xlabel("City")
    plt.ylabel("Temperature (°C)")
    plt.xticks(rotation=20)
    plt.tight_layout()
    plt.savefig(REPORT_DIR / "average_temperature_by_city.png", dpi=150)
    plt.close()

    plt.figure(figsize=(9, 5))
    sns.scatterplot(data=data, x="humidity_percent", y="temperature_c", hue="city", s=70)
    plt.title("Temperature vs Humidity")
    plt.xlabel("Humidity (%)")
    plt.ylabel("Temperature (°C)")
    plt.tight_layout()
    plt.savefig(REPORT_DIR / "temperature_vs_humidity.png", dpi=150)
    plt.close()

    monthly = data.assign(month=data["date"].dt.to_period("M").astype(str))
    monthly_avg = monthly.groupby("month", as_index=False)["temperature_c"].mean()
    plt.figure(figsize=(9, 5))
    sns.lineplot(data=monthly_avg, x="month", y="temperature_c", marker="o")
    plt.title("Monthly Average Temperature")
    plt.xlabel("Month")
    plt.ylabel("Temperature (°C)")
    plt.xticks(rotation=25)
    plt.tight_layout()
    plt.savefig(REPORT_DIR / "monthly_temperature_trend.png", dpi=150)
    plt.close()


def generate_report(original, cleaned, summary, average_temperature, hottest_city, city_summary):
    """Export cleaned data and a text analysis report."""
    cleaned.to_csv(REPORT_DIR / "cleaned_weather_data.csv", index=False)
    report = [
        "WEATHER DATA ANALYSIS REPORT",
        "=" * 32,
        f"Original records: {len(original)}",
        f"Cleaned records: {len(cleaned)}",
        f"Records removed: {len(original) - len(cleaned)}",
        f"Overall average temperature: {average_temperature:.2f} °C",
        f"City with highest average temperature: {hottest_city}",
        "",
        "DESCRIPTIVE STATISTICS",
        summary.to_string(),
        "",
        "AVERAGE WEATHER BY CITY",
        city_summary.to_string(),
        "",
        "Charts saved in the reports folder.",
    ]
    report_text = "\n".join(report)
    (REPORT_DIR / "analysis_report.txt").write_text(report_text, encoding="utf-8")
    print("\n" + report_text)
    print(f"\nReports and charts saved to: {REPORT_DIR}")


def run_analysis():
    original = load_dataset()
    cleaned = clean_dataset(original)
    if cleaned.empty:
        print("No valid records remain after cleaning.")
        return
    summary, average_temperature, hottest_city, city_summary = analyse_dataset(cleaned)
    create_visualizations(cleaned)
    generate_report(original, cleaned, summary, average_temperature, hottest_city, city_summary)


def fetch_live_weather(city):
    """Get current weather from Open-Meteo (no API key required)."""
    try:
        geo_url = "https://geocoding-api.open-meteo.com/v1/search"
        geo_response = requests.get(
            geo_url, params={"name": city, "count": 1, "language": "en", "format": "json"},
            timeout=15
        )
        geo_response.raise_for_status()
        locations = geo_response.json().get("results", [])
        if not locations:
            print("City not found. Check the spelling and try again.")
            return

        location = locations[0]
        weather_url = "https://api.open-meteo.com/v1/forecast"
        weather_response = requests.get(
            weather_url,
            params={
                "latitude": location["latitude"],
                "longitude": location["longitude"],
                "current": "temperature_2m,relative_humidity_2m,apparent_temperature,"
                           "precipitation,wind_speed_10m",
                "timezone": "auto",
            },
            timeout=15,
        )
        weather_response.raise_for_status()
        result = {
            "city": location.get("name", city),
            "country": location.get("country", "Unknown"),
            "current_weather": weather_response.json().get("current", {}),
        }
        (REPORT_DIR / "live_weather.json").write_text(
            json.dumps(result, indent=4), encoding="utf-8"
        )
        print("\nLIVE WEATHER")
        print("=" * 25)
        print(f"Location: {result['city']}, {result['country']}")
        for key, value in result["current_weather"].items():
            print(f"{key}: {value}")
        print("\nAPI response saved to reports/live_weather.json")
    except requests.RequestException as error:
        print(f"Could not connect to the weather API: {error}")
    except (ValueError, KeyError) as error:
        print(f"Could not process the API response: {error}")


def main():
    print("=" * 48)
    print(" WEATHER DATA ANALYSIS & API INSIGHTS")
    print(" Codomax Digital Solutions - Module 04")
    print("=" * 48)
    while True:
        print("\n1. Analyse sample weather dataset")
        print("2. Get live weather using REST API")
        print("3. Exit")
        choice = input("Enter your choice (1-3): ").strip()
        if choice == "1":
            try:
                run_analysis()
            except (FileNotFoundError, pd.errors.ParserError) as error:
                print(f"Dataset error: {error}")
        elif choice == "2":
            city = input("Enter a city name: ").strip()
            if city:
                fetch_live_weather(city)
            else:
                print("Please enter a city name.")
        elif choice == "3":
            print("Thank you for using the application!")
            break
        else:
            print("Invalid choice. Please enter 1, 2 or 3.")


if __name__ == "__main__":
    main()
