from openpyxl import load_workbook

excel_file = r"C:\Users\hezekiahafolabi\Havre_ET_Project\Havre_SEBAL_Config.xlsx"
wb = load_workbook(excel_file)

ws_general = wb['General_Input']

# Update DEM path for all rows
dem_clipped = r"C:\Users\hezekiahafolabi\Havre_ET_Project\DEM_Havre_clipped.tif"

for row in range(2, 10):
    ws_general.cell(row=row, column=5, value=dem_clipped)

wb.save(excel_file)
print("Excel updated with clipped DEM path")