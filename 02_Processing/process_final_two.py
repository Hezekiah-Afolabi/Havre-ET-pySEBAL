import sys
sys.path.insert(0, r'C:\Users\hezekiahafolabi')
from SEBAL.pySEBAL import pySEBAL_code

inputExcel = r"C:\Users\hezekiahafolabi\Havre_ET_Project\Havre_SEBAL_FullScene_Config.xlsx"

for scene_num, date in [(9, '2024-08-02'), (10, '2024-08-17')]:
    sys.stdout = sys.__stdout__
    print(f"\n{'='*60}")
    print(f"Scene {scene_num}: {date}")
    print(f"{'='*60}")
    pySEBAL_code.main(scene_num, inputExcel)

print("\n✓ DONE")