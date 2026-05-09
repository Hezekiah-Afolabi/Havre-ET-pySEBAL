import sys
sys.path.insert(0, r'C:\Users\hezekiahafolabi')
from SEBAL.pySEBAL import pySEBAL_code

inputExcel = r"C:\Users\hezekiahafolabi\Havre_ET_Project\Havre_SEBAL_FullScene_Config.xlsx"

print("Testing pySEBAL with FULL scene (2024-06-06)...")
print("This will take 10-15 minutes...")
print("="*60)

pySEBAL_code.main(2, inputExcel)

print("\n" + "="*60)
print("Processing complete! Checking results...")