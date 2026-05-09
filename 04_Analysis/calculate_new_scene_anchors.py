import pandas as pd
from openpyxl import load_workbook
from osgeo import gdal
import numpy as np
import glob

excel_file = r"C:\Users\hezekiahafolabi\Havre_ET_Project\Havre_SEBAL_FullScene_Config.xlsx"

# Maximum safe temperature spread (from working scenes analysis)
MAX_SPREAD = 25.0

new_scenes = [
    (10, '2024-08-02'),
    (11, '2024-08-17'),
]

print("CALCULATING CONSTRAINED ANCHORS FOR NEW SCENES")
print("="*60)

new_anchors = {}

for scene_num, date in new_scenes:
    # Get thermal data
    pattern = rf"C:\Users\hezekiahafolabi\Havre_ET_Project\Landsat_Data\{date}\*_ST_B10.TIF"
    files = glob.glob(pattern)
    
    if files:
        ds = gdal.Open(files[0])
        thermal_raw = ds.GetRasterBand(1).ReadAsArray().astype(np.float32)
        
        T_min = 149.003418
        T_max = 372.999941
        QC_min = 1
        QC_max = 65535
        thermal_k = (thermal_raw - QC_min) * (T_max - T_min) / (QC_max - QC_min) + T_min
        
        valid_mask = (thermal_raw > 0) & (thermal_raw < 65535)
        thermal_valid = thermal_k[valid_mask]
        
        p5 = np.percentile(thermal_valid, 5)
        p95 = np.percentile(thermal_valid, 95)
        median = np.median(thermal_valid)
        
        # Constrained approach: center around median, max spread 25K
        cold = median - (MAX_SPREAD / 2)
        hot = median + (MAX_SPREAD / 2)
        
        # Ensure within scene range
        cold = max(cold, p5)
        hot = min(hot, p95)
        
        # Final constraint
        actual_spread = hot - cold
        if actual_spread > MAX_SPREAD:
            center = (hot + cold) / 2
            cold = center - (MAX_SPREAD / 2)
            hot = center + (MAX_SPREAD / 2)
        
        new_anchors[scene_num] = (cold, hot)
        
        print(f"\nScene {scene_num} ({date}):")
        print(f"  Scene range: {p5:.1f}K to {p95:.1f}K (median: {median:.1f}K)")
        print(f"  Anchors: Cold={cold:.1f}K, Hot={hot:.1f}K")
        print(f"  Spread: {hot-cold:.1f}K ✓")
        
        ds = None

# Update Excel
df = pd.read_excel(excel_file, sheet_name='General_Input')

for scene_num, (cold, hot) in new_anchors.items():
    df.loc[df['Run'] == scene_num, 'ts_dem_cold'] = cold
    df.loc[df['Run'] == scene_num, 'ts_dem_hot'] = hot

# Save
book = load_workbook(excel_file)
del book['General_Input']
book.save(excel_file)

with pd.ExcelWriter(excel_file, engine='openpyxl', mode='a') as writer:
    df.to_excel(writer, sheet_name='General_Input', index=False)

print("\n" + "="*60)
print("✓ Excel updated with constrained anchors")
print("\nReady to process scenes 10 and 11")
print("="*60)