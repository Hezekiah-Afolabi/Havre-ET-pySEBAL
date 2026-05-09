from openpyxl import load_workbook

excel_file = r"C:\Users\hezekiahafolabi\Havre_ET_Project\Havre_SEBAL_Config.xlsx"
wb = load_workbook(excel_file)

# Check Additional_Input sheet
ws = wb['Additional_Input']

print("Additional_Input sheet - Row 1 headers:")
for col in range(1, 20):
    cell_value = ws.cell(row=1, column=col).value
    if cell_value:
        print(f"Column {col}: {cell_value}")

print("\nRow 2 values:")
for col in range(1, 20):
    cell_value = ws.cell(row=2, column=col).value
    print(f"Column {col}: {cell_value}")