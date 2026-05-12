from landsatxplore.api import API
from datetime import datetime

# Havre field coordinates
latitude = 48.50147466261963
longitude = -109.80196693590393

# USGS credentials (you'll need to register)
username = 'HezekiahAfolabi'
password = 'Muyiwa@07041991'

# Initialize API
api = API(username, password)

# Search for Landsat 8/9 scenes (summer 2024-2025)
scenes = api.search(
    dataset='landsat_ot_c2_l2',  # Landsat 8/9 Collection 2 Level 2
    latitude=latitude,
    longitude=longitude,
    start_date='2024-05-01',
    end_date='2025-09-30',
    max_cloud_cover=20
)

print(f"Found {len(scenes)} scenes with <20% cloud cover\n")

for scene in scenes[:10]:  # Show first 10
    print(f"Scene ID: {scene['landsat_product_id']}")
    print(f"Date: {scene['acquisition_date']}")
    print(f"Cloud Cover: {scene['cloud_cover']}%")
    print(f"Path/Row: {scene['wrs_path']}/{scene['wrs_row']}")
    print("-" * 50)

api.logout()