import numpy as np
from osgeo import gdal, osr
import os

# Reference file from clipped Landsat
ref_file = r"C:\Users\hezekiahafolabi\Havre_ET_Project\Landsat_Clipped\2024-06-06\LC09_L2SP_039026_20240606_20240612_02_T1_SR_B4.TIF"
ref_ds = gdal.Open(ref_file)
geo_transform = ref_ds.GetGeoTransform()
projection = ref_ds.GetProjection()
x_size = ref_ds.RasterXSize
y_size = ref_ds.RasterYSize
ref_ds = None

print(f"Creating properly sized inputs: {x_size} x {y_size} pixels\n")

def create_raster(filename, value):
    """Create a GeoTIFF with uniform value"""
    if os.path.exists(filename):
        os.remove(filename)
    
    array = np.full((y_size, x_size), value, dtype=np.float32)
    driver = gdal.GetDriverByName('GTiff')
    ds = driver.Create(filename, x_size, y_size, 1, gdal.GDT_Float32)
    ds.SetGeoTransform(geo_transform)
    ds.SetProjection(projection)
    band = ds.GetRasterBand(1)
    band.WriteArray(array)
    band = None
    ds = None

# Meteorological inputs (correct values in proper units)
meteo_dir = r"C:\Users\hezekiahafolabi\Havre_ET_Project\Meteo_Inputs"
print("Creating meteorological files...")
create_raster(f"{meteo_dir}\\Temp_inst.tif", 25.0)      # 25°C
create_raster(f"{meteo_dir}\\Temp_24.tif", 18.0)        # 18°C
create_raster(f"{meteo_dir}\\RH_inst.tif", 40.0)        # 40%
create_raster(f"{meteo_dir}\\RH_24.tif", 55.0)          # 55%
create_raster(f"{meteo_dir}\\Wind_inst.tif", 3.5)       # 3.5 m/s
create_raster(f"{meteo_dir}\\Wind_24.tif", 3.0)         # 3.0 m/s
create_raster(f"{meteo_dir}\\Rs_inst.tif", 800.0)       # 800 W/m²
create_raster(f"{meteo_dir}\\Rs_24.tif", 300.0)         # 300 W/m²
print("✓ Meteorological files")

# Soil inputs (correct values)
soil_dir = r"C:\Users\hezekiahafolabi\Havre_ET_Project\Soil_Inputs"
print("\nCreating soil files...")
create_raster(f"{soil_dir}\\Sat_moisture.tif", 0.45)
create_raster(f"{soil_dir}\\Sat_moisture_sub.tif", 0.43)
create_raster(f"{soil_dir}\\Res_moisture.tif", 0.05)
create_raster(f"{soil_dir}\\Res_moisture_sub.tif", 0.05)
create_raster(f"{soil_dir}\\Field_capacity.tif", 0.30)
create_raster(f"{soil_dir}\\Wilting_point.tif", 0.15)
print("✓ Soil files")

# Clip DEM
print("\nClipping DEM...")
dem_in = r"C:\Users\hezekiahafolabi\Havre_ET_Project\DEM_Havre_full.tif"
dem_out = r"C:\Users\hezekiahafolabi\Havre_ET_Project\DEM_Havre_clipped.tif"

if os.path.exists(dem_out):
    os.remove(dem_out)

# Use same extent as Landsat
gdal.Warp(dem_out, dem_in, 
          xRes=30, yRes=30,  # Match Landsat resolution
          outputBounds=(geo_transform[0], 
                       geo_transform[3] + geo_transform[5] * y_size,
                       geo_transform[0] + geo_transform[1] * x_size,
                       geo_transform[3]),
          dstSRS=projection)
print("✓ DEM clipped")

print("\n" + "="*60)
print("All inputs recreated with correct values and extents!")