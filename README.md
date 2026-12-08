# Weather Data Analysis & API Insights
**Codomax Digital Solutions — Python Internship, Module 04**

A Python application that loads and analyses a weather dataset, cleans and manipulates data with Pandas and NumPy, creates visualizations with Matplotlib and Seaborn, consumes a REST API, processes JSON responses, and generates analysis reports.

## Key objectives covered
1. Learn data analysis fundamentals using NumPy and Pandas DataFrames.
2. Perform data cleaning, manipulation, and visual plotting using Matplotlib/Seaborn.
3. Consume REST APIs using HTTP requests in Python and process JSON payloads.
4. Build a Python Data Analysis Application for dataset loading, cleaning, analysis, and report generation.

## Features
- Loads a CSV weather dataset with Pandas.
- Cleans missing values, duplicate rows, invalid data types, and out-of-range values.
- Uses NumPy for numerical calculations and Pandas for grouping and descriptive statistics.
- Generates three charts using Matplotlib and Seaborn.
- Retrieves live weather by city through the Open-Meteo Geocoding and Forecast APIs.
- Processes API JSON data and saves it to a JSON file.
- Exports cleaned CSV data and a text analysis report.

## Project structure
```text
Weather_Data_Analysis_API_Insights/
├── main.py
├── requirements.txt
├── README.md
├── .gitignore
├── data/
│   └── weather_data.csv
├── notebooks/
│   └── Weather_Data_Analysis.ipynb
└── reports/
    └── (generated files appear here after running)
```

## Requirements
- Python 3.10 or later
- Internet connection for the live weather API feature

## Installation and execution
1. Download or clone this repository.
2. Open a terminal in the project folder.
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Run the application:
   ```bash
   python main.py
   ```

Choose option 1 to analyse the included dataset. Choose option 2 to enter a city and retrieve current weather from the API.

## Output files
After choosing dataset analysis, the `reports/` folder contains:
- `cleaned_weather_data.csv`
- `analysis_report.txt`
- `average_temperature_by_city.png`
- `temperature_vs_humidity.png`
- `monthly_temperature_trend.png`

After a successful API request, it also contains `live_weather.json`.

## REST API used
- Geocoding: `https://geocoding-api.open-meteo.com/v1/search`
- Current weather: `https://api.open-meteo.com/v1/forecast`

Open-Meteo provides these endpoints without requiring an API key for this educational project. API availability requires an internet connection.

## Google Colab
Upload `notebooks/Weather_Data_Analysis.ipynb` to Google Colab and run its cells from top to bottom. The notebook includes dataset loading, cleaning, analysis, visualization, and an API example.

## Learning outcomes
This project demonstrates Python data analysis, DataFrame operations, numerical calculations, data visualization, HTTP GET requests, JSON processing, exception handling, and report generation.

## Internship
**Organization:** Codomax Digital Solutions  
**Program:** Python Internship  
**Module:** 04 — Python Data & APIs  
**Level:** Intermediate
