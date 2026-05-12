from osgeo import gdal
import numpy as np
from pathlib import Path
import os

# Get reference from full Landsat scene
ref_file = r"C:\Users\hezekiahafolabi\Havre_ET_Project\Landsat_Data\2024-06-06\LC09_L2SP_039026_20240606_20240612_02_T1_SR_B4.TIF"

print("Reading reference file dimensions...")
ref_ds = gdal.Open(ref_file)
geo_transform = ref_ds.GetGeoTransform()
projection = ref_ds.GetProjection()
x_size = ref_ds.RasterXSize
y_size = ref_ds.RasterYSize
ref_ds = None

print(f"Full scene dimensions: {x_size} × {y_size} pixels")
print(f"This will create files of ~{(x_size * y_size * 4) / (1024**2):.1f} MB each\n")

def create_raster(filename, value):
    """Create a GeoTIFF with uniform value"""
    if os.path.exists(filename):
        os.remove(filename)
    
    print(f"  Creating {os.path.basename(filename)} = {value}...", end="")
    array = np.full((y_size, x_size), value, dtype=np.float32)
    driver = gdal.GetDriverByName('GTiff')
    ds = driver.Create(filename, x_size, y_size, 1, gdal.GDT_Float32, 
                      options=['COMPRESS=LZW', 'TILED=YES'])
    ds.SetGeoTransform(geo_transform)
    ds.SetProjection(projection)
    band = ds.GetRasterBand(1)
    band.WriteArray(array)
    band.FlushCache()
    band = None
    ds = None
    print(" ✓")

# Create directories
meteo_full_dir = r"C:\Users\hezekiahafolabi\Havre_ET_Project\Meteo_Inputs_Full"
soil_full_dir = r"C:\Users\hezekiahafolabi\Havre_ET_Project\Soil_Inputs_Full"
Path(meteo_full_dir).mkdir(exist_ok=True)
Path(soil_full_dir).mkdir(exist_ok=True)

# Meteorological inputs
print("Creating full-extent meteorological files...")
create_raster(f"{meteo_full_dir}\\Temp_inst.tif", 25.0)
create_raster(f"{meteo_full_dir}\\Temp_24.tif", 18.0)
create_raster(f"{meteo_full_dir}\\RH_inst.tif", 40.0)
create_raster(f"{meteo_full_dir}\\RH_24.tif", 55.0)
create_raster(f"{meteo_full_dir}\\Wind_inst.tif", 3.5)
create_raster(f"{meteo_full_dir}\\Wind_24.tif", 3.0)
create_raster(f"{meteo_full_dir}\\Rs_inst.tif", 800.0)
create_raster(f"{meteo_full_dir}\\Rs_24.tif", 300.0)

# Soil inputs
print("\nCreating full-extent soil files...")
create_raster(f"{soil_full_dir}\\Sat_moisture.tif", 0.45)
create_raster(f"{soil_full_dir}\\Sat_moisture_sub.tif", 0.43)
create_raster(f"{soil_full_dir}\\Res_moisture.tif", 0.05)
create_raster(f"{soil_full_dir}\\Res_moisture_sub.tif", 0.05)
create_raster(f"{soil_full_dir}\\Field_capacity.tif", 0.30)
create_raster(f"{soil_full_dir}\\Wilting_point.tif", 0.15)

print("\n" + "="*60)
print("Full-extent inputs created successfully!")
print(f"Meteorological: {meteo_full_dir}")
print(f"Soil: {soil_full_dir}")