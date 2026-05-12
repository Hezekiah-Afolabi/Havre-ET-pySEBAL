import pandas as pd
from openpyxl import load_workbook

excel_file = r"C:\Users\hezekiahafolabi\Havre_ET_Project\Havre_SEBAL_FullScene_Config.xlsx"

# Read current values
df = pd.read_excel(excel_file, sheet_name='General_Input')

print("Current Scene 3 anchors:")
scene3 = df[df['Run'] == 3]
print(f"  Cold: {scene3['ts_dem_cold'].iloc[0]}K")
print(f"  Hot:  {scene3['ts_dem_hot'].iloc[0]}K")

print("\nField surface temp: 358.74K")
print("Problem: Field is hotter than hot anchor!")

# Update to accommodate the hot field
df.loc[df['Run'] == 3, 'ts_dem_hot'] = 365.0  # Increase to 365K

print("\nNew Scene 3 anchors:")
scene3 = df[df['Run'] == 3]
print(f"  Cold: {scene3['ts_dem_cold'].iloc[0]}K")
print(f"  Hot:  {scene3['ts_dem_hot'].iloc[0]}K")

# Save
book = load_workbook(excel_file)
del book['General_Input']
book.save(excel_file)

with pd.ExcelWriter(excel_file, engine='openpyxl', mode='a') as writer:
    df.to_excel(writer, sheet_name='General_Input', index=False)

print("\n✓ Excel updated!")