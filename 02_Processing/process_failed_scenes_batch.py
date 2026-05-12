import sys
sys.path.insert(0, r'C:\Users\hezekiahafolabi')
from SEBAL.pySEBAL import pySEBAL_code

inputExcel = r"C:\Users\hezekiahafolabi\Havre_ET_Project\Havre_SEBAL_FullScene_Config.xlsx"

failed_scenes = [
    (3, '2024-07-24'),
    (4, '2024-08-25'),
    (5, '2024-09-27'),
    (6, '2025-06-10'),
    (9, '2025-09-21'),
]

print("BATCH PROCESSING FAILED SCENES WITH CONSTRAINED ANCHORS")
print("="*60)
print("Expected time: ~75 minutes (5 scenes × 15 min)")
print("="*60)

for scene_num, date in failed_scenes:
    sys.stdout = sys.__stdout__
    print(f"\n{'='*60}")
    print(f"Processing Scene {scene_num}: {date}")
    print(f"{'='*60}")
    
    pySEBAL_code.main(scene_num, inputExcel)

sys.stdout = sys.__stdout__
print("\n" + "="*60)
print("BATCH PROCESSING COMPLETE")
print("="*60)