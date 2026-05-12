from openpyxl import load_workbook

excel_file = r"C:\Users\hezekiahafolabi\Havre_ET_Project\Havre_SEBAL_FullScene_Config.xlsx"

wb = load_workbook(excel_file)
ws = wb['Landsat_Input']

print("Checking Excel rows in Landsat_Input sheet:")
print("="*60)

# Check rows 1-15
for row in range(1, 16):
    run_val = ws[f'A{row}'].value
    landsat_num = ws[f'C{row}'].value
    print(f"Row {row}: Run={run_val}, Landsat Number={landsat_num}")

print("="*60)
print("\nLooking for Run=10 and Run=11...")

# Find where Run=10 and 11 actually are
for row in range(1, 20):
    if ws[f'A{row}'].value in [10, 11]:
        print(f"Found Run {ws[f'A{row}'].value} at Excel row {row}")
        print(f"  Landsat Number (col C): {ws[f'C{row}'].value}")