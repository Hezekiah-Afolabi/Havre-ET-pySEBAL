import shutil
from pathlib import Path

landsat_data_dir = Path(r"C:\Users\hezekiahafolabi\Havre_ET_Project\Landsat_Data")
dates = ['2024-06-06', '2024-07-24', '2024-08-25', '2024-09-27',
         '2025-06-10', '2025-07-11', '2025-08-13', '2025-09-21']

print("Creating band copies for full scenes...\n")

for date in dates:
    scene_dir = landsat_data_dir / date
    
    # Get the base scene name
    sr_files = list(scene_dir.glob("*_SR_B1.TIF"))
    if not sr_files:
        print(f"{date}: No SR files found, skipping")
        continue
        
    base_name = sr_files[0].name.replace("_SR_B1.TIF", "")
    print(f"Processing {date} ({base_name})...")
    
    # Copy SR bands (B1-B7)
    for band_num in range(1, 8):
        src = scene_dir / f"{base_name}_SR_B{band_num}.TIF"
        dst = scene_dir / f"{base_name}_B{band_num}.TIF"
        if src.exists() and not dst.exists():
            shutil.copy2(src, dst)
    
    # Copy thermal band (B10)
    src_thermal = scene_dir / f"{base_name}_ST_B10.TIF"
    dst_thermal = scene_dir / f"{base_name}_B10.TIF"
    if src_thermal.exists() and not dst_thermal.exists():
        shutil.copy2(src_thermal, dst_thermal)
    
    # Create B11 from B10
    dst_b11 = scene_dir / f"{base_name}_B11.TIF"
    if dst_thermal.exists() and not dst_b11.exists():
        shutil.copy2(dst_thermal, dst_b11)
    
    print(f"  ✓ Created 9 band copies (B1-B7, B10, B11)\n")

print("="*60)
print("All full scene bands ready!")