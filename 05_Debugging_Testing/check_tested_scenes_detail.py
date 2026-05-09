from osgeo import gdal
from pathlib import Path
import numpy as np

field_x = 588498
field_y = 5372733

tested_scenes = [
    (5, '2024-09-27'),
    (6, '2025-06-10'),
    (9, '2025-09-21'),
]

print("DETAILED ANALYSIS OF TESTED SCENES")
print("="*80)

for scene_num, date in tested_scenes:
    print(f"\nScene {scene_num} ({date}):")
    
    # Check calibration
    log_file = rf"C:\Users\hezekiahafolabi\Havre_ET_Project\SEBAL_Output_FullScene\{date}\log.txt"
    try:
        with open(log_file, 'r') as f:
            log = f.read()
            nan_count = log.count('Slope dT  nan')
            print(f"  Calibration diverged: {'YES' if nan_count > 0 else 'NO'} ({nan_count} nan iterations)")
    except:
        print(f"  Log file not found")
    
    # Check H_inst coverage
    h_file = list(Path(rf"C:\Users\hezekiahafolabi\Havre_ET_Project\SEBAL_Output_FullScene\{date}\Output_energy_balance").glob("*h_inst*.tif"))
    if h_file:
        ds = gdal.Open(str(h_file[0]))
        array = ds.GetRasterBand(1).ReadAsArray()
        valid = np.sum(array > -9000)
        total = array.size
        print(f"  H_inst coverage: {valid:,} / {total:,} ({valid/total*100:.1f}%)")
        
        # Check field H
        gt = ds.GetGeoTransform()
        px = int((field_x - gt[0]) / gt[1])
        py = int((field_y - gt[3]) / gt[5])
        field_h = array[py, px]
        print(f"  Field H_inst: {field_h:.2f}")
        ds = None
    
    # Check field surface temp
    surf_files = list(Path(rf"C:\Users\hezekiahafolabi\Havre_ET_Project\SEBAL_Output_FullScene\{date}\Output_vegetation").glob("*surface_temp_sharpened*.tif"))
    if surf_files:
        ds = gdal.Open(str(surf_files[0]))
        gt = ds.GetGeoTransform()
        px = int((field_x - gt[0]) / gt[1])
        py = int((field_y - gt[3]) / gt[5])
        surf_temp = ds.GetRasterBand(1).ReadAsArray()[py, px]
        print(f"  Field surface temp: {surf_temp:.1f}K ({surf_temp-273.15:.1f}°C)")
        ds = None

print("\n" + "="*80)