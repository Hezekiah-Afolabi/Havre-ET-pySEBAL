from osgeo import gdal
from pathlib import Path

field_x = 588498
field_y = 5372733

output_dir = Path(r"C:\Users\hezekiahafolabi\Havre_ET_Project\SEBAL_Output_FullScene\2024-07-24")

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

print(f"Scene 3 (2024-07-24) Results at Field:\n")

etpot_file = list((output_dir / "Output_evapotranspiration").glob("*ETpot_24*.tif"))[0]
etact_file = list((output_dir / "Output_evapotranspiration").glob("*ETact_24*.tif"))[0]

etpot = get_pixel(etpot_file, field_x, field_y)
etact = get_pixel(etact_file, field_x, field_y)

print("="*60)
if etact > 0 and etact < 9000:
    print("✓ SUCCESS! Scene 3 now works!")
    print(f"  Actual ET:    {etact:.2f} mm/day")
    print(f"  Potential ET: {etpot:.2f} mm/day")
else:
    print(f"✗ Still failed - ETact = {etact:.2f}")
print("="*60)