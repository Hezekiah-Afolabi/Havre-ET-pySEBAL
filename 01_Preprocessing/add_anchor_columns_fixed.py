import pandas as pd
from openpyxl import load_workbook

excel_file = r"C:\Users\hezekiahafolabi\Havre_ET_Project\Havre_SEBAL_FullScene_Config.xlsx"

# Scene-specific anchor temperatures from our analysis
scene_anchors = {
    2: (302.5, 323.0),  # 2024-06-06 WORKING
    3: (307.8, 332.3),  # 2024-07-24 FAILED
    4: (290.0, 321.7),  # 2024-08-25 FAILED
    5: (296.7, 313.3),  # 2024-09-27 FAILED
    6: (304.2, 327.9),  # 2025-06-10 FAILED
    7: (300.0, 325.0),  # 2025-07-11 WORKING
    8: (304.0, 323.0),  # 2025-08-13 WORKING
    9: (299.8, 319.0),  # 2025-09-21 FAILED
}

# Read Excel
df = pd.read_excel(excel_file, sheet_name='General_Input')

print(f"Total rows: {len(df)}")
print(f"Rows with Run values: {df['Run'].notna().sum()}")

# Add new columns only for rows with Run values
df['ts_dem_cold'] = None
df['ts_dem_hot'] = None

for idx, row in df.iterrows():
    if pd.notna(row['Run']):
        run_num = int(row['Run'])
        if run_num in scene_anchors:
            df.at[idx, 'ts_dem_cold'] = scene_anchors[run_num][0]
            df.at[idx, 'ts_dem_hot'] = scene_anchors[run_num][1]

print("\nUpdated DataFrame (scenes with Run numbers):")
print(df[df['Run'].notna()][['Run', 'ts_dem_cold', 'ts_dem_hot']])

# Save - create backup first
import shutil
backup_file = excel_file.replace('.xlsx', '_backup.xlsx')
shutil.copy(excel_file, backup_file)
print(f"\n✓ Backup created: {backup_file}")

# Write back
book = load_workbook(excel_file)
del book['General_Input']
book.save(excel_file)

with pd.ExcelWriter(excel_file, engine='openpyxl', mode='a') as writer:
    df.to_excel(writer, sheet_name='General_Input', index=False)

print("✓ Excel file updated with scene-specific anchor temperatures!")