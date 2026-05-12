from osgeo import gdal
import os
from pathlib import Path

# Field center coordinates
lat = 48.50147466261963
lon = -109.80196693590393

# Create a bounding box (0.01 degrees buffer ~ 1 km square field)
buffer = 0.01
minx = lon - buffer
maxx = lon + buffer
miny = lat - buffer
maxy = lat + buffer

print(f"Field bounds: {minx}, {miny}, {maxx}, {maxy}")

# Base directory
landsat_dir = Path(r"C:\Users\hezekiahafolabi\Havre_ET_Project\Landsat_Data")
output_dir = Path(r"C:\Users\hezekiahafolabi\Havre_ET_Project\Landsat_Clipped")
output_dir.mkdir(exist_ok=True)

# Scene dates
dates = ['2024-06-06', '2024-07-24', '2024-08-25', '2024-09-27',
         '2025-06-10', '2025-07-11', '2025-08-13', '2025-09-21']

for date in dates:
    print(f"\nProcessing {date}...")
    scene_dir = landsat_dir / date
    output_scene_dir = output_dir / date
    output_scene_dir.mkdir(exist_ok=True)
    
    # Find all TIF files
    tif_files = list(scene_dir.glob("*.TIF"))
    
    for tif_file in tif_files:
        output_file = output_scene_dir / tif_file.name
        
        print(f"  Clipping {tif_file.name}...")
        
        # Use gdal.Warp to clip
        gdal.Warp(
            str(output_file),
            str(tif_file),
            outputBounds=(minx, miny, maxx, maxy),
            dstNodata=-9999
        )
    
    print(f"  Completed {date}: {len(tif_files)} files clipped")

print("\nAll scenes clipped successfully!")