import shutil
from pathlib import Path

base_dir = Path(r"C:\Users\hezekiahafolabi\Havre_ET_Project")
meteo_dir = base_dir / "Meteo_Inputs_Full"

# Template files (no dates)
template_files = [
    "RH_24.tif", "RH_inst.tif",
    "Rs_24.tif", "Rs_inst.tif",
    "Temp_24.tif", "Temp_inst.tif",
    "Wind_24.tif", "Wind_inst.tif"
]

new_scenes = [
    ("LC09", "20240802"),
    ("LC08", "20240817"),
]

print("CREATING METEOROLOGICAL INPUTS FOR NEW SCENES")
print("="*60)

for satellite, date in new_scenes:
    print(f"\n{date} ({satellite}):")
    
    for template_name in template_files:
        template_path = meteo_dir / template_name
        
        if template_path.exists():
            # Create new filename with satellite and date
            base_name = template_name.replace('.tif', '')
            new_filename = f"{satellite}_{satellite}_{base_name}_30m_{date}.tif"
            new_filepath = meteo_dir / new_filename
            
            shutil.copy(template_path, new_filepath)
            print(f"  ✓ {new_filename}")
        else:
            print(f"  ✗ Template missing: {template_name}")

print("\n" + "="*60)
print("✓ All meteorological inputs created")
print("="*60)