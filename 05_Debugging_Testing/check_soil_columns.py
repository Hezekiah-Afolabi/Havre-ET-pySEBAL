from openpyxl import load_workbook

excel_file = r"C:\Users\hezekiahafolabi\Havre_ET_Project\Havre_SEBAL_Config.xlsx"
wb = load_workbook(excel_file)

ws_soil = wb['Soil_Input']

print("Soil_Input sheet - All column headers:")
for col in range(1, 15):
    header = ws_soil.cell(row=1, column=col).value
    if header:
        print(f"Column {col} ({chr(64+col)}): {header}")

print("\nRow 2 values:")
for col in range(1, 15):
    val = ws_soil.cell(row=2, column=col).value
    print(f"Column {col} ({chr(64+col)}): {val}")