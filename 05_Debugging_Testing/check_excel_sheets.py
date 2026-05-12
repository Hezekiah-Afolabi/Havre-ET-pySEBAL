import pandas as pd

excel_file = r"C:\Users\hezekiahafolabi\Havre_ET_Project\Havre_SEBAL_FullScene_Config.xlsx"

# Get all sheet names
xl = pd.ExcelFile(excel_file)
print("Available sheets:")
print(xl.sheet_names)

# Read the first sheet
df = pd.read_excel(excel_file, sheet_name=xl.sheet_names[0])

print("\nCurrent Excel columns:")
print(df.columns.tolist())
print("\nFirst 3 rows:")
print(df.head(3))