from osgeo import gdal
import numpy as np
from pathlib import Path

# Field coordinates
field_x = 588498
field_y = 5372733

output_dir = Path(r"C:\Users\hezekiahafolabi\Havre_ET_Project\SEBAL_Output_FullScene\2024-06-06")

def get_pixel_value(file_path, x, y):
    """Extract pixel value at coordinates"""
    ds = gdal.Open(str(file_path))
    band = ds.GetRasterBand(1)
    gt = ds.GetGeoTransform()
    px = int((x - gt[0]) / gt[1])
    py = int((y - gt[3]) / gt[5])
    array = band.ReadAsArray()
    value = array[py, px]
    ds = None
    return value

print(f"Checking outputs at field location ({field_x}, {field_y}):\n")

# Check key outputs
checks = [
    ('Output_evapotranspiration', 'ETact_24', 'Actual ET (mm/day)'),
    ('Output_evapotranspiration', 'ETpot_24', 'Potential ET (mm/day)'),
    ('Output_vegetation', 'NDVI', 'NDVI'),
    ('Output_vegetation', 'surface_temp', 'Surface Temp (K)'),
    ('Output_energy_balance', 'Rn_inst', 'Net Radiation (W/m2)'),
    ('Output_energy_balance', 'H_inst', 'Sensible Heat (W/m2)'),
]

for folder, pattern, description in checks:
    folder_path = output_dir / folder
    files = list(folder_path.glob(f"*{pattern}*.tif"))
    if files:
        value = get_pixel_value(files[0], field_x, field_y)
        print(f"{description:30s}: {value:10.3f}")

print("\n" + "="*60)
print("If NDVI and Temp are valid but ET=0, check:")
print("- Water mask (is field classified as water?)")
print("- QA mask (is field being masked for quality?)")