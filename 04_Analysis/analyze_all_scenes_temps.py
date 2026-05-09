from osgeo import gdal
import numpy as np
import glob

all_scenes = [
    ('2024-06-06', 'WORKING'),
    ('2024-07-24', 'FAILED'),
    ('2024-08-25', 'FAILED'),
    ('2024-09-27', 'FAILED'),
    ('2025-06-10', 'FAILED'),
    ('2025-07-11', 'WORKING'),
    ('2025-08-13', 'WORKING'),
    ('2025-09-21', 'FAILED'),
]

def analyze_scene(date):
    # Look for both LC08 and LC09
    pattern = rf"C:\Users\hezekiahafolabi\Havre_ET_Project\Landsat_Data\{date}\LC*_ST_B10.TIF"
    files = glob.glob(pattern)
    
    if not files:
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
        'p5': p5,
        'p95': p95,
        'range': p95 - p5
    }

print("="*80)
print("ALL SCENES TEMPERATURE ANALYSIS")
print("="*80)
print(f"{'Date':<12} {'Status':<10} {'Cold (5%)':>12} {'Hot (95%)':>12} {'Range':>10}")
print("-"*80)

results = []
for date, status in all_scenes:
    stats = analyze_scene(date)
    if stats:
        print(f"{date:<12} {status:<10} {stats['p5']:>10.2f} K {stats['p95']:>10.2f} K {stats['range']:>8.2f} K")
        results.append((date, status, stats))
    else:
        print(f"{date:<12} {status:<10} {'FILE NOT FOUND':^32}")

print("\n" + "="*80)
print("CALIBRATION ANALYSIS")
print("="*80)

# Current fixed calibration
current_cold = 300.0
current_hot = 350.0

print(f"\nCurrent fixed calibration: Cold={current_cold}K, Hot={current_hot}K\n")

for date, status, stats in results:
    if status == 'FAILED':
        print(f"{date}:")
        print(f"  Scene temps: {stats['p5']:.1f}K to {stats['p95']:.1f}K")
        
        # Check if current anchors are outside scene range
        if current_cold < stats['p5']:
            print(f"  ⚠ Cold anchor ({current_cold}K) is COLDER than scene minimum ({stats['p5']:.1f}K)")
        if current_hot > stats['p95']:
            print(f"  ⚠ Hot anchor ({current_hot}K) is HOTTER than scene maximum ({stats['p95']:.1f}K)")
        
        # Recommend scene-specific anchors
        rec_cold = max(stats['p5'] - 2, 290)
        rec_hot = min(stats['p95'] + 5, 360)
        print(f"  → Recommended: Cold={rec_cold:.1f}K, Hot={rec_hot:.1f}K\n")

print("="*80)