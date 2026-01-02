# COVID-19 ETL Pipeline & Dashboard

## Project Overview
This project is a complete **ETL (Extract, Transform, Load) pipeline** with a **data visualization dashboard** built using Python.

It collects real-time COVID-19 data from an external API, processes and stores it in a SQLite database, and visualizes key insights using Matplotlib.

This project demonstrates:
- API data extraction
- Data transformation
- Database storage
- Basic analytics and visualization
- Clean Python project structure

---

## Project Structure

covid-etl-project/
│
├── etl_pipeline.py # ETL process
├── dashboard.py # Data visualization
├── covid_data.db # SQLite database (auto-generated)
├── data/
│ ├── covid_data.csv
│ └── covid_summary.csv
└── README.md


---

## Technologies Used

- Python 3
- Pandas
- Requests
- SQLite
- Matplotlib

---

## ETL Process

### Extract
- Fetches live COVID-19 data from:


### Transform
- Selects relevant columns
- Cleans missing values
- Aggregates global statistics

### Load
- Saves data into:
- `covid_stats` table
- `covid_summary` table
- Exports CSV files

---

## Dashboard Features

- Reads data from SQLite database
- Displays global COVID summary
- Shows **Top 10 countries by total cases**
- Uses Matplotlib for visualization

---

## How to Run the Project

### 1. Install dependencies
```bash
pip install pandas requests matplotlib


### Run the ETL pipeline
python etl_pipeline.py

### Run the dashboard
python dashboard.py
