import requests
import pandas as pd

# ENTER YOUR API KEY HERE after registering
YOUR_API_KEY = "b4e20606465c48cf375c925d316194a7"  # Replace with actual key from openet-api.org

lat = 48.50
lon = -109.80

dates_to_query = [
    ('2024-06-06', '2024-06-06'),
    ('2025-07-11', '2025-07-11'),
    ('2025-08-13', '2025-08-13'),
]

header = {"Authorization": YOUR_API_KEY}

results = []

print("Querying OpenET with API key...")
print("="*60)

for start_date, end_date in dates_to_query:
    args = {
        "date_range": [start_date, end_date],
        "interval": "daily",
        "geometry": [lon, lat],  # [longitude, latitude]
        "model": "ensemble",
        "variable": "et",
        "reference_et": "gridMET",
        "units": "mm",
        "file_format": "json"
    }
    
    try:
        resp = requests.post(
            headers=header,
            json=args,
            url="https://openet-api.org/raster/timeseries/point",
            timeout=30
        )
        
        print(f"\n{start_date}:")
        print(f"  Status: {resp.status_code}")
        
        if resp.status_code == 200:
            data = resp.json()
            print(f"  Data: {data}")
            results.append({
                'Date': start_date,
                'ETact_OpenET': data  # Will extract actual value once we see response structure
            })
        else:
            print(f"  Error: {resp.text}")
            
    except Exception as e:
        print(f"  Error: {e}")

print("\n" + "="*60)