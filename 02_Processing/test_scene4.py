import sys
sys.path.insert(0, r'C:\Users\hezekiahafolabi')
from SEBAL.pySEBAL import pySEBAL_code

inputExcel = r"C:\Users\hezekiahafolabi\Havre_ET_Project\Havre_SEBAL_FullScene_Config.xlsx"

print("TESTING SCENE 4: 2024-08-25")
print("="*60)
print("Anchors: Cold=297.5K, Hot=316.7K (spread=19.3K)")
print("="*60)

sys.stdout = sys.__stdout__
pySEBAL_code.main(4, inputExcel)