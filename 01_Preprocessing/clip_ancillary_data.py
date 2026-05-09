from osgeo import gdal
from pathlib import Path

# Get reference from one clipped Landsat scene
ref_file = r"C:\Users\hezekiahafolabi\Havre_ET_Project\Landsat_Clipped\2024-06-06\LC09_L2SP_039026_20240606_20240612_02_T1_SR_B4.TIF"

# Field center in UTM
field_x = 588498
field_y = 5372733
buffer = 1000
minx = field_x - buffer
maxx = field_x + buffer
miny = field_y - buffer
maxy = field_y + buffer

print(f"Clipping ancillary data to match Landsat extent...")
print(f"Bounds: {minx}, {miny}, {maxx}, {maxy}\n")

# Clip DEM
print("Clipping DEM...")
dem_in = r"C:\Users\hezekiahafolabi\Havre_ET_Project\DEM_Havre_full.tif"
dem_out = r"C:\Users\hezekiahafolabi\Havre_ET_Project\DEM_Havre_clipped.tif"
gdal.Warp(dem_out, dem_in, outputBounds=(minx, miny, maxx, maxy))
print(f"  ✓ {dem_out}")

# Clip meteorological files
meteo_dir = Path(r"C:\Users\hezekiahafolabi\Havre_ET_Project\Meteo_Inputs")
meteo_files = list(meteo_dir.glob("*.tif"))

print("\nClipping meteorological files...")
for meteo_file in meteo_files:
    gdal.Warp(str(meteo_file), str(meteo_file), outputBounds=(minx, miny, maxx, maxy))
    print(f"  ✓ {meteo_file.name}")

# Clip soil files  
soil_dir = Path(r"C:\Users\hezekiahafolabi\Havre_ET_Project\Soil_Inputs")
soil_files = list(soil_dir.glob("*.tif"))

print("\nClipping soil files...")
for soil_file in soil_files:
    gdal.Warp(str(soil_file), str(soil_file), outputBounds=(minx, miny, maxx, maxy))
    print(f"  ✓ {soil_file.name}")

print("\n" + "="*60)
print("All ancillary data clipped to match Landsat extent!")