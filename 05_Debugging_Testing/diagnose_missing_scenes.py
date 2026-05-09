from osgeo import gdal
import numpy as np
from pathlib import Path

field_x = 588498
field_y = 5372733

base_dir = Path(r"C:\Users\hezekiahafolabi\Havre_ET_Project\SEBAL_Output_FullScene")

problem_scenes = ['2024-07-24', '2024-08-25', '2025-06-10']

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

for date in problem_scenes:
    print(f"\n{'='*60}")
    print(f"Diagnosing {date}")
    print(f"{'='*60}")
    
    scene_dir = base_dir / date
    
    # Check QA mask
    qc_files = list((scene_dir / "Output_cloud_masked").glob("*quality_mask*.tif"))
    if qc_files:
        qc = get_pixel(qc_files[0], field_x, field_y)
        print(f"QA Mask: {qc} (0=good, 1=masked)")
    
    # Check water mask
    water_files = list((scene_dir / "Output_soil_moisture").glob("*water_mask*.tif"))
    if water_files:
        water = get_pixel(water_files[0], field_x, field_y)
        print(f"Water Mask: {water} (0=not water, 1=water)")
    
    # Check NDVI
    ndvi_files = list((scene_dir / "Output_vegetation").glob("*ndvi*.tif"))
    if ndvi_files:
        ndvi = get_pixel(ndvi_files[0], field_x, field_y)
        print(f"NDVI: {ndvi:.3f}")
    
    # Check if calibration converged
    log_file = scene_dir / "log.txt"
    if log_file.exists():
        with open(log_file, 'r') as f:
            log = f.read()
            if 'nan' in log.lower():
                print("⚠ Calibration has 'nan' values - FAILED")
            else:
                print("✓ Calibration converged")

print("\n" + "="*60)