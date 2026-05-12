from openpyxl import load_workbook

excel_file = r"C:\Users\hezekiahafolabi\Havre_ET_Project\Havre_SEBAL_Config.xlsx"
wb = load_workbook(excel_file)

ws_soil = wb['Soil_Input']

# Add LUEmax value (2.5 for C3 crops) to rows 2-9
print("Adding LUEmax values to Soil_Input sheet...")
for row in range(2, 10):
    ws_soil.cell(row=row, column=9, value=2.5)  # Column I = 9
    print(f"  Row {row}: LUEmax = 2.5")

wb.save(excel_file)
print("\nExcel file updated!")