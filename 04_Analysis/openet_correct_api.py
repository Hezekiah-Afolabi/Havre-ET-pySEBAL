import requests
import pandas as pd
from datetime import datetime, timedelta

lat = 48.50
lon = -109.80

dates = ['2024-06-06', '2025-07-11', '2025-08-13']

print("Querying OpenET API (correct endpoint)...")
print("="*60)

# Based on API docs, try the raster endpoint
base_url = "https://openet-api.org/raster/timeseries/point"

for date in dates:
    # Create date range (same day)
    start_date = date
    end_date = date
    
    # Payload as JSON (POST request)
    payload = {
        "geometry": {
            "type": "Point",
            "coordinates": [lon, lat]  # [longitude, latitude]
        },
        "start_date": start_date,
        "end_date": end_date,
        "variables": ["et"],
        "model": "ensemble"
    }
    
    try:
        response = requests.post(base_url, json=payload, timeout=30)
        
        print(f"\n{date}:")
        print(f"  Status: {response.status_code}")
        
        if response.status_code == 200:
            data = response.json()
            print(f"  Data: {data}")
        else:
            print(f"  Error: {response.text[:300]}")
            
    except Exception as e:
        print(f"\n{date}: Error - {e}")

print("\n" + "="*60)