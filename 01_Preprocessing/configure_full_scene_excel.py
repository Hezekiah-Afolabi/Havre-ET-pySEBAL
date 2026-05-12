from openpyxl import load_workbook
from pathlib import Path
import shutil

# Copy template
excel_template = r"C:\Users\hezekiahafolabi\SEBAL\Excel_SEBAL_v3_4_4.xlsx"
output_excel = r"C:\Users\hezekiahafolabi\Havre_ET_Project\Havre_SEBAL_FullScene_Config.xlsx"

shutil.copy(excel_template, output_excel)
wb = load_workbook(output_excel)

# Scene information
scenes = [
    {'date': '2024-06-06', 'name': 'LC09_L2SP_039026_20240606_20240612_02_T1', 'landsat': 9},
    {'date': '2024-07-24', 'name': 'LC09_L2SP_039026_20240724_20240725_02_T1', 'landsat': 9},
    {'date': '2024-08-25', 'name': 'LC09_L2SP_039026_20240825_20240826_02_T1', 'landsat': 9},
    {'date': '2024-09-27', 'name': 'LC08_L2SP_038026_20240927_20241005_02_T1', 'landsat': 8},
    {'date': '2025-06-10', 'name': 'LC08_L2SP_038026_20250610_20250618_02_T1', 'landsat': 8},
    {'date': '2025-07-11', 'name': 'LC09_L2SP_039026_20250711_20250712_02_T1', 'landsat': 9},
    {'date': '2025-08-13', 'name': 'LC08_L2SP_038026_20250813_20250821_02_T1', 'landsat': 8},
    {'date': '2025-09-21', 'name': 'LC08_L2SP_039026_20250921_20250930_02_T1', 'landsat': 8},
]

# Paths
base_input = r"C:\Users\hezekiahafolabi\Havre_ET_Project\Landsat_Data"
base_output = r"C:\Users\hezekiahafolabi\Havre_ET_Project\SEBAL_Output_FullScene"
dem_path = r"C:\Users\hezekiahafolabi\Havre_ET_Project\DEM_Havre_full.tif"
meteo_dir = r"C:\Users\hezekiahafolabi\Havre_ET_Project\Meteo_Inputs_Full"
soil_dir = r"C:\Users\hezekiahafolabi\Havre_ET_Project\Soil_Inputs_Full"

print("Configuring Excel for full scenes...\n")

# SHEET 1: General_Input
ws_general = wb['General_Input']
for idx, scene in enumerate(scenes, start=2):
    ws_general.cell(row=idx, column=1, value=idx-1)
    ws_general.cell(row=idx, column=2, value=f"{base_input}\\{scene['date']}")
    ws_general.cell(row=idx, column=3, value=f"{base_output}\\{scene['date']}")
    ws_general.cell(row=idx, column=4, value=1)
    ws_general.cell(row=idx, column=5, value=dem_path)

print("✓ General_Input configured")

# SHEET 2: Meteo_Input
ws_meteo = wb['Meteo_Input']
for idx in range(2, 10):
    ws_meteo.cell(row=idx, column=1, value=idx-1)
    ws_meteo.cell(row=idx, column=2, value=f"{meteo_dir}\\Temp_inst.tif")
    ws_meteo.cell(row=idx, column=3, value=f"{meteo_dir}\\Temp_24.tif")
    ws_meteo.cell(row=idx, column=4, value=f"{meteo_dir}\\RH_inst.tif")
    ws_meteo.cell(row=idx, column=5, value=f"{meteo_dir}\\RH_24.tif")
    ws_meteo.cell(row=idx, column=6, value=2)
    ws_meteo.cell(row=idx, column=7, value=f"{meteo_dir}\\Wind_inst.tif")
    ws_meteo.cell(row=idx, column=8, value=f"{meteo_dir}\\Wind_24.tif")
    ws_meteo.cell(row=idx, column=9, value=2)
    ws_meteo.cell(row=idx, column=10, value=f"{meteo_dir}\\Rs_inst.tif")
    ws_meteo.cell(row=idx, column=11, value=0.75)
    ws_meteo.cell(row=idx, column=12, value=2)
    ws_meteo.cell(row=idx, column=13, value=f"{meteo_dir}\\Rs_24.tif")
    ws_meteo.cell(row=idx, column=14, value=0.75)
    ws_meteo.cell(row=idx, column=15, value=0.03)

print("✓ Meteo_Input configured")

# SHEET 3: Soil_Input
ws_soil = wb['Soil_Input']
for idx in range(2, 10):
    ws_soil.cell(row=idx, column=1, value=idx-1)
    ws_soil.cell(row=idx, column=2, value=f"{soil_dir}\\Sat_moisture.tif")
    ws_soil.cell(row=idx, column=3, value=f"{soil_dir}\\Sat_moisture_sub.tif")
    ws_soil.cell(row=idx, column=4, value=f"{soil_dir}\\Res_moisture.tif")
    ws_soil.cell(row=idx, column=5, value=f"{soil_dir}\\Res_moisture_sub.tif")
    ws_soil.cell(row=idx, column=6, value=f"{soil_dir}\\Field_capacity.tif")
    ws_soil.cell(row=idx, column=7, value=f"{soil_dir}\\Wilting_point.tif")
    ws_soil.cell(row=idx, column=8, value=0.43)
    ws_soil.cell(row=idx, column=9, value=2.5)

print("✓ Soil_Input configured")

# SHEET 4: Landsat_Input
ws_landsat = wb['Landsat_Input']
for idx, scene in enumerate(scenes, start=2):
    ws_landsat.cell(row=idx, column=1, value=idx-1)
    ws_landsat.cell(row=idx, column=2, value=scene['name'])
    ws_landsat.cell(row=idx, column=3, value=scene['landsat'])
    ws_landsat.cell(row=idx, column=4, value=1)
    ws_landsat.cell(row=idx, column=5, value=5)
    ws_landsat.cell(row=idx, column=6, value=10)
    ws_landsat.cell(row=idx, column=7, value=2)
    ws_landsat.cell(row=idx, column=8, value=5)
    ws_landsat.cell(row=idx, column=9, value=-0.0065)

print("✓ Landsat_Input configured")

wb.save(output_excel)

print("\n" + "="*60)
print("Excel configuration for full scenes complete!")
print(f"Saved to: {output_excel}")
print(f"\nConfigured {len(scenes)} scenes")