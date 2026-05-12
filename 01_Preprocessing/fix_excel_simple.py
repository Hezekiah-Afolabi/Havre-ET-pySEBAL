import pandas as pd
from openpyxl import load_workbook

excel_file = r"C:\Users\hezekiahafolabi\Havre_ET_Project\Havre_SEBAL_FullScene_Config.xlsx"

# Fix ALL sheets at once
sheets_to_fix = ['General_Input', 'Landsat_Input', 'Meteo_Input', 'Soil_Input']

for sheet_name in sheets_to_fix:
    df = pd.read_excel(excel_file, sheet_name=sheet_name)
    
    # Remove old scene 9 (2025-09-21 - doesn't exist)
    df = df[df['Run'] != 9]
    
    # Renumber: 10→9, 11→10
    df.loc[df['Run'] == 10, 'Run'] = 9
    df.loc[df['Run'] == 11, 'Run'] = 10
    
    # Update paths for renamed scenes in General_Input
    if sheet_name == 'General_Input':
        df.loc[df['Run'] == 9, 'InputMap'] = r'C:\Users\hezekiahafolabi\Havre_ET_Project\Landsat_Data\2024-08-02'
        df.loc[df['Run'] == 9, 'OutputMap'] = r'C:\Users\hezekiahafolabi\Havre_ET_Project\SEBAL_Output_FullScene\2024-08-02'
        df.loc[df['Run'] == 10, 'InputMap'] = r'C:\Users\hezekiahafolabi\Havre_ET_Project\Landsat_Data\2024-08-17'
        df.loc[df['Run'] == 10, 'OutputMap'] = r'C:\Users\hezekiahafolabi\Havre_ET_Project\SEBAL_Output_FullScene\2024-08-17'
    
    # Save
    book = load_workbook(excel_file)
    if sheet_name in book.sheetnames:
        del book[sheet_name]
    book.save(excel_file)
    
    with pd.ExcelWriter(excel_file, engine='openpyxl', mode='a') as writer:
        df.to_excel(writer, sheet_name=sheet_name, index=False)
    
    print(f"✓ {sheet_name} fixed")

print("\n✓ All sheets fixed. Scenes are now 1-10 (no gaps)")