import requests
import os

# Havre field coordinates with buffer
lat = 48.50147466261963
lon = -109.80196693590393

# Buffer of ~10km
buffer = 0.1
south = lat - buffer
north = lat + buffer
west = lon - buffer
east = lon + buffer

# OpenTopography API endpoint for SRTM 30m global DEM
url = "https://portal.opentopography.org/API/globaldem"

params = {
    'demtype': 'SRTMGL1',  # SRTM 30m
    'south': south,
    'north': north,
    'west': west,
    'east': east,
    'outputFormat': 'GTiff',
    'API_Key': 'demoapikeyot2022'  # Demo key
}

output_file = r'C:\Users\hezekiahafolabi\Havre_ET_Project\DEM_Havre.tif'

print(f"Downloading DEM from OpenTopography...")
print(f"Bounds: South={south}, North={north}, West={west}, East={east}")

response = requests.get(url, params=params, stream=True)

if response.status_code == 200:
    with open(output_file, 'wb') as f:
        for chunk in response.iter_content(chunk_size=8192):
            f.write(chunk)
    
    size_mb = os.path.getsize(output_file) / (1024 * 1024)
    print(f"DEM downloaded successfully: {output_file}")
    print(f"File size: {size_mb:.2f} MB")
else:
    print(f"Error: {response.status_code}")
    print(response.text)