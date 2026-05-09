import pandas as pd
import numpy as np
from scipy import stats
import matplotlib.pyplot as plt

# OpenET Reference ET values in INCHES
openet_etr_inches = {
    '2024-06-06': 0.2428740157480315,
    '2024-07-24': 0.36035433070866146,
    '2024-08-25': 0.21090551181102365,
    '2024-09-27': 0.2175984251968504,
    '2025-06-10': 0.25866141732283465,
    '2025-07-11': 0.24736220472440948,
    '2025-08-13': 0.2918503937007874,
    '2025-09-21': 0.26940944881889767,
}

# Convert inches to mm (1 inch = 25.4 mm)
openet_etr_mm = {}

print("CONVERTING OPENET REFERENCE ET VALUES")
print("="*80)

for date, etr_inches in openet_etr_inches.items():
    etr_mm = etr_inches * 25.4
    openet_etr_mm[date] = round(etr_mm, 3)
    print(f"{date}: {etr_inches:.4f} in = {etr_mm:.3f} mm/day")

print("\n" + "="*80)

# Load pySEBAL potential ET
pysebal = pd.read_csv('pySEBAL_PotentialET_8scenes.csv')

# Create OpenET dataframe
openet_df = pd.DataFrame({
    'Date': list(openet_etr_mm.keys()),
    'ETref_OpenET_mm': list(openet_etr_mm.values())
})

# Merge
comparison = pd.merge(pysebal, openet_df, on='Date')

# Calculate differences
comparison['Difference_mm'] = comparison['ETpot_pySEBAL'] - comparison['ETref_OpenET_mm']
comparison['Percent_Difference'] = (comparison['Difference_mm'] / comparison['ETref_OpenET_mm'] * 100).round(1)

print("\nCOMPARISON: pySEBAL Potential ET vs OpenET Reference ET")
print("="*80)
print(comparison[['Date', 'ETpot_pySEBAL', 'ETref_OpenET_mm', 'Difference_mm', 'Percent_Difference']].to_string(index=False))

# STATISTICAL ANALYSIS
pysebal_vals = comparison['ETpot_pySEBAL'].values
openet_vals = comparison['ETref_OpenET_mm'].values

# Linear regression
slope, intercept, r_value, p_value, std_err = stats.linregress(openet_vals, pysebal_vals)
r_squared = r_value**2

# Metrics
rmse = np.sqrt(np.mean((pysebal_vals - openet_vals)**2))
mbe = np.mean(pysebal_vals - openet_vals)
mean_observed = np.mean(openet_vals)
nse = 1 - (np.sum((openet_vals - pysebal_vals)**2) / np.sum((openet_vals - mean_observed)**2))

print("\n" + "="*80)
print("STATISTICAL METRICS:")
print("="*80)
print(f"✓ R² = {r_squared:.4f}")
print(f"✓ RMSE = {rmse:.4f} mm/day")
print(f"✓ MBE = {mbe:.4f} mm/day")
print(f"✓ NSE = {nse:.4f}")
print(f"  Slope = {slope:.4f}")
print(f"  Intercept = {intercept:.4f}")
print(f"  n = {len(pysebal_vals)}")

# Save
comparison.to_csv('PotentialET_Comparison_8scenes.csv', index=False)

stats_df = pd.DataFrame({
    'Statistic': ['R²', 'RMSE (mm/day)', 'MBE (mm/day)', 'NSE', 'Slope', 'Intercept', 'n'],
    'Value': [r_squared, rmse, mbe, nse, slope, intercept, len(pysebal_vals)]
})
stats_df.to_csv('PotentialET_Statistics.csv', index=False)

print("\n✓ Saved: PotentialET_Comparison_8scenes.csv")
print("✓ Saved: PotentialET_Statistics.csv")

# CREATE PLOT
plt.figure(figsize=(12, 8))

plt.scatter(openet_vals, pysebal_vals, s=150, alpha=0.7, edgecolors='black', linewidth=1.5, label='Data points')

# Regression line
x_line = np.linspace(min(openet_vals), max(openet_vals), 100)
y_line = slope * x_line + intercept
plt.plot(x_line, y_line, 'b-', linewidth=2, label=f'Linear fit: y={slope:.3f}x+{intercept:.3f}')

# 1:1 line
max_val = max(max(openet_vals), max(pysebal_vals))
plt.plot([0, max_val], [0, max_val], 'r--', linewidth=2, label='1:1 Line')

# Annotations
for i, date in enumerate(comparison['Date']):
    plt.annotate(date, (openet_vals[i], pysebal_vals[i]), 
                xytext=(5, 5), textcoords='offset points', fontsize=9)

plt.xlabel('OpenET Reference ET (mm/day)', fontsize=12, fontweight='bold')
plt.ylabel('pySEBAL Potential ET (mm/day)', fontsize=12, fontweight='bold')
plt.title('pySEBAL Potential ET vs OpenET Reference ET (8 Scenes)\nHavre, Montana Field', 
          fontsize=14, fontweight='bold')

# Statistics box
textstr = f'R² = {r_squared:.4f}\nRMSE = {rmse:.2f} mm/day\nMBE = {mbe:.2f} mm/day\nNSE = {nse:.4f}\nn = {len(pysebal_vals)}'
plt.text(0.05, 0.95, textstr, transform=plt.gca().transAxes, fontsize=11,
        verticalalignment='top', bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.5))

plt.legend(loc='lower right', fontsize=10)
plt.grid(alpha=0.3)
plt.tight_layout()

plt.savefig('PotentialET_Comparison_8scenes.png', dpi=300, bbox_inches='tight')
print("✓ Plot saved: PotentialET_Comparison_8scenes.png")

plt.show()