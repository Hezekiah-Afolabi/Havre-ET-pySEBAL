import sys
sys.path.insert(0, r'C:\Users\hezekiahafolabi')
from SEBAL.pySEBAL import pySEBAL_code

inputExcel = r"C:\Users\hezekiahafolabi\Havre_ET_Project\Havre_SEBAL_FullScene_Config.xlsx"

scenes = [
    (10, '2024-08-02', 'Cold=312.8K, Hot=331.3K'),
    (11, '2024-08-17', 'Cold=302.8K, Hot=316.3K'),
]

print("PROCESSING NEW SCENES 10 AND 11")
print("="*60)
print("Estimated time: ~30 minutes")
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
print("PROCESSING COMPLETE")
print("="*60)