import sys
sys.path.insert(0, r'C:\Users\hezekiahafolabi')
from SEBAL.pySEBAL import pySEBAL_code

inputExcel = r"C:\Users\hezekiahafolabi\Havre_ET_Project\Havre_SEBAL_FullScene_Config.xlsx"

scenes = [
    (2, '2024-06-06'),
    (3, '2024-07-24'),
    (4, '2024-08-25'),
    (5, '2024-09-27'),
    (6, '2025-06-10'),
    (7, '2025-07-11'),
    (8, '2025-08-13'),
    (9, '2025-09-21'),
]

for scene_num, date in scenes:
    print(f"\n{'='*60}")
    print(f"Processing scene {scene_num}: {date}")
    print(f"{'='*60}\n")
    
    try:
        pySEBAL_code.main(scene_num, inputExcel)
        print(f"\n✓ Scene {date} completed successfully")
    except Exception as e:
        print(f"\n✗ Scene {date} failed: {e}")

print("\n" + "="*60)
print("All scenes processed!")
print("="*60)