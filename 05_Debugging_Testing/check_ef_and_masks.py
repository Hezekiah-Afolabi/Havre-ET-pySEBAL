from osgeo import gdal
import numpy as np
from pathlib import Path

field_x = 588498
field_y = 5372733

output_dir = Path(r"C:\Users\hezekiahafolabi\Havre_ET_Project\SEBAL_Output_FullScene\2024-06-06")

def get_pixel(file_path, x, y):
    ds = gdal.Open(str(file_path))
    band = ds.GetRasterBand(1)
    gt = ds.GetGeoTransform()
    px = int((x - gt[0]) / gt[1])
    py = int((y - gt[3]) / gt[5])
    array = band.ReadAsArray()
    value = array[py, px]
    ds = None
    return value

print(f"Diagnostic check at field ({field_x}, {field_y}):\n")

# Check evaporative fraction
ef_files = list((output_dir / "Output_evapotranspiration").glob("*EFinst*.tif"))
if ef_files:
    ef = get_pixel(ef_files[0], field_x, field_y)
    print(f"Evaporative Fraction (EF): {ef:.3f}")
    print(f"  (Should be 0-1; 0=dry, 1=wet)")

# Check water mask
water_files = list((output_dir / "Output_evapotranspiration").glob("*water_mask*.tif"))
if water_files:
    water = get_pixel(water_files[0], field_x, field_y)
    print(f"\nWater Mask: {water:.0f}")
    print(f"  (0=not water, 1=water)")

# Check soil moisture
sm_files = list((output_dir / "Output_soil_moisture").glob("*RZ_SM*.tif"))
if sm_files:
    sm = get_pixel(sm_files[0], field_x, field_y)
    print(f"\nRoot Zone Soil Moisture: {sm:.3f}")
    print(f"  (Should be 0-1 m³/m³)")

# Check kc
kc_files = list((output_dir / "Output_evapotranspiration").glob("*kc_3*.tif"))
if kc_files:
    kc = get_pixel(kc_files[0], field_x, field_y)
    print(f"\nCrop Coefficient (Kc): {kc:.3f}")
    print(f"  (Should be ~0.4-1.2 for crops)")

print("\n" + "="*60)
print("Analysis:")
print("If EF=0 or SM=0, that explains why Actual ET = 0")
print("Likely cause: Uniform soil inputs don't match field conditions")