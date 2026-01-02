import requests
import pandas as pd
import sqlite3
from datetime import datetime

# -----------------------
# Extract
# -----------------------
def fetch_covid_data():
    url = "https://disease.sh/v3/covid-19/countries?"
    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()
        return pd.DataFrame(data)
    else:
        raise Exception("Failed to fetch data from API")

# -----------------------
# Transform
# -----------------------
def transform_data(df):
    # Keep only useful columns
    df = df[["country", "cases", "todayCases", "deaths", "todayDeaths",
             "recovered", "active", "critical", "casesPerOneMillion", "deathsPerOneMillion"]]

    # Fill missing values
    df.fillna(0, inplace=True)

    # Example: aggregate worldwide totals
    summary = pd.DataFrame({
        "total_cases": [df["cases"].sum()],
        "total_deaths": [df["deaths"].sum()],
        "total_recovered": [df["recovered"].sum()],
        "total_active": [df["active"].sum()],
        "timestamp": [datetime.now()]
    })

    return df, summary

# -----------------------
# Load
# -----------------------
def load_data(df, summary):
    conn = sqlite3.connect("covid_data.db")
    df.to_sql("covid_stats", conn, if_exists="replace", index=False)
    summary.to_sql("covid_summary", conn, if_exists="replace", index=False)
    conn.close()
    print("Data loaded into covid_data.db successfully!")

# -----------------------
# Save CSV (Optional)
# -----------------------
def save_csv(df, summary):
    df.to_csv("data/covid_data.csv", index=False)
    summary.to_csv("data/covid_summary.csv", index=False)
    print("CSV files saved in data/ folder.")

# -----------------------
# Main ETL function
# -----------------------
def run_etl():
    print("Fetching data...")
    df = fetch_covid_data()
    print("Transforming data...")
    transformed_df, summary = transform_data(df)
    print("Loading data...")
    load_data(transformed_df, summary)
    print("Saving CSV...")
    save_csv(transformed_df, summary)
    print("ETL process completed successfully!")

if __name__ == "__main__":
    run_etl()


# pip install -r requirements.txt