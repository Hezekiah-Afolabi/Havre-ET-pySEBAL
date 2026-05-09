import shutil
from pathlib import Path

clipped_dir = Path(r"C:\Users\hezekiahafolabi\Havre_ET_Project\Landsat_Clipped")
dates = ['2024-06-06', '2024-07-24', '2024-08-25', '2024-09-27',
         '2025-06-10', '2025-07-11', '2025-08-13', '2025-09-21']

print("Creating band copies for pySEBAL compatibility...\n")

for date in dates:
    scene_dir = clipped_dir / date
    
    # Get the base scene name
    sr_files = list(scene_dir.glob("*_SR_B1.TIF"))
    if sr_files:
        base_name = sr_files[0].name.replace("_SR_B1.TIF", "")
        
        print(f"Processing {date}...")
        
        # Copy SR bands (B1-B7) without the SR_ prefix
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
        
        print(f"  ✓ Created 8 band copies")

print("\nAll band copies created!")