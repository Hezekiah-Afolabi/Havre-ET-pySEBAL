from osgeo import gdal
import numpy as np

thermal_file = r"C:\Users\hezekiahafolabi\Havre_ET_Project\Landsat_Data\2024-06-06\LC09_L2SP_039026_20240606_20240612_02_T1_ST_B10.TIF"

print("Finding moderate anchor temperatures using percentiles...\n")

ds = gdal.Open(thermal_file)
band = ds.GetRasterBand(1)
thermal_raw = band.ReadAsArray().astype(np.float32)

# Convert to Kelvin
T_min = 149.003418
T_max = 372.999941
QC_min = 1
QC_max = 65535

thermal_k = (thermal_raw - QC_min) * (T_max - T_min) / (QC_max - QC_min) + T_min

# Mask nodata/invalid
valid_mask = (thermal_raw > 0) & (thermal_raw < 65535)
thermal_k_valid = thermal_k[valid_mask]

print("Temperature statistics (valid pixels):")
print(f"  Min:     {np.min(thermal_k_valid):.2f} K ({np.min(thermal_k_valid) - 273.15:.2f} °C)")
print(f"  5th %:   {np.percentile(thermal_k_valid, 5):.2f} K ({np.percentile(thermal_k_valid, 5) - 273.15:.2f} °C)")
print(f"  25th %:  {np.percentile(thermal_k_valid, 25):.2f} K ({np.percentile(thermal_k_valid, 25) - 273.15:.2f} °C)")
print(f"  Median:  {np.median(thermal_k_valid):.2f} K ({np.median(thermal_k_valid) - 273.15:.2f} °C)")
print(f"  75th %:  {np.percentile(thermal_k_valid, 75):.2f} K ({np.percentile(thermal_k_valid, 75) - 273.15:.2f} °C)")
print(f"  95th %:  {np.percentile(thermal_k_valid, 95):.2f} K ({np.percentile(thermal_k_valid, 95) - 273.15:.2f} °C)")
print(f"  Max:     {np.max(thermal_k_valid):.2f} K ({np.max(thermal_k_valid) - 273.15:.2f} °C)")

# Field temperature for reference
field_row, field_col = 1735, 440
field_temp = thermal_k[field_row, field_col]
print(f"\n  Field:   {field_temp:.2f} K ({field_temp - 273.15:.2f} °C)")

print("\n" + "="*60)
print("RECOMMENDED ANCHOR TEMPERATURES:")
print("\nOption 1 - Conservative (10th/90th percentiles):")
cold_10 = np.percentile(thermal_k_valid, 10)
hot_90 = np.percentile(thermal_k_valid, 90)
print(f"  Cold: {cold_10:.2f} K ({cold_10 - 273.15:.2f} °C)")
print(f"  Hot:  {hot_90:.2f} K ({hot_90 - 273.15:.2f} °C)")
print(f"  Range: {hot_90 - cold_10:.2f} K")

print("\nOption 2 - Moderate (5th/85th percentiles):")
cold_5 = np.percentile(thermal_k_valid, 5)
hot_85 = np.percentile(thermal_k_valid, 85)
print(f"  Cold: {cold_5:.2f} K ({cold_5 - 273.15:.2f} °C)")
print(f"  Hot:  {hot_85:.2f} K ({hot_85 - 273.15:.2f} °C)")
print(f"  Range: {hot_85 - cold_5:.2f} K")

print("\nOption 3 - Aggressive (5th/95th percentiles - original approach):")
cold_5 = np.percentile(thermal_k_valid, 5)
hot_95 = np.percentile(thermal_k_valid, 95)
print(f"  Cold: {cold_5:.2f} K ({cold_5 - 273.15:.2f} °C)")
print(f"  Hot:  {hot_95:.2f} K ({hot_95 - 273.15:.2f} °C)")
print(f"  Range: {hot_95 - cold_5:.2f} K")

print("\n" + "="*60)
print("ANALYSIS:")
if field_temp > hot_90:
    print(f"Field temp ({field_temp:.2f} K) is HOTTER than 90th percentile!")
    print("This explains why sensible heat is overestimated.")
    print("Recommendation: Use Option 1 or adjust hot pixel upward.")
else:
    print(f"Field temp ({field_temp:.2f} K) is within normal range.")
    print("Recommendation: Use Option 2 for moderate calibration.")

ds = None