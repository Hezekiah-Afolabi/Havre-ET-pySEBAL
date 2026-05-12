from osgeo import gdal
import numpy as np
from pathlib import Path

field_x = 588498
field_y = 5372733

scene_dir = Path(r"C:\Users\hezekiahafolabi\Havre_ET_Project\SEBAL_Output_FullScene\2024-08-25\Output_energy_balance")

def get_pixel(file_path, x, y):
    ds = gdal.Open(str(file_path))
    band = ds.GetRasterBand(1)
    gt = ds.GetGeoTransform()
    px = int((x - gt[0]) / gt[1])
    py = int((y - gt[3]) / gt[5])
    val = band.ReadAsArray()[py, px]
    ds = None
    return val

# Check H and LE coverage
h_file = list(scene_dir.glob("*h_inst*.tif"))[0]
ds = gdal.Open(str(h_file))
array = ds.GetRasterBand(1).ReadAsArray()
valid_count = np.sum(array > -9000)
total = array.size

print(f"Scene 4 (2024-08-25) Analysis:")
print(f"  H_inst valid pixels: {valid_count:,} / {total:,} ({valid_count/total*100:.1f}%)")

# Check field specifically
h_field = get_pixel(h_file, field_x, field_y)
print(f"  Field H_inst: {h_field:.2f}")

# Check surface temp at field
surf_temp_file = Path(r"C:\Users\hezekiahafolabi\Havre_ET_Project\SEBAL_Output_FullScene\2024-08-25\Output_vegetation").glob("*surface_temp_sharpened*.tif")
surf_temp_file = list(surf_temp_file)[0]
surf_temp = get_pixel(surf_temp_file, field_x, field_y)
print(f"  Field surface temp: {surf_temp:.1f}K ({surf_temp-273.15:.1f}°C)")
print(f"  Hot anchor: 316.7K")

if surf_temp > 316.7:
    print(f"\n  ⚠ Field ({surf_temp:.1f}K) is HOTTER than hot anchor (316.7K)!")
    print(f"  Temperature difference: {surf_temp - 316.7:.1f}K")

ds = None