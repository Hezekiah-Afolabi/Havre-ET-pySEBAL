import shutil
from pathlib import Path

base_dir = Path(r"C:\Users\hezekiahafolabi\Havre_ET_Project")
meteo_dir = base_dir / "Meteo_Inputs_Full"

# Use 2024-06-06 as template (working scene)
template_date = "20240606"

new_scenes = [
    ("LC09", "20240802"),
    ("LC08", "20240817"),
]

print("CREATING METEOROLOGICAL INPUTS FOR NEW SCENES")
print("="*60)

# Find template files
template_files = list(meteo_dir.glob(f"*{template_date}*.tif"))

if not template_files:
    print(f"ERROR: No template files found for {template_date}")
    print("\nSearching for any meteo files...")
    all_files = list(meteo_dir.glob("*.tif"))
    if all_files:
        print(f"Found {len(all_files)} files, using first as template:")
        print(f"  {all_files[0].name}")
        template_files = [all_files[0]]
        # Extract the date from the filename
        template_date = all_files[0].name.split('_')[-1].replace('.tif', '')
        print(f"  Detected template date: {template_date}")

print(f"\nTemplate files: {len(template_files)}")

for satellite, new_date in new_scenes:
    print(f"\n{new_date} ({satellite}):")
    
    for template_file in template_files:
        # Replace satellite and date in filename
        new_filename = template_file.name.replace("LS9", satellite)
        new_filename = new_filename.replace(template_date, new_date)
        new_filepath = meteo_dir / new_filename
        
        shutil.copy(template_file, new_filepath)
        print(f"  ✓ Created {new_filename}")

print("\n" + "="*60)
print("✓ Meteorological inputs created")
print("="*60)