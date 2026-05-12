from osgeo import gdal
import numpy as np
import matplotlib.pyplot as plt

# Open thermal band from full scene
thermal_file = r"C:\Users\hezekiahafolabi\Havre_ET_Project\Landsat_Data\2024-06-06\LC09_L2SP_039026_20240606_20240612_02_T1_ST_B10.TIF"

print("Loading thermal band...")
ds = gdal.Open(thermal_file)
band = ds.GetRasterBand(1)
thermal = band.ReadAsArray()
gt = ds.GetGeoTransform()

# Convert to temperature (Kelvin) - Level-2 data needs scale factor
scale_factor = 0.00341802
add_offset = 149.0
thermal_k = thermal * scale_factor + add_offset

print(f"Thermal statistics:")
print(f"  Min: {np.min(thermal_k):.2f} K")
print(f"  Max: {np.max(thermal_k):.2f} K")
print(f"  Mean: {np.mean(thermal_k):.2f} K")
print(f"  Range: {np.max(thermal_k) - np.min(thermal_k):.2f} K")

# Find hottest and coldest pixels
hot_idx = np.unravel_index(np.argmax(thermal_k), thermal_k.shape)
cold_idx = np.unravel_index(np.argmin(thermal_k), thermal_k.shape)

print(f"\nColdest pixel:")
print(f"  Row: {cold_idx[0]}, Col: {cold_idx[1]}")
print(f"  Temperature: {thermal_k[cold_idx]:.2f} K")
print(f"  X: {gt[0] + cold_idx[1] * gt[1]:.0f}")
print(f"  Y: {gt[3] + cold_idx[0] * gt[5]:.0f}")

print(f"\nHottest pixel:")
print(f"  Row: {hot_idx[0]}, Col: {hot_idx[1]}")
print(f"  Temperature: {thermal_k[hot_idx]:.2f} K")
print(f"  X: {gt[0] + hot_idx[1] * gt[1]:.0f}")
print(f"  Y: {gt[3] + hot_idx[0] * gt[5]:.0f}")

# Check NDVI at these locations to verify
ndvi_file = r"C:\Users\hezekiahafolabi\Havre_ET_Project\Landsat_Data\2024-06-06\LC09_L2SP_039026_20240606_20240612_02_T1_SR_B4.TIF"
ds_b4 = gdal.Open(ndvi_file)
b4 = ds_b4.GetRasterBand(1).ReadAsArray()
ds_b4 = None

ndvi_file_b5 = r"C:\Users\hezekiahafolabi\Havre_ET_Project\Landsat_Data\2024-06-06\LC09_L2SP_039026_20240606_20240612_02_T1_SR_B5.TIF"
ds_b5 = gdal.Open(ndvi_file_b5)
b5 = ds_b5.GetRasterBand(1).ReadAsArray()
ds_b5 = None

# Calculate NDVI (with scale factor 0.0000275 and offset -0.2)
b4_scaled = b4 * 0.0000275 - 0.2
b5_scaled = b5 * 0.0000275 - 0.2
ndvi = (b5_scaled - b4_scaled) / (b5_scaled + b4_scaled + 1e-10)

print(f"\nNDVI at cold pixel: {ndvi[cold_idx]:.3f} (should be high for vegetation)")
print(f"NDVI at hot pixel: {ndvi[hot_idx]:.3f} (should be low for bare soil)")

print("\n" + "="*60)
print("Pixel coordinates identified!")
print("These can be hardcoded into pySEBAL if needed.")

ds = None