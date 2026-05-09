from openpyxl import load_workbook

excel_file = r"C:\Users\hezekiahafolabi\Havre_ET_Project\Havre_SEBAL_Config.xlsx"
wb = load_workbook(excel_file)

# Check all sheets for column I in row 2-9
sheets = ['General_Input', 'Meteo_Input', 'Soil_Input', 'Landsat_Input', 'Additional_Input']

for sheet_name in sheets:
    ws = wb[sheet_name]
    print(f"\n{sheet_name} - Column I (9):")
    print(f"  Header (row 1): {ws.cell(row=1, column=9).value}")
    for row in range(2, 10):
        val = ws.cell(row=row, column=9).value
        if val is not None:
            print(f"  Row {row}: {val}")