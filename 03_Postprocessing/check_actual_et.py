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

print(f"Final ET Results at Field ({field_x}, {field_y}):\n")

# Get ET values
etpot_file = list((output_dir / "Output_evapotranspiration").glob("*ETpot_24*.tif"))[0]
etact_file = list((output_dir / "Output_evapotranspiration").glob("*ETact_24*.tif"))[0]
etref_file = list((output_dir / "Output_evapotranspiration").glob("*ETref_24*.tif"))[0]
kc_file = list((output_dir / "Output_evapotranspiration").glob("*kc_3*.tif"))[0]

etpot = get_pixel(etpot_file, field_x, field_y)
etact = get_pixel(etact_file, field_x, field_y)
etref = get_pixel(etref_file, field_x, field_y)
kc = get_pixel(kc_file, field_x, field_y)

print("="*60)
print("EVAPOTRANSPIRATION RESULTS:")
print("="*60)
print(f"  Potential ET (ETpot):   {etpot:8.3f} mm/day")
print(f"  Actual ET (ETact):      {etact:8.3f} mm/day")
print(f"  Reference ET (ETref):   {etref:8.3f} mm/day")
print(f"  Crop Coefficient (Kc):  {kc:8.3f}")
print(f"  Water Stress:           {(1 - etact/etpot)*100:8.1f}%")

print("\n" + "="*60)
if etact > 0:
    print("✓ SUCCESS! Actual ET is now calculated!")
    print(f"  Field ET = {etact:.2f} mm/day")
    print(f"  This is {etact/etpot*100:.1f}% of potential ET")
else:
    print("✗ Still zero - needs more debugging")

print("="*60)