import pandas as pd
import requests
from sqlalchemy import create_engine, text
from datetime import datetime


SQL_SERVER = "sqlserver"
SQL_USER = "sa"
SQL_PASSWORD = "FleetPass2026"


master_conn_str = f"mssql+pyodbc://{SQL_USER}:{SQL_PASSWORD}@{SQL_SERVER}:1433/master?driver=ODBC+Driver+18+for+SQL+Server&TrustServerCertificate=yes"
master_engine = create_engine(master_conn_str)

def create_database():
    """إنشاء قاعدة بيانات المشروع إذا لم تكن موجودة."""
    with master_engine.connect() as conn:
        conn = conn.execution_options(isolation_level="AUTOCOMMIT")
        conn.execute(text("IF DB_ID('FleetDW') IS NULL CREATE DATABASE FleetDW;"))


fleetdw_conn_str = f"mssql+pyodbc://{SQL_USER}:{SQL_PASSWORD}@{SQL_SERVER}:1433/FleetDW?driver=ODBC+Driver+18+for+SQL+Server&TrustServerCertificate=yes"
engine = create_engine(fleetdw_conn_str)

def ingest_fuel_data():
    print("Reading fuel data from Excel...")
    df = pd.read_excel('data/fuel_data.xlsx')
    df['_loaded_at'] = datetime.now()
    
    df.to_sql('fuel_raw', engine, schema='bronze', if_exists='replace', index=False)
    print(f"Loaded {len(df)} rows into bronze.fuel_raw")

def ingest_weather_data():
    print("Fetching weather data from API...")
    url = "https://api.open-meteo.com/v1/forecast"
    params = {
        "latitude": 24.7136,
        "longitude": 46.6753,
        "hourly": "temperature_2m,relative_humidity_2m,wind_speed_10m",
        "forecast_days": 1,
        "timezone": "auto"
    }
    response = requests.get(url, params=params)
    response.raise_for_status()
    data = response.json()
    
    hourly = data['hourly']
    df_weather = pd.DataFrame({
        'time': hourly['time'],
        'temperature_c': hourly['temperature_2m'],
        'humidity_pct': hourly['relative_humidity_2m'],
        'wind_speed_kmh': hourly['wind_speed_10m'],
    })
    df_weather['city'] = 'Riyadh'
    df_weather['_loaded_at'] = datetime.now()
    
    
    df_weather.to_sql('weather_raw', engine, schema='bronze', if_exists='replace', index=False)
    print(f"Loaded {len(df_weather)} rows into bronze.weather_raw")

if __name__ == "__main__":
    create_database()
    
    
    with engine.connect() as conn:
        conn = conn.execution_options(isolation_level="AUTOCOMMIT")
        conn.execute(text("IF NOT EXISTS (SELECT * FROM sys.schemas WHERE name = 'bronze') EXEC('CREATE SCHEMA bronze');"))
        
    ingest_fuel_data()
    ingest_weather_data()
    print("Bronze layer ingestion complete.")