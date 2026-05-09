import sys
sys.path.insert(0, r'C:\Users\hezekiahafolabi')
from SEBAL.pySEBAL import pySEBAL_code

inputExcel = r"C:\Users\hezekiahafolabi\Havre_ET_Project\Havre_SEBAL_Config.xlsx"

# Process scenes 2-8 (scene 1 already done)
for number in range(3, 10):
    pySEBAL_code.main(number, inputExcel)