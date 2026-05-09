import requests
import pandas as pd
import json

# Field coordinates
lat = 48.50
lon = -109.80

# Dates we need
dates = ['2024-06-06', '2025-07-11', '2025-08-13']

print("Accessing OpenET API for field location...")
print(f"Coordinates: {lat}°N, {lon}°W")
print(f"Dates: {dates}")
print("="*60)

# OpenET Raster API endpoint
# Documentation: https://openet.dri.edu/raster/docs

base_url = "https://openetdata.org/api/raster/timeseries/point"

results = []

for date in dates:
    params = {
        'latitude': lat,
        'longitude': lon,
        'start_date': date,
        'end_date': date,
        'variable': 'et',  # Actual ET
        'model': 'ensemble',  # Use ensemble mean
        'units': 'mm'
    }
    
    try:
        response = requests.get(base_url, params=params)
        
        if response.status_code == 200:
            data = response.json()
            print(f"{date}: {data}")
        else:
            print(f"{date}: Error {response.status_code}")
            print(f"  Response: {response.text[:200]}")
    
    except Exception as e:
        print(f"{date}: Error - {e}")

print("\n" + "="*60)