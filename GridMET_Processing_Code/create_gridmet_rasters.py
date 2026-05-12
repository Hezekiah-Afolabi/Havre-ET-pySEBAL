import pandas as pd
import numpy as np
from osgeo import gdal
from pathlib import Path
import glob

print("="*80)
print("CREATING SPATIALLY-DISTRIBUTED GRIDMET RASTERS")
print("="*80)

# Load GridMET point data
gridmet_dir = Path(r"C:\Users\hezekiahafolabi\Havre_ET_Project\GridMET_Point_Data")
summary = pd.read_csv(gridmet_dir / "gridmet_summary.csv")

# Output directory for rasters
output_dir = Path(r"C:\Users\hezekiahafolabi\Havre_ET_Project\GridMET_Inputs_Full")
output_dir.mkdir(exist_ok=True)

# Use Landsat scene as template
template_file = glob.glob(r"C:\Users\hezekiahafolabi\Havre_ET_Project\Landsat_Data\2024-06-06\*_SR_B2.TIF")[0]
template = gdal.Open(template_file)
cols = template.RasterXSize
rows = template.RasterYSize
geotransform = template.GetGeoTransform()
projection = template.GetProjection()

print(f"\nTemplate raster: {rows} rows × {cols} cols")
print(f"Creating meteorological rasters for {len(summary)} dates\n")

# Load DEM for spatial variability (temperature lapse rate)
dem_file = r"C:\Users\hezekiahafolabi\Havre_ET_Project\DEM_Havre_resampled.tif"
dem_ds = gdal.Open(dem_file)
dem_array = dem_ds.GetRasterBand(1).ReadAsArray()
dem_ds = None

# Field elevation (approximate from DEM at field location)
field_x = 588498
field_y = 5372733
gt = geotransform
px = int((field_x - gt[0]) / gt[1])
py = int((field_y - gt[3]) / gt[5])
field_elevation = dem_array[py, px]

print(f"Field elevation: {field_elevation:.0f} m")
print(f"DEM range: {dem_array.min():.0f} - {dem_array.max():.0f} m\n")

# Temperature lapse rate: -6.5°C per 1000m elevation
lapse_rate = -6.5 / 1000.0  # K per meter

def create_raster(filename, array, geotransform, projection):
    """Save array as GeoTIFF"""
    driver = gdal.GetDriverByName('GTiff')
    dataset = driver.Create(filename, cols, rows, 1, gdal.GDT_Float32,
                           options=['COMPRESS=LZW', 'TILED=YES'])
    dataset.SetGeoTransform(geotransform)
    dataset.SetProjection(projection)
    band = dataset.GetRasterBand(1)
    band.WriteArray(array)
    band.SetNoDataValue(-9999)
    band.FlushCache()
    dataset = None

# Process each date
for _, row in summary.iterrows():
    date = row['Date']
    date_folder = output_dir / date
    date_folder.mkdir(exist_ok=True)
    
    print(f"Processing {date}...")
    
    # GridMET values at field location
    tmax_field = row['Tmax_K']
    tmin_field = row['Tmin_K']
    wind_field = row['Wind_ms']
    rad_field = row['Radiation_Wm2']
    rhmax_field = row['RH_max_%']
    rhmin_field = row['RH_min_%']
    
    # Calculate average temperature and humidity
    tavg_field = (tmax_field + tmin_field) / 2.0
    rhavg_field = (rhmax_field + rhmin_field) / 2.0
    
    # Create spatially-varying temperature based on elevation
    # T(elevation) = T(field) + lapse_rate * (elevation - field_elevation)
    elevation_diff = dem_array - field_elevation
    temp_inst = tavg_field + (lapse_rate * elevation_diff)
    temp_24 = temp_inst.copy()  # Use same for daily
    
    # Create spatially-varying humidity (increases with elevation/cooler temps)
    # Simple model: RH increases ~5% per 500m elevation gain
    rh_gradient = 5.0 / 500.0  # % per meter
    rh_inst = rhavg_field + (rh_gradient * elevation_diff)
    rh_inst = np.clip(rh_inst, 5, 99)  # Keep within reasonable bounds
    rh_24 = rh_inst.copy()
    
    # Wind and radiation: less spatial variability, use uniform
    wind_inst = np.full((rows, cols), wind_field, dtype=np.float32)
    wind_24 = wind_inst.copy()
    rs_inst = np.full((rows, cols), rad_field, dtype=np.float32)
    rs_24 = rs_inst.copy()
    
    # Convert temperatures from K to °C for pySEBAL
    temp_inst_c = temp_inst - 273.15
    temp_24_c = temp_24 - 273.15
    
    # Save all rasters
    create_raster(str(date_folder / "Temp_inst.tif"), temp_inst_c, geotransform, projection)
    create_raster(str(date_folder / "Temp_24.tif"), temp_24_c, geotransform, projection)
    create_raster(str(date_folder / "RH_inst.tif"), rh_inst, geotransform, projection)
    create_raster(str(date_folder / "RH_24.tif"), rh_24, geotransform, projection)
    create_raster(str(date_folder / "Wind_inst.tif"), wind_inst, geotransform, projection)
    create_raster(str(date_folder / "Wind_24.tif"), wind_24, geotransform, projection)
    create_raster(str(date_folder / "Rs_inst.tif"), rs_inst, geotransform, projection)
    create_raster(str(date_folder / "Rs_24.tif"), rs_24, geotransform, projection)
    
    print(f"  ✓ Temperature: {temp_inst_c.min():.1f} to {temp_inst_c.max():.1f} °C (varies with elevation!)")
    print(f"  ✓ Humidity: {rh_inst.min():.1f} to {rh_inst.max():.1f} % (varies with elevation!)")
    print(f"  ✓ Wind: {wind_field:.1f} m/s (uniform)")
    print(f"  ✓ Radiation: {rad_field:.1f} W/m² (uniform)")

