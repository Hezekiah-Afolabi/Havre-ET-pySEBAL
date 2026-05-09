import numpy as np
from osgeo import gdal, osr
import pandas as pd
from openpyxl import load_workbook
from pathlib import Path

new_scenes = [
    (10, '2024-08-02', 'LC09', '038026'),
    (11, '2024-08-17', 'LC08', '039026'),
]

base_dir = Path(r"C:\Users\hezekiahafolabi\Havre_ET_Project")

print("SETTING UP NEW SCENES")
print("="*60)

# 1. Create meteorological inputs (copy from existing scene)
print("\n1. Creating meteorological inputs...")
template_dir = base_dir / "Meteo_Inputs_Full"
template_files = list(template_dir.glob("*20240606*"))

for scene_num, date, satellite, pathrow in new_scenes:
    date_compact = date.replace('-', '')
    
    for template_file in template_files:
        # Get the type (temp, wind, etc)
        filename = template_file.name
        file_type = filename.split('_')[2]  # temp_inst, wind_inst, etc
        
        # Create new filename
        new_filename = f"{satellite}_{satellite}_{file_type}_30m_{date_compact}.tif"
        new_filepath = template_dir / new_filename
        
        # Copy file
        import shutil
        shutil.copy(template_file, new_filepath)
    
    print(f"  ✓ {date}: Meteorological inputs created")

# 2. Update Excel configuration
print("\n2. Updating Excel configuration...")
excel_file = base_dir / "Havre_SEBAL_FullScene_Config.xlsx"

df = pd.read_excel(excel_file, sheet_name='General_Input')

for scene_num, date, satellite, pathrow in new_scenes:
    date_compact = date.replace('-', '')
    
    new_row = {
        'Run': scene_num,
        'InputMap': str(base_dir / f"Landsat_Data\\{date}"),
        'OutputMap': str(base_dir / f"SEBAL_Output_FullScene\\{date}"),
        'Image_type (1=Landsat 2=PROBAV and VIIRS)': 1,
        'NameDEM': str(base_dir / "DEM_Havre_full.tif"),
        'ts_dem_cold': None,  # Will be calculated
        'ts_dem_hot': None,   # Will be calculated
    }
    
    df = pd.concat([df, pd.DataFrame([new_row])], ignore_index=True)
    print(f"  ✓ {date}: Added to Excel as Scene {scene_num}")

# Save Excel
book = load_workbook(excel_file)
del book['General_Input']
book.save(excel_file)

with pd.ExcelWriter(excel_file, engine='openpyxl', mode='a') as writer:
    df.to_excel(writer, sheet_name='General_Input', index=False)

print("\n✓ Excel updated")

print("\n" + "="*60)
print("NEXT STEP: Calculate anchor temperatures")
print("="*60)