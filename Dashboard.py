import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

def load_data():
    conn = sqlite3.connect("covid_data.db")
    df = pd.read_sql("SELECT * FROM covid_stats", conn)
    summary = pd.read_sql("SELECT * FROM covid_summary", conn)
    conn.close()
    return df, summary

def plot_top_countries(df):
    top_countries = df.sort_values("cases", ascending=False).head(10)
    plt.figure(figsize=(10,6))
    plt.bar(top_countries["country"], top_countries["cases"], color="skyblue")
    plt.title("Top 10 Countries by COVID-19 Cases")
    plt.xlabel("Country")
    plt.ylabel("Total Cases")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()

if __name__ == "__main__":
    df, summary = load_data()
    print(summary)
    plot_top_countries(df)
