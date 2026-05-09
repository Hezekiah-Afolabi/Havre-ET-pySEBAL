from osgeo import gdal
from pathlib import Path

field_x = 588498
field_y = 5372733
base_dir = Path(r"C:\Users\hezekiahafolabi\Havre_ET_Project\SEBAL_Output_FullScene")

all_scenes = [
    ('2024-06-06', 'WORKING'),
    ('2024-07-24', 'FAILED - too hot'),
    ('2024-08-25', 'TESTED'),
    ('2024-09-27', 'TESTED'),
    ('2025-06-10', 'TESTED'),
    ('2025-07-11', 'WORKING'),
    ('2025-08-13', 'WORKING'),
    ('2025-09-21', 'TESTED'),
]

def get_et(date):
    files = list((base_dir / date / "Output_evapotranspiration").glob("*ETact_24*.tif"))
    if files:
        ds = gdal.Open(str(files[0]))
        gt = ds.GetGeoTransform()
        px = int((field_x - gt[0]) / gt[1])
        py = int((field_y - gt[3]) / gt[5])
        val = ds.GetRasterBand(1).ReadAsArray()[py, px]
        ds = None
        return val
    return -9999

print("FINAL RESULTS - ALL SCENES")
print("="*80)
print(f"{'Date':<12} {'Status':<20} {'ETact (mm/day)':>15}")
print("-"*80)

working_count = 0
for date, status in all_scenes:
    etact = get_et(date)
    
    if etact > 0 and etact < 100:
        result = f"✓ {etact:6.2f}"
        working_count += 1
    else:
        result = "✗ NODATA"
    
    print(f"{date:<12} {status:<20} {result:>15}")

print("="*80)
print(f"Working scenes: {working_count} / 8 ({working_count/8*100:.0f}%)")
print("="*80)