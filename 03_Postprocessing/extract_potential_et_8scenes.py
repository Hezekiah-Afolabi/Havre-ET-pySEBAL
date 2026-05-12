from osgeo import gdal
import pandas as pd
from pathlib import Path

field_x = 588498
field_y = 5372733
base_dir = Path(r"C:\Users\hezekiahafolabi\Havre_ET_Project\SEBAL_Output_FullScene")

all_scenes = [
    '2024-06-06',
    '2024-07-24',
    '2024-08-25',
    '2024-09-27',
    '2025-06-10',
    '2025-07-11',
    '2025-08-13',
    '2025-09-21',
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

print("EXTRACTING POTENTIAL ET FROM ALL 8 SCENES")
print("="*80)

for date in all_scenes:
    scene_dir = base_dir / date / "Output_evapotranspiration"
    
    if not scene_dir.exists():
        print(f"{date}: Directory not found - SKIPPING")
        continue
    
    etpot_files = list(scene_dir.glob("*ETpot_24*.tif"))
    
    if etpot_files:
        etpot = get_pixel(etpot_files[0], field_x, field_y)
        
        results.append({
            'Date': date,
            'ETpot_pySEBAL': round(etpot, 3),
        })
        
        print(f"{date}  ETpot: {etpot:5.2f} mm/day")
    else:
        print(f"{date}: ETpot file not found")

df = pd.DataFrame(results)

output_csv = r"C:\Users\hezekiahafolabi\Havre_ET_Project\pySEBAL_PotentialET_8scenes.csv"
df.to_csv(output_csv, index=False)

print("\n" + "="*80)
print(f"✓ Saved: {output_csv}")
print(f"Total scenes: {len(results)}")
print("="*80)