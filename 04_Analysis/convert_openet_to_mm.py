import pandas as pd

# OpenET values in INCHES
openet_inches = {
    '2024-06-06': 0.2643700787401575,
    '2025-07-11': 0.25507874015748033,
    '2025-08-13': 0.293503937007874,
}

# Convert inches to mm (1 inch = 25.4 mm)
openet_mm = {}

print("CONVERTING OPENET VALUES")
print("="*80)

for date, et_inches in openet_inches.items():
    et_mm = et_inches * 25.4
    openet_mm[date] = round(et_mm, 3)
    print(f"{date}: {et_inches:.4f} in = {et_mm:.3f} mm/day")

print("\n" + "="*80)

# Load pySEBAL data
pysebal = pd.read_csv('pySEBAL_ActualET_3scenes.csv')

# Create OpenET dataframe
openet_df = pd.DataFrame({
    'Date': list(openet_mm.keys()),
    'ETact_OpenET_mm': list(openet_mm.values())
})

# Merge
comparison = pd.merge(pysebal, openet_df, on='Date')

# Calculate differences
comparison['Difference_mm'] = comparison['ETact_pySEBAL'] - comparison['ETact_OpenET_mm']
comparison['Percent_Difference'] = (comparison['Difference_mm'] / comparison['ETact_OpenET_mm'] * 100).round(1)

print("\nCOMPARISON: pySEBAL vs OpenET")
print("="*80)
print(comparison[['Date', 'ETact_pySEBAL', 'ETact_OpenET_mm', 'Difference_mm', 'Percent_Difference']])

# Save
comparison.to_csv('ET_Comparison_pySEBAL_vs_OpenET.csv', index=False)

print("\n✓ Saved: ET_Comparison_pySEBAL_vs_OpenET.csv")
print("="*80)