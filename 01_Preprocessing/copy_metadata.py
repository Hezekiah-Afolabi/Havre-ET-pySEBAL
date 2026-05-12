import shutil
from pathlib import Path

landsat_full = Path(r"C:\Users\hezekiahafolabi\Havre_ET_Project\Landsat_Data")
landsat_clipped = Path(r"C:\Users\hezekiahafolabi\Havre_ET_Project\Landsat_Clipped")

dates = ['2024-06-06', '2024-07-24', '2024-08-25', '2024-09-27',
         '2025-06-10', '2025-07-11', '2025-08-13', '2025-09-21']

print("Copying metadata files...\n")

for date in dates:
    source_dir = landsat_full / date
    dest_dir = landsat_clipped / date
    
    # Find all .txt, .xml files (metadata)
    metadata_files = list(source_dir.glob("*.txt")) + list(source_dir.glob("*.xml"))
    
    for meta_file in metadata_files:
        dest_file = dest_dir / meta_file.name
        shutil.copy2(meta_file, dest_file)
        print(f"  {date}: {meta_file.name}")

print("\nAll metadata files copied!")