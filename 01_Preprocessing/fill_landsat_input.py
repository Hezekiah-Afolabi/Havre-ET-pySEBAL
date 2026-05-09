import pandas as pd
from openpyxl import load_workbook

excel_file = r"C:\Users\hezekiahafolabi\Havre_ET_Project\Havre_SEBAL_FullScene_Config.xlsx"

# Read Landsat_Input
df = pd.read_excel(excel_file, sheet_name='Landsat_Input')

print("Filling Landsat_Input for scenes 10 and 11...")

# Scene 10: 2024-08-02 (Landsat 9)
df.loc[df['Run'] == 10, 'Name Landsat Image'] = 'LC09_L2SP_038026_20240802_20240803_02_T1'
df.loc[df['Run'] == 10, 'Landsat Number'] = 9
df.loc[df['Run'] == 10, 'Bands Thermal'] = 1

# Scene 11: 2024-08-17 (Landsat 8)
df.loc[df['Run'] == 11, 'Name Landsat Image'] = 'LC08_L2SP_039026_20240817_20240823_02_T1'
df.loc[df['Run'] == 11, 'Landsat Number'] = 8
df.loc[df['Run'] == 11, 'Bands Thermal'] = 1

print("\nUpdated Landsat_Input:")
print(df[df['Run'].isin([10, 11])][['Run', 'Name Landsat Image', 'Landsat Number', 'Bands Thermal']])

# Save
book = load_workbook(excel_file)
if 'Landsat_Input' in book.sheetnames:
    del book['Landsat_Input']
book.save(excel_file)

with pd.ExcelWriter(excel_file, engine='openpyxl', mode='a') as writer:
    df.to_excel(writer, sheet_name='Landsat_Input', index=False)

print("\n✓ Landsat_Input updated!")