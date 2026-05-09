import sys
sys.path.insert(0, r'C:\Users\hezekiahafolabi')
from SEBAL.pySEBAL import pySEBAL_code

inputExcel = r"C:\Users\hezekiahafolabi\Havre_ET_Project\Havre_SEBAL_FullScene_Config.xlsx"

scenes = [
    (5, '2024-09-27', 'Cold=298.7K, Hot=308.3K, spread=9.6K'),
    (6, '2025-06-10', 'Cold=306.2K, Hot=322.9K, spread=16.8K'),
    (9, '2025-09-21', 'Cold=301.8K, Hot=314.0K, spread=12.2K'),
]

print("BATCH PROCESSING SCENES 5, 6, 9")
print("="*60)
print("Estimated time: ~45 minutes")
print("="*60)

for scene_num, date, anchors in scenes:
    sys.stdout = sys.__stdout__
    print(f"\n{'='*60}")
    print(f"Scene {scene_num}: {date}")
    print(f"Anchors: {anchors}")
    print(f"{'='*60}")
    
    pySEBAL_code.main(scene_num, inputExcel)

sys.stdout = sys.__stdout__
print("\n" + "="*60)
print("BATCH COMPLETE - Checking results...")
print("="*60)