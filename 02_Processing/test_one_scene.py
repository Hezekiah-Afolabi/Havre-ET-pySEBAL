import sys
sys.path.insert(0, r'C:\Users\hezekiahafolabi')

from SEBAL.pySEBAL import pySEBAL_code

inputExcel = r"C:\Users\hezekiahafolabi\Havre_ET_Project\Havre_SEBAL_Config.xlsx"

print("Testing pySEBAL with first scene (2024-06-06)...")

try:
    pySEBAL_code.main(2, inputExcel)  # Row 2 = first scene
    print("\n✓ Test successful!")
except Exception as e:
    print(f"\n✗ Test failed:")
    print(f"{type(e).__name__}: {str(e)}")
    import traceback
    traceback.print_exc()