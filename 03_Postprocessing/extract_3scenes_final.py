from osgeo import gdal
import pandas as pd
from pathlib import Path

field_x = 588498
field_y = 5372733
base_dir = Path(r"C:\Users\hezekiahafolabi\Havre_ET_Project\SEBAL_Output_FullScene")

working_scenes = [
    '2024-06-06',
    '2025-07-11',
    '2025-08-13',
]

def get_pixel(filepath, x, y):
    ds = gdal.Open(str(filepath))
    gt = ds.GetGeoTransform()
    px = int((x - gt[0]) / gt[1])
    py = int((y - gt[3]) / gt[5])
    val = ds.GetRasterBand(1).ReadAsArray()[py, px]
    ds = None
    return val

results = []

print("EXTRACTING ACTUAL ET FROM 3 WORKING SCENES")
print("="*80)

for date in working_scenes:
    scene_dir = base_dir / date / "Output_evapotranspiration"
    
    etact = get_pixel(list(scene_dir.glob("*ETact_24*.tif"))[0], field_x, field_y)
    etpot = get_pixel(list(scene_dir.glob("*ETpot_24*.tif"))[0], field_x, field_y)
    etref = get_pixel(list(scene_dir.glob("*ETref_24*.tif"))[0], field_x, field_y)
    
    kc_files = list(scene_dir.glob("*kc*.tif"))
    kc = get_pixel(kc_files[0], field_x, field_y) if kc_files else etact/etref if etref > 0 else 0
    
    results.append({
        'Date': date,
        'ETact_pySEBAL': round(etact, 3),
        'ETpot_pySEBAL': round(etpot, 3),
        'ETref_pySEBAL': round(etref, 3),
        'Kc_pySEBAL': round(kc, 3),
    })
    
    print(f"{date}  ETact: {etact:5.2f} mm/day  Kc: {kc:5.3f}")

df = pd.DataFrame(results)

output_csv = r"C:\Users\hezekiahafolabi\Havre_ET_Project\pySEBAL_ActualET_3scenes.csv"
df.to_csv(output_csv, index=False)

print("\n" + "="*80)
print(f"✓ Saved: {output_csv}")
print("="*80)