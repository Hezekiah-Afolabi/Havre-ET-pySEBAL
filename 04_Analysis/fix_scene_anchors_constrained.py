import pandas as pd
from openpyxl import load_workbook
from osgeo import gdal
import numpy as np
import glob

excel_file = r"C:\Users\hezekiahafolabi\Havre_ET_Project\Havre_SEBAL_FullScene_Config.xlsx"

# CONSTRAINT: Maximum safe temperature spread is 25K
MAX_SPREAD = 25.0

failed_scenes = {
    3: '2024-07-24',
    4: '2024-08-25',
    5: '2024-09-27',
    6: '2025-06-10',
    9: '2025-09-21'
}

print("CONSTRAINED ANCHOR CALCULATION")
print("="*80)
print(f"Maximum allowed spread: {MAX_SPREAD}K (based on working scenes)\n")

new_anchors = {}

for scene_num, date in failed_scenes.items():
    # Get thermal data
    pattern = rf"C:\Users\hezekiahafolabi\Havre_ET_Project\Landsat_Data\{date}\LC*_ST_B10.TIF"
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
        
        # CONSTRAINED APPROACH:
        # Center around median, apply max spread
        cold = median - (MAX_SPREAD / 2)
        hot = median + (MAX_SPREAD / 2)
        
        # Ensure we don't go below scene minimum or above scene maximum
        cold = max(cold, p5)
        hot = min(hot, p95)
        
        # Final constraint: ensure spread doesn't exceed MAX_SPREAD
        actual_spread = hot - cold
        if actual_spread > MAX_SPREAD:
            # Recenter
            center = (hot + cold) / 2
            cold = center - (MAX_SPREAD / 2)
            hot = center + (MAX_SPREAD / 2)
        
        new_anchors[scene_num] = (cold, hot)
        
        print(f"Scene {scene_num} ({date}):")
        print(f"  Scene range: {p5:.1f}K to {p95:.1f}K (median: {median:.1f}K)")
        print(f"  NEW anchors: Cold={cold:.1f}K, Hot={hot:.1f}K")
        print(f"  Spread: {hot-cold:.1f}K ✓")
        print()
        
        ds = None

# Update Excel
df = pd.read_excel(excel_file, sheet_name='General_Input')

for scene_num, (cold, hot) in new_anchors.items():
    df.loc[df['Run'] == scene_num, 'ts_dem_cold'] = cold
    df.loc[df['Run'] == scene_num, 'ts_dem_hot'] = hot

print("="*80)
print("Updated anchor values:")
print(df[df['Run'].isin([2, 3, 4, 5, 6, 7, 8, 9])][['Run', 'ts_dem_cold', 'ts_dem_hot']])

# Save
book = load_workbook(excel_file)
del book['General_Input']
book.save(excel_file)

with pd.ExcelWriter(excel_file, engine='openpyxl', mode='a') as writer:
    df.to_excel(writer, sheet_name='General_Input', index=False)

print("\n✓ Excel updated with CONSTRAINED anchors")
print("Maximum spread enforced: 25K")