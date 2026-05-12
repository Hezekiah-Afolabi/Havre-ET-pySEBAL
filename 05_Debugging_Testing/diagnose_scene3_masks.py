from osgeo import gdal
from pathlib import Path

field_x = 588498
field_y = 5372733

scene_dir = Path(r"C:\Users\hezekiahafolabi\Havre_ET_Project\SEBAL_Output_FullScene\2024-07-24")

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

print("Diagnosing why field has nodata in 2024-07-24:\n")
print("="*60)

# Check all intermediate outputs
checks = [
    ("QA Mask", "Output_cloud_masked", "*quality_mask*.tif", "0=good, 1=masked"),
    ("Water Mask", "Output_soil_moisture", "*water_mask*.tif", "0=land, 1=water"),
    ("NDVI", "Output_vegetation", "*ndvi*.tif", "typical: 0.2-0.8"),
    ("Surface Temp", "Output_vegetation", "*surface_temp*.tif", "Kelvin"),
    ("EF_inst", "Output_energy_balance", "*EFinst*.tif", "0-1"),
    ("LE_inst", "Output_energy_balance", "*LEinst*.tif", "W/m²"),
    ("H_inst", "Output_energy_balance", "*H_inst*.tif", "W/m²"),
    ("ETact", "Output_evapotranspiration", "*ETact*.tif", "mm/day"),
]

for name, subdir, pattern, desc in checks:
    files = list((scene_dir / subdir).glob(pattern))
    if files:
        try:
            val = get_pixel(files[0], field_x, field_y)
            status = "✓" if val > -9000 else "✗ NODATA"
            print(f"{name:20s} {val:10.2f}  {status}  ({desc})")
        except:
            print(f"{name:20s} {'ERROR':>10s}  ✗")
    else:
        print(f"{name:20s} {'NOT FOUND':>10s}  ✗")

print("="*60)