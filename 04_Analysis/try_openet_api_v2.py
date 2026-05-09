import requests
import pandas as pd

lat = 48.50
lon = -109.80

dates = ['2024-06-06', '2025-07-11', '2025-08-13']

print("Trying OpenET API endpoints...")
print("="*60)

# Try different possible endpoints
endpoints = [
    "https://openet-api.org/raster/timeseries/point",
    "https://api.openetdata.org/raster/timeseries/point",
    "https://earthengine.openet.org/v1/timeseries",
]

for endpoint in endpoints:
    print(f"\nTrying: {endpoint}")
    
    params = {
        'lat': lat,
        'lon': lon,
        'start': '2024-06-06',
        'end': '2024-06-06',
    }
    
    try:
        response = requests.get(endpoint, params=params, timeout=10)
        print(f"  Status: {response.status_code}")
        if response.status_code != 404:
            print(f"  Response: {response.text[:300]}")
    except Exception as e:
        print(f"  Error: {e}")

print("\n" + "="*60)
print("\nAPI might require authentication or registration.")
print("Alternative: Download data manually from openetdata.org interface")