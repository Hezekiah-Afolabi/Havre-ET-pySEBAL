from osgeo import gdal
import numpy as np

failed_scenes = [
    '2024-07-24',
    '2024-08-25',
    '2024-09-27',
    '2025-06-10',
    '2025-09-21'
]

working_scenes = [
    '2024-06-06',
    '2025-07-11',
    '2025-08-13'
]

def analyze_scene(date):
    thermal_file = rf"C:\Users\hezekiahafolabi\Havre_ET_Project\Landsat_Data\{date}\LC09_L2SP_039026_{date.replace('-', '')}_*_ST_B10.TIF"
    
    import glob
    files = glob.glob(thermal_file)
    if not files:
        print(f"  ⚠ Thermal file not found for {date}")
        return None
    
    ds = gdal.Open(files[0])
    thermal_raw = ds.GetRasterBand(1).ReadAsArray().astype(np.float32)
    
    # Convert to Kelvin
    T_min = 149.003418
    T_max = 372.999941
    QC_min = 1
    QC_max = 65535
    thermal_k = (thermal_raw - QC_min) * (T_max - T_min) / (QC_max - QC_min) + T_min
    
    # Valid pixels
    valid_mask = (thermal_raw > 0) & (thermal_raw < 65535)
    thermal_valid = thermal_k[valid_mask]
    
    p5 = np.percentile(thermal_valid, 5)
    p95 = np.percentile(thermal_valid, 95)
    
    ds = None
    
    return {
        'min': np.min(thermal_valid),
        'p5': p5,
        'median': np.median(thermal_valid),
        'p95': p95,
        'max': np.max(thermal_valid),
        'range': p95 - p5
    }

print("="*80)
print("TEMPERATURE ANALYSIS - WORKING SCENES")
print("="*80)

for date in working_scenes:
    print(f"\n{date}:")
    stats = analyze_scene(date)
    if stats:
        print(f"  Cold (5th %):  {stats['p5']:.2f} K ({stats['p5']-273.15:.2f} °C)")
        print(f"  Hot (95th %):  {stats['p95']:.2f} K ({stats['p95']-273.15:.2f} °C)")
        print(f"  Range:         {stats['range']:.2f} K")

print("\n" + "="*80)
print("TEMPERATURE ANALYSIS - FAILED SCENES")
print("="*80)

failed_stats = []
for date in failed_scenes:
    print(f"\n{date}:")
    stats = analyze_scene(date)
    if stats:
        print(f"  Cold (5th %):  {stats['p5']:.2f} K ({stats['p5']-273.15:.2f} °C)")
        print(f"  Hot (95th %):  {stats['p95']:.2f} K ({stats['p95']-273.15:.2f} °C)")
        print(f"  Range:         {stats['range']:.2f} K")
        failed_stats.append((date, stats))

print("\n" + "="*80)
print("RECOMMENDED ADJUSTMENTS")
print("="*80)

print("\nCurrent calibration: Cold=300K, Hot=350K")
print("\nScene-specific recommendations:")
for date, stats in failed_stats:
    # Use slightly wider than 5th/95th to ensure convergence
    rec_cold = max(stats['p5'] - 2, 290)  # Don't go below 290K
    rec_hot = min(stats['p95'] + 5, 360)   # Don't go above 360K
    print(f"\n{date}:")
    print(f"  Recommended: Cold={rec_cold:.1f}K, Hot={rec_hot:.1f}K")