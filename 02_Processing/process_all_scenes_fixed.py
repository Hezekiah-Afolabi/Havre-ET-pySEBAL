import sys
sys.path.insert(0, r'C:\Users\hezekiahafolabi')
from SEBAL.pySEBAL import pySEBAL_code

inputExcel = r"C:\Users\hezekiahafolabi\Havre_ET_Project\Havre_SEBAL_FullScene_Config.xlsx"

scenes = [
    (3, '2024-07-24'),
    (4, '2024-08-25'),
    (5, '2024-09-27'),
    (6, '2025-06-10'),
    (7, '2025-07-11'),
    (8, '2025-08-13'),
    (9, '2025-09-21'),
]

for scene_num, date in scenes:
    sys.stdout = sys.__stdout__  # Reset stdout before each scene
    print(f"\n{'='*60}")
    print(f"Processing scene {scene_num}: {date}")
    print(f"{'='*60}\n")
    
    pySEBAL_code.main(scene_num, inputExcel)

sys.stdout = sys.__stdout__
print("\nAll scenes processed!")