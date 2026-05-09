import pandas as pd

excel_file = r"C:\Users\hezekiahafolabi\Havre_ET_Project\Havre_SEBAL_FullScene_Config.xlsx"

# Check all sheets
xl = pd.ExcelFile(excel_file)
print("Available sheets:")
for sheet in xl.sheet_names:
    print(f"\n{sheet}:")
    df = pd.read_excel(excel_file, sheet_name=sheet)
    print(f"  Columns: {df.columns.tolist()}")
    print(f"  Rows with data: {df['Run'].notna().sum() if 'Run' in df.columns else 'N/A'}")
    
    if sheet == 'Landsat_Input':
        print("\n  Landsat_Input rows:")
        print(df[df['Run'].notna()][['Run']].tail(12) if 'Run' in df.columns else "No Run column")