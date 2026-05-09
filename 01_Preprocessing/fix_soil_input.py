from openpyxl import load_workbook

excel_file = r"C:\Users\hezekiahafolabi\Havre_ET_Project\Havre_SEBAL_Config.xlsx"
wb = load_workbook(excel_file)

ws_soil = wb['Soil_Input']

print("Updating Soil_Input sheet for rows 3-9...")

for row in range(3, 10):
    # Column H: Depletion Factor (0.43 for general crops)
    ws_soil.cell(row=row, column=8, value=0.43)
    
    # Column I: LUEmax (2.5 for C3 crops)
    ws_soil.cell(row=row, column=9, value=2.5)
    
    print(f"  Row {row}: Depletion Factor = 0.43, LUEmax = 2.5")

wb.save(excel_file)
print("\nSoil_Input sheet updated for all 8 scenes!")