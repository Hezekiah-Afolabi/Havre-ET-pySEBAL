import pandas as pd
from openpyxl import load_workbook

excel_file = r"C:\Users\hezekiahafolabi\Havre_ET_Project\Havre_SEBAL_FullScene_Config.xlsx"

# Scene-specific anchor temperatures from our analysis
scene_anchors = {
    2: (302.5, 323.0),  # 2024-06-06 WORKING - use actual range + buffer
    3: (307.8, 332.3),  # 2024-07-24 FAILED
    4: (290.0, 321.7),  # 2024-08-25 FAILED
    5: (296.7, 313.3),  # 2024-09-27 FAILED
    6: (304.2, 327.9),  # 2025-06-10 FAILED
    7: (300.0, 325.0),  # 2025-07-11 WORKING - use actual range + buffer
    8: (304.0, 323.0),  # 2025-08-13 WORKING - use actual range + buffer
    9: (299.8, 319.0),  # 2025-09-21 FAILED
}

# Read Excel
df = pd.read_excel(excel_file, sheet_name='General_Input')

# Add new columns
df['ts_dem_cold'] = df['Run'].map(lambda x: scene_anchors.get(int(x), (300, 350))[0])
df['ts_dem_hot'] = df['Run'].map(lambda x: scene_anchors.get(int(x), (300, 350))[1])

print("Updated DataFrame:")
print(df[['Run', 'ts_dem_cold', 'ts_dem_hot']])

# Write back to Excel using openpyxl to preserve other sheets
with pd.ExcelWriter(excel_file, engine='openpyxl', mode='a', if_sheet_exists='overlay') as writer:
    # Remove the old General_Input sheet
    book = load_workbook(excel_file)
    if 'General_Input' in book.sheetnames:
        del book['General_Input']
    book.save(excel_file)
    
# Now write the updated dataframe
with pd.ExcelWriter(excel_file, engine='openpyxl', mode='a') as writer:
    df.to_excel(writer, sheet_name='General_Input', index=False)

print("\n✓ Excel file updated with scene-specific anchor temperatures!")