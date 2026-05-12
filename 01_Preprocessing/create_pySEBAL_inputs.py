import numpy as np
from osgeo import gdal, osr
from pathlib import Path

# Get reference raster from one clipped scene
ref_file = r"C:\Users\hezekiahafolabi\Havre_ET_Project\Landsat_Clipped\2024-06-06\LC09_L2SP_039026_20240606_20240612_02_T1_SR_B4.TIF"
ref_ds = gdal.Open(ref_file)
geo_transform = ref_ds.GetGeoTransform()
projection = ref_ds.GetProjection()
x_size = ref_ds.RasterXSize
y_size = ref_ds.RasterYSize
ref_ds = None

print(f"Creating meteorological and soil inputs...")
print(f"Grid size: {x_size} x {y_size} pixels\n")

# Output directory
meteo_dir = Path(r"C:\Users\hezekiahafolabi\Havre_ET_Project\Meteo_Inputs")
soil_dir = Path(r"C:\Users\hezekiahafolabi\Havre_ET_Project\Soil_Inputs")
meteo_dir.mkdir(exist_ok=True)
soil_dir.mkdir(exist_ok=True)

def create_raster(filename, array, nodata_value=None):
    """Create a GeoTIFF raster"""
    driver = gdal.GetDriverByName('GTiff')
    ds = driver.Create(filename, x_size, y_size, 1, gdal.GDT_Float32)
    ds.SetGeoTransform(geo_transform)
    ds.SetProjection(projection)
    band = ds.GetRasterBand(1)
    band.WriteArray(array)
    if nodata_value is not None:
        band.SetNoDataValue(nodata_value)
    band = None
    ds = None

# METEOROLOGICAL DATA (Summer average estimates for Havre, MT)
print("Creating meteorological inputs...")

# Temperature (Celsius) - Summer averages
temp_inst = np.full((y_size, x_size), 25.0)  # 25°C at midday
temp_24 = np.full((y_size, x_size), 18.0)     # 18°C daily average

# Relative Humidity (%) - Semi-arid climate
rh_inst = np.full((y_size, x_size), 40.0)     # 40% at midday
rh_24 = np.full((y_size, x_size), 55.0)       # 55% daily average

# Wind speed (m/s)
wind_inst = np.full((y_size, x_size), 3.5)    # 3.5 m/s instantaneous
wind_24 = np.full((y_size, x_size), 3.0)      # 3.0 m/s daily average

# Solar radiation (W/m²)
rs_inst = np.full((y_size, x_size), 800.0)    # 800 W/m² instantaneous
rs_24 = np.full((y_size, x_size), 300.0)      # 300 W/m² daily average

# Create meteo files
create_raster(str(meteo_dir / "Temp_inst.tif"), temp_inst)
create_raster(str(meteo_dir / "Temp_24.tif"), temp_24)
create_raster(str(meteo_dir / "RH_inst.tif"), rh_inst)
create_raster(str(meteo_dir / "RH_24.tif"), rh_24)
create_raster(str(meteo_dir / "Wind_inst.tif"), wind_inst)
create_raster(str(meteo_dir / "Wind_24.tif"), wind_24)
create_raster(str(meteo_dir / "Rs_inst.tif"), rs_inst)
create_raster(str(meteo_dir / "Rs_24.tif"), rs_24)

print("✓ Meteorological files created\n")

# SOIL DATA (Typical irrigated agricultural soil)
print("Creating soil inputs...")

# Soil moisture parameters (m³/m³)
sat_moisture = np.full((y_size, x_size), 0.45)      # Saturated moisture
sat_moisture_sub = np.full((y_size, x_size), 0.43)  # Subsoil
res_moisture = np.full((y_size, x_size), 0.05)      # Residual moisture
res_moisture_sub = np.full((y_size, x_size), 0.05)  # Subsoil
field_cap = np.full((y_size, x_size), 0.30)         # Field capacity
wilting_pt = np.full((y_size, x_size), 0.15)        # Wilting point

# Create soil files
create_raster(str(soil_dir / "Sat_moisture.tif"), sat_moisture)
create_raster(str(soil_dir / "Sat_moisture_sub.tif"), sat_moisture_sub)
create_raster(str(soil_dir / "Res_moisture.tif"), res_moisture)
create_raster(str(soil_dir / "Res_moisture_sub.tif"), res_moisture_sub)
create_raster(str(soil_dir / "Field_capacity.tif"), field_cap)
create_raster(str(soil_dir / "Wilting_point.tif"), wilting_pt)

print("✓ Soil files created\n")

print("="*60)
print("All input files created successfully!")
print(f"Meteorological inputs: {meteo_dir}")
print(f"Soil inputs: {soil_dir}")