print("\n" + "="*80)
print("RASTER CREATION COMPLETE!")
print("="*80)
print(f"\n✓ All meteorological inputs saved to: {output_dir}")
print(f"\nKey improvements over uniform inputs:")
print("  - Temperature varies with elevation (lapse rate)")
print("  - Humidity varies with elevation")
print("  - Actual radiation values (not 850 W/m²!)")
print("  - Scene-specific values for each date")
print("\nNext step: Update Excel config and rerun pySEBAL")
print("="*80)

"""
Create spatially-distributed GridMET rasters for pySEBAL
Author: Hezekiah Afolabi
"""

import numpy as np
import rasterio
from rasterio.transform import from_bounds
import pandas as pd
from pathlib import Path

# Paths
GRIDMET_CSV = r"C:\Users\hezekiahafolabi\Havre_ET_Project\GridMET_Point_Data\gridmet_point_data.csv"
DEM_FILE = r"C:\Users\hezekiahafolabi\Havre_ET_Project\DEM_Havre_resampled.tif"
OUTPUT_DIR = Path(r"C:\Users\hezekiahafolabi\Havre_ET_Project\GridMET_Inputs_Full")

# Constants
LAPSE_RATE = -0.0065  # Temperature lapse rate (K/m)

def calculate_instantaneous_values(tmin, tmax, rmin, rmax, hour=10.5):
    """Calculate instantaneous values at Landsat overpass time"""
    # Temperature: sinusoidal interpolation
    temp_inst = tmin + (tmax - tmin) * np.sin(np.pi * (hour - 6) / 14)
    
    # Humidity: inverse of temperature pattern
    rh_inst = rmax - (rmax - rmin) * np.sin(np.pi * (hour - 6) / 14)
    
    return temp_inst, rh_inst

def create_rasters_for_date(row, dem_array, dem_profile):
    """Create full-scene rasters for one date"""
    
    date = row['date']
    date_dir = OUTPUT_DIR / date
    date_dir.mkdir(parents=True, exist_ok=True)
    
    print(f"Processing {date}...")
    
    # Calculate instantaneous values
    temp_inst, rh_inst = calculate_instantaneous_values(
        row['tmmn'], row['tmmx'], row['rmin'], row['rmax']
    )
    
    # Daily average values
    temp_24 = (row['tmmn'] + row['tmmx']) / 2
    rh_24 = (row['rmin'] + row['rmax']) / 2
    
    # Get DEM elevation (meters)
    dem_elevation = dem_array.astype(float)
    reference_elevation = np.mean(dem_elevation[~np.isnan(dem_elevation)])
    
    # Temperature with elevation lapse rate
    temp_inst_array = temp_inst + LAPSE_RATE * (dem_elevation - reference_elevation)
    temp_24_array = temp_24 + LAPSE_RATE * (dem_elevation - reference_elevation)
    
    # Humidity: inverse elevation gradient (drier at higher elevations)
    elevation_diff = (dem_elevation - reference_elevation) / 1000.0  # km
    rh_inst_array = rh_inst - 5 * elevation_diff
    rh_24_array = rh_24 - 5 * elevation_diff
    
    # Clip humidity to valid range
    rh_inst_array = np.clip(rh_inst_array, 0, 100)
    rh_24_array = np.clip(rh_24_array, 0, 100)
    
    # Wind and radiation: spatially uniform
    wind_array = np.full_like(dem_elevation, row['vs'])
    srad_array = np.full_like(dem_elevation, row['srad'])
    
    # Save rasters
    rasters = {
        'Temp_inst.tif': temp_inst_array,
        'Temp_24.tif': temp_24_array,
        'RH_inst.tif': rh_inst_array,
        'RH_24.tif': rh_24_array,
        'Wind_inst.tif': wind_array,
        'Wind_24.tif': wind_array,
        'Rs_inst.tif': srad_array,
        'Rs_24.tif': srad_array
    }
    
    for filename, array in rasters.items():
        output_path = date_dir / filename
        with rasterio.open(output_path, 'w', **dem_profile) as dst:
            dst.write(array, 1)
    
    print(f"  Created 8 rasters in {date_dir}")

def main():
    """Main processing"""
    
    print("="*80)
    print("GRIDMET RASTER GENERATION")
    print("="*80)
    
    # Read GridMET point data
    df = pd.read_csv(GRIDMET_CSV)
    print(f"Loaded {len(df)} dates from {GRIDMET_CSV}")
    
    # Read DEM
    with rasterio.open(DEM_FILE) as src:
        dem_array = src.read(1)
        dem_profile = src.profile.copy()
    
    print(f"DEM shape: {dem_array.shape}")
    print()
    
    # Process each date
    for idx, row in df.iterrows():
        create_rasters_for_date(row, dem_array, dem_profile)
    
    print()
    print("="*80)
    print("COMPLETE")
    print(f"Output: {OUTPUT_DIR}")
    print("="*80)

if __name__ == "__main__":
    main()