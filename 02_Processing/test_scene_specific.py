import sys
sys.path.insert(0, r'C:\Users\hezekiahafolabi')
from SEBAL.pySEBAL import pySEBAL_code

inputExcel = r"C:\Users\hezekiahafolabi\Havre_ET_Project\Havre_SEBAL_FullScene_Config.xlsx"

print("Testing scene-specific calibration on 2024-07-24 (scene 3)")
print("Expected: Cold=307.8K, Hot=332.3K")
print("="*60)

sys.stdout = sys.__stdout__
pySEBAL_code.main(3, inputExcel)