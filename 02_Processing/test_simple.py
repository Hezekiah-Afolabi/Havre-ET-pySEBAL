import sys
sys.path.insert(0, r'C:\Users\hezekiahafolabi')
from SEBAL.pySEBAL import pySEBAL_code

inputExcel = r"C:\Users\hezekiahafolabi\Havre_ET_Project\Havre_SEBAL_Config.xlsx"

print("Testing pySEBAL with corrected inputs...")
pySEBAL_code.main(2, inputExcel)
print("Done")