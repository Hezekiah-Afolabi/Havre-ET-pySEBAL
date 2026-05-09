import pandas as pd

excel_file = r"C:\Users\hezekiahafolabi\Havre_ET_Project\Havre_SEBAL_FullScene_Config.xlsx"

df = pd.read_excel(excel_file, sheet_name='Landsat_Input')

print("Landsat_Input for scenes 10 and 11:")
print(df[df['Run'].isin([10, 11])])