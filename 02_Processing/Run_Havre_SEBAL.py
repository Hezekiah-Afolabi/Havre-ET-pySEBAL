import sys
sys.path.insert(0, r'C:\Users\hezekiahafolabi')

from SEBAL.pySEBAL import pySEBAL_code

# Path to our configured Excel file
inputExcel = r"C:\Users\hezekiahafolabi\Havre_ET_Project\Havre_SEBAL_Config.xlsx"

print("="*60)
print("Running pySEBAL for Havre Field ET Analysis")
print("="*60)

# Process all 8 scenes (rows 2-9 in Excel)
for number in range(2, 10):
    print(f"\nProcessing scene {number-1}/8...")
    try:
        pySEBAL_code.main(number, inputExcel)
        print(f"✓ Scene {number-1} completed successfully")
    except Exception as e:
        print(f"✗ Scene {number-1} failed with error:")
        print(f"  {str(e)}")
        # Continue with next scene even if one fails
        continue

print("\n" + "="*60)
print("pySEBAL processing complete!")
print("="*60)