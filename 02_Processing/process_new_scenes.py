import os
from pathlib import Path
import shutil

# New scene dates
new_dates = ['2024-08-02', '2024-08-17']

base_dir = Path(r"C:\Users\hezekiahafolabi\Havre_ET_Project")
landsat_dir = base_dir / "Landsat_Data"

print("NEW SCENE SETUP")
print("="*60)

for date in new_dates:
    scene_dir = landsat_dir / date
    
    if scene_dir.exists():
        print(f"\n{date}: Directory exists")
        
        # List files
        files = list(scene_dir.glob("*.TIF"))
        print(f"  Files found: {len(files)}")
        
        # Check for thermal band
        thermal = list(scene_dir.glob("*ST_B10.TIF"))
        if thermal:
            print(f"  ✓ Thermal band found")
        else:
            print(f"  ✗ Thermal band missing")
            
        # Check for B11 (need to duplicate from B10)
        b11 = list(scene_dir.glob("*ST_B11.TIF"))
        if not b11 and thermal:
            print(f"  Creating B11 from B10...")
            b10_file = thermal[0]
            b11_file = str(b10_file).replace("_B10.TIF", "_B11.TIF")
            shutil.copy(b10_file, b11_file)
            print(f"  ✓ B11 created")
    else:
        print(f"\n{date}: NOT DOWNLOADED YET")
        print(f"  Waiting for download to: {scene_dir}")

print("\n" + "="*60)