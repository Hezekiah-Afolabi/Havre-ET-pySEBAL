import shutil
from pathlib import Path

clipped_dir = Path(r"C:\Users\hezekiahafolabi\Havre_ET_Project\Landsat_Clipped")

# Landsat 8 scenes also need B11
landsat8_dates = ['2024-09-27', '2025-06-10', '2025-08-13', '2025-09-21']

print("Creating B11 copies for Landsat 8 scenes...\n")

for date in landsat8_dates:
    scene_dir = clipped_dir / date
    
    # Find B10 file
    b10_files = list(scene_dir.glob("*_B10.TIF"))
    
    if b10_files:
        b10_file = b10_files[0]
        b11_file = scene_dir / b10_file.name.replace("_B10.TIF", "_B11.TIF")
        
        if not b11_file.exists():
            shutil.copy2(b10_file, b11_file)
            print(f"{date}: Created B11 as copy of B10")
        else:
            print(f"{date}: B11 already exists")

print("\nAll B11 copies created!")