import pandas as pd
from openpyxl import load_workbook

excel_file = r"C:\Users\hezekiahafolabi\Havre_ET_Project\Havre_SEBAL_FullScene_Config.xlsx"

df = pd.read_excel(excel_file, sheet_name='Landsat_Input')

# Fix Run 9 (2025-09-21) - it's Landsat 8
df.loc[df['Run'] == 9, 'Name Landsat Image'] = 'LC08_L2SP_039026_20250921_20250926_02_T1'
df.loc[df['Run'] == 9, 'Landsat Number'] = 8
df.loc[df['Run'] == 9, 'Bands Thermal'] = 1

print("Fixed Run 9:")
print(df[df['Run'] == 9][['Run', 'Name Landsat Image', 'Landsat Number', 'Bands Thermal']])

# Save
book = load_workbook(excel_file)
del book['Landsat_Input']
book.save(excel_file)

with pd.ExcelWriter(excel_file, engine='openpyxl', mode='a') as writer:
    df.to_excel(writer, sheet_name='Landsat_Input', index=False)

print("\n✓ Run 9 fixed!")