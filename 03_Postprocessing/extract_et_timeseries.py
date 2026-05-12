from osgeo import gdal
import numpy as np
from pathlib import Path
import pandas as pd

field_x = 588498
field_y = 5372733

base_dir = Path(r"C:\Users\hezekiahafolabi\Havre_ET_Project\SEBAL_Output_FullScene")

scenes = [
    ('2024-06-06', 'Summer 2024'),
    ('2024-07-24', 'Summer 2024'),
    ('2024-08-25', 'Summer 2024'),
    ('2024-09-27', 'Summer 2024'),
    ('2025-06-10', 'Summer 2025'),
    ('2025-07-11', 'Summer 2025'),
    ('2025-08-13', 'Summer 2025'),
    ('2025-09-21', 'Summer 2025'),
]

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

results = []

print("Extracting ET values from all scenes...\n")
print("="*80)

for date, season in scenes:
    scene_dir = base_dir / date / "Output_evapotranspiration"
    
    # Find files
    etact_files = list(scene_dir.glob("*ETact_24*.tif"))
    etpot_files = list(scene_dir.glob("*ETpot_24*.tif"))
    etref_files = list(scene_dir.glob("*ETref_24*.tif"))
    kc_files = list(scene_dir.glob("*kc_*.tif"))
    
    if etact_files and etpot_files:
        etact = get_pixel(etact_files[0], field_x, field_y)
        etpot = get_pixel(etpot_files[0], field_x, field_y)
        etref = get_pixel(etref_files[0], field_x, field_y)
        kc = get_pixel(kc_files[0], field_x, field_y) if kc_files else 0
        
        results.append({
            'Date': date,
            'Season': season,
            'ETact (mm/day)': etact,
            'ETpot (mm/day)': etpot,
            'ETref (mm/day)': etref,
            'Kc': kc,
            'Water Stress (%)': (1 - etact/etpot)*100 if etpot > 0 else 0
        })
        
        print(f"{date}  ETact: {etact:5.2f} mm/day  ETpot: {etpot:5.2f} mm/day  Kc: {kc:5.3f}")
    else:
        print(f"{date}  MISSING FILES")

print("="*80)

# Create DataFrame
df = pd.DataFrame(results)

# Save to CSV
output_csv = r"C:\Users\hezekiahafolabi\Havre_ET_Project\pySEBAL_ET_Results.csv"
df.to_csv(output_csv, index=False)

print(f"\n✓ Results saved to: {output_csv}")

# Summary statistics
print("\n" + "="*80)
print("SUMMARY STATISTICS:")
print("="*80)
print(f"Mean Actual ET:     {df['ETact (mm/day)'].mean():.2f} mm/day")
print(f"Mean Potential ET:  {df['ETpot (mm/day)'].mean():.2f} mm/day")
print(f"Mean Kc:            {df['Kc'].mean():.3f}")
print(f"Mean Water Stress:  {df['Water Stress (%)'].mean():.1f}%")
print("\n2024 Season Average: {:.2f} mm/day".format(df[df['Season']=='Summer 2024']['ETact (mm/day)'].mean()))
print("2025 Season Average: {:.2f} mm/day".format(df[df['Season']=='Summer 2025']['ETact (mm/day)'].mean()))
print("="*80)