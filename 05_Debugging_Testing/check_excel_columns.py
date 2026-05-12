import pandas as pd

excel_file = r"C:\Users\hezekiahafolabi\Havre_ET_Project\Havre_SEBAL_FullScene_Config.xlsx"

df = pd.read_excel(excel_file, sheet_name='Examples')

print("Current Excel columns:")
print(df.columns.tolist())
print("\nFirst few rows:")
print(df.head())