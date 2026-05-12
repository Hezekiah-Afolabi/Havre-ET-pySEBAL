import sys
sys.path.insert(0, r'C:\Users\hezekiahafolabi')
from SEBAL.pySEBAL import pySEBAL_code

inputExcel = r"C:\Users\hezekiahafolabi\Havre_ET_Project\Havre_SEBAL_FullScene_Config.xlsx"

print("TESTING CONSTRAINED ANCHORS ON SCENE 3")
print("="*60)
print("Scene 3 (2024-07-24)")
print("New anchors: Cold=309.8K, Hot=327.3K (spread=17.5K)")
print("="*60)

sys.stdout = sys.__stdout__
pySEBAL_code.main(3, inputExcel)

print("\n" + "="*60)
print("Scene 3 processing complete - checking results...")
print("="*60)