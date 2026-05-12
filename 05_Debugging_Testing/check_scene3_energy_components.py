from osgeo import gdal
import numpy as np
from pathlib import Path

scene_dir = Path(r"C:\Users\hezekiahafolabi\Havre_ET_Project\SEBAL_Output_FullScene\2024-07-24\Output_energy_balance")

components = ['Rn_inst', 'G_inst', 'H_inst', 'LEinst', 'EFinst']

print("Checking energy balance components for Scene 3 (2024-07-24):")
print("="*60)

for comp in components:
    files = list(scene_dir.glob(f"*{comp}*.tif"))
    if files:
        ds = gdal.Open(str(files[0]))
        array = ds.GetRasterBand(1).ReadAsArray()
        
        valid = array[array > -9000]
        total = array.size
        valid_count = len(valid)
        
        print(f"\n{comp}:")
        print(f"  Valid pixels: {valid_count:,} / {total:,} ({valid_count/total*100:.1f}%)")
        
        if valid_count > 0:
            print(f"  Min:    {np.min(valid):10.2f}")
            print(f"  Median: {np.median(valid):10.2f}")
            print(f"  Max:    {np.max(valid):10.2f}")
            
            # Check for problematic values
            if comp in ['Rn_inst', 'G_inst']:
                negative = np.sum(valid < 0)
                if negative > 0:
                    print(f"  ⚠ Negative values: {negative:,} pixels")
            
            if comp == 'H_inst':
                very_high = np.sum(valid > 500)
                if very_high > 0:
                    print(f"  ⚠ Very high H (>500): {very_high:,} pixels")
            
            if comp == 'LEinst':
                negative = np.sum(valid < 0)
                if negative > 0:
                    print(f"  ⚠ Negative LE: {negative:,} pixels ({negative/valid_count*100:.1f}%)")
        else:
            print(f"  ✗ ALL NODATA!")
        
        ds = None

print("\n" + "="*60)