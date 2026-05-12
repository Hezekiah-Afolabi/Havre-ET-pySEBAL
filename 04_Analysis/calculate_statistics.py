import pandas as pd
import numpy as np
from scipy import stats
import matplotlib.pyplot as plt

# Read comparison data
df = pd.read_csv('ET_Comparison_pySEBAL_vs_OpenET.csv')

pysebal = df['ETact_pySEBAL'].values
openet = df['ETact_OpenET_mm'].values

print("="*80)
print("LINEAR RELATIONSHIP ANALYSIS: pySEBAL vs OpenET")
print("="*80)

# 1. LINEAR REGRESSION
slope, intercept, r_value, p_value, std_err = stats.linregress(openet, pysebal)

print(f"\nLinear Regression: pySEBAL = {slope:.4f} × OpenET + {intercept:.4f}")
print(f"  Slope: {slope:.4f}")
print(f"  Intercept: {intercept:.4f} mm/day")
print(f"  p-value: {p_value:.4f}")

# 2. R² (Coefficient of Determination)
r_squared = r_value**2
print(f"\n✓ R² = {r_squared:.4f}")

# 3. RMSE (Root Mean Square Error)
rmse = np.sqrt(np.mean((pysebal - openet)**2))
print(f"✓ RMSE = {rmse:.4f} mm/day")

# 4. MBE (Mean Bias Error)
mbe = np.mean(pysebal - openet)
print(f"✓ MBE = {mbe:.4f} mm/day")

# 5. NSE (Nash-Sutcliffe Efficiency)
mean_observed = np.mean(openet)
nse = 1 - (np.sum((openet - pysebal)**2) / np.sum((openet - mean_observed)**2))
print(f"✓ NSE = {nse:.4f}")

print("\n" + "="*80)
print("INTERPRETATION:")
print("="*80)
print(f"R² = {r_squared:.4f}  → {'Strong' if r_squared > 0.7 else 'Moderate' if r_squared > 0.4 else 'Weak'} correlation")
print(f"RMSE = {rmse:.2f} mm/day → Average error magnitude")
print(f"MBE = {mbe:.2f} mm/day → pySEBAL {'underestimates' if mbe < 0 else 'overestimates'} by {abs(mbe):.2f} mm/day on average")
print(f"NSE = {nse:.4f}  → {'Excellent' if nse > 0.75 else 'Good' if nse > 0.5 else 'Satisfactory' if nse > 0.4 else 'Unsatisfactory'} model performance")
print("="*80)

# Create regression plot
plt.figure(figsize=(10, 8))

# Scatter plot
plt.scatter(openet, pysebal, s=150, alpha=0.7, edgecolors='black', linewidth=1.5, label='Data points')

# Regression line
x_line = np.linspace(openet.min(), openet.max(), 100)
y_line = slope * x_line + intercept
plt.plot(x_line, y_line, 'b-', linewidth=2, label=f'Linear fit: y={slope:.3f}x+{intercept:.3f}')

# 1:1 line
plt.plot([0, 8], [0, 8], 'r--', linewidth=2, label='1:1 Line (perfect agreement)')

# Annotations
for i, date in enumerate(df['Date']):
    plt.annotate(date, (openet[i], pysebal[i]), 
                xytext=(5, 5), textcoords='offset points', fontsize=9)

plt.xlabel('OpenET Ensemble ET (mm/day)', fontsize=12, fontweight='bold')
plt.ylabel('pySEBAL ET (mm/day)', fontsize=12, fontweight='bold')
plt.title('pySEBAL vs OpenET: Linear Relationship\nHavre, Montana Field', fontsize=14, fontweight='bold')

# Add statistics box
textstr = f'R² = {r_squared:.4f}\nRMSE = {rmse:.2f} mm/day\nMBE = {mbe:.2f} mm/day\nNSE = {nse:.4f}\nn = {len(pysebal)}'
plt.text(0.05, 0.95, textstr, transform=plt.gca().transAxes, fontsize=11,
        verticalalignment='top', bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.5))

plt.legend(loc='lower right', fontsize=10)
plt.grid(alpha=0.3)
plt.tight_layout()

plt.savefig('Linear_Relationship_pySEBAL_vs_OpenET.png', dpi=300, bbox_inches='tight')
print("\n✓ Plot saved: Linear_Relationship_pySEBAL_vs_OpenET.png")

# Save statistics to file
stats_summary = pd.DataFrame({
    'Statistic': ['R²', 'RMSE (mm/day)', 'MBE (mm/day)', 'NSE', 'Slope', 'Intercept', 'n'],
    'Value': [r_squared, rmse, mbe, nse, slope, intercept, len(pysebal)]
})

stats_summary.to_csv('Statistical_Analysis_Summary.csv', index=False)
print("✓ Statistics saved: Statistical_Analysis_Summary.csv")

plt.show()