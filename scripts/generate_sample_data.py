import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import os

def generate_fuel_data(num_rows=200):
    np.random.seed(42)
    sites = ['Riyadh Site A', 'Jeddah Site B', 'Dammam Site C', 'Makkah Site D', 'Madinah Site E']
    vehicles = [f'TRK-{i:03d}' for i in range(1, 21)]  # 20 مركبة

    data = []
    for i in range(num_rows):
        site = np.random.choice(sites)
        vehicle = np.random.choice(vehicles)
        date = datetime(2025, 1, 1) + timedelta(days=np.random.randint(0, 365))
        liters = np.random.uniform(50, 300)
        cost = liters * np.random.uniform(1.79)  
        distance = np.random.uniform(100, 800)
        data.append([date.date(), site, vehicle, round(liters, 2), round(cost, 2), round(distance, 2)])

    df = pd.DataFrame(data, columns=['fuel_date', 'site_name', 'vehicle_id', 'liters_consumed', 'cost_sar', 'distance_km'])
    return df

if __name__ == "__main__":
    os.makedirs('data', exist_ok=True)
    df = generate_fuel_data()
    df.to_excel('data/fuel_data.xlsx', index=False)
    print("Sample fuel data generated: data/fuel_data.xlsx")