import pandas as pd
from openpyxl import load_workbook
from pathlib import Path

excel_file = r"C:\Users\hezekiahafolabi\Havre_ET_Project\Havre_SEBAL_FullScene_Config.xlsx"
base_dir = Path(r"C:\Users\hezekiahafolabi\Havre_ET_Project")

# Read existing data
df = pd.read_excel(excel_file, sheet_name='General_Input')

print("Current Excel rows:")
print(df[['Run', 'Image_type (1=Landsat 2=PROBAV and VIIRS)']].tail(12))

# Check if scenes 10 and 11 exist
if 10 not in df['Run'].values:
    print("\nAdding Scene 10...")
    new_row_10 = pd.DataFrame([{
        'Run': 10,
        'InputMap': str(base_dir / "Landsat_Data" / "2024-08-02"),
        'OutputMap': str(base_dir / "SEBAL_Output_FullScene" / "2024-08-02"),
        'Image_type (1=Landsat 2=PROBAV and VIIRS)': 1,
        'NameDEM': str(base_dir / "DEM_Havre_full.tif"),
        'ts_dem_cold': 312.8,
        'ts_dem_hot': 331.3,
    }])
    df = pd.concat([df, new_row_10], ignore_index=True)

if 11 not in df['Run'].values:
    print("Adding Scene 11...")
    new_row_11 = pd.DataFrame([{
        'Run': 11,
        'InputMap': str(base_dir / "Landsat_Data" / "2024-08-17"),
        'OutputMap': str(base_dir / "SEBAL_Output_FullScene" / "2024-08-17"),
        'Image_type (1=Landsat 2=PROBAV and VIIRS)': 1,
        'NameDEM': str(base_dir / "DEM_Havre_full.tif"),
        'ts_dem_cold': 302.8,
        'ts_dem_hot': 316.3,
    }])
    df = pd.concat([df, new_row_11], ignore_index=True)

# Ensure Image_type column has integer values (not NaN)
df['Image_type (1=Landsat 2=PROBAV and VIIRS)'] = df['Image_type (1=Landsat 2=PROBAV and VIIRS)'].fillna(1).astype(int)

print("\nUpdated Excel:")
print(df[df['Run'].isin([10, 11])][['Run', 'Image_type (1=Landsat 2=PROBAV and VIIRS)', 'ts_dem_cold', 'ts_dem_hot']])

# Save
book = load_workbook(excel_file)
if 'General_Input' in book.sheetnames:
    del book['General_Input']
book.save(excel_file)

with pd.ExcelWriter(excel_file, engine='openpyxl', mode='a') as writer:
    df.to_excel(writer, sheet_name='General_Input', index=False)

print("\n✓ Excel fixed!")