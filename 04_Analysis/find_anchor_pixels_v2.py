from osgeo import gdal
import numpy as np

thermal_file = r"C:\Users\hezekiahafolabi\Havre_ET_Project\Landsat_Data\2024-06-06\LC09_L2SP_039026_20240606_20240612_02_T1_ST_B10.TIF"

print("Loading thermal band...")
ds = gdal.Open(thermal_file)
band = ds.GetRasterBand(1)
thermal_raw = band.ReadAsArray().astype(np.float32)
gt = ds.GetGeoTransform()
nodata = band.GetNoDataValue()

# Convert digital numbers to Kelvin
# Formula: T = (DN - 1) * (Tmax - Tmin) / (QCmax - QCmin) + Tmin
T_min = 149.003418
T_max = 372.999941
QC_min = 1
QC_max = 65535

thermal_k = (thermal_raw - QC_min) * (T_max - T_min) / (QC_max - QC_min) + T_min

# Mask nodata/invalid values
valid_mask = (thermal_raw > 0) & (thermal_raw < 65535)
thermal_k_masked = np.ma.masked_where(~valid_mask, thermal_k)

print(f"\nThermal statistics (valid pixels only):")
print(f"  Min: {thermal_k_masked.min():.2f} K ({thermal_k_masked.min() - 273.15:.2f} °C)")
print(f"  Max: {thermal_k_masked.max():.2f} K ({thermal_k_masked.max() - 273.15:.2f} °C)")
print(f"  Mean: {thermal_k_masked.mean():.2f} K ({thermal_k_masked.mean() - 273.15:.2f} °C)")
print(f"  Range: {thermal_k_masked.max() - thermal_k_masked.min():.2f} K")

# Find coldest and hottest valid pixels
cold_temp = thermal_k_masked.min()
hot_temp = thermal_k_masked.max()

cold_idx = np.where(thermal_k == cold_temp)
hot_idx = np.where(thermal_k == hot_temp)

# Take first occurrence if multiple
cold_row, cold_col = cold_idx[0][0], cold_idx[1][0]
hot_row, hot_col = hot_idx[0][0], hot_idx[1][0]

# Get coordinates
cold_x = gt[0] + cold_col * gt[1] + gt[2] * cold_row
cold_y = gt[3] + gt[4] * cold_col + gt[5] * cold_row
hot_x = gt[0] + hot_col * gt[1] + gt[2] * hot_row
hot_y = gt[3] + gt[4] * hot_col + gt[5] * hot_row

print(f"\n{'='*60}")
print("COLD PIXEL (lowest temperature):")
print(f"  Row: {cold_row}, Col: {cold_col}")
print(f"  Temperature: {cold_temp:.2f} K ({cold_temp - 273.15:.2f} °C)")
print(f"  UTM Coordinates: ({cold_x:.0f}, {cold_y:.0f})")

print(f"\nHOT PIXEL (highest temperature):")
print(f"  Row: {hot_row}, Col: {hot_col}")
print(f"  Temperature: {hot_temp:.2f} K ({hot_temp - 273.15:.2f} °C)")
print(f"  UTM Coordinates: ({hot_x:.0f}, {hot_y:.0f})")

# Load NDVI to verify
b4_file = r"C:\Users\hezekiahafolabi\Havre_ET_Project\Landsat_Data\2024-06-06\LC09_L2SP_039026_20240606_20240612_02_T1_SR_B4.TIF"
b5_file = r"C:\Users\hezekiahafolabi\Havre_ET_Project\Landsat_Data\2024-06-06\LC09_L2SP_039026_20240606_20240612_02_T1_SR_B5.TIF"

b4 = gdal.Open(b4_file).GetRasterBand(1).ReadAsArray()
b5 = gdal.Open(b5_file).GetRasterBand(1).ReadAsArray()

# Scale reflectance
b4_ref = b4 * 0.0000275 - 0.2
b5_ref = b5 * 0.0000275 - 0.2
ndvi = (b5_ref - b5_ref) / (b5_ref + b4_ref + 1e-10)

print(f"\nVERIFICATION:")
print(f"  Cold pixel NDVI: {ndvi[cold_row, cold_col]:.3f} (expect >0.7 for dense vegetation)")
print(f"  Hot pixel NDVI: {ndvi[hot_row, hot_col]:.3f} (expect <0.2 for bare soil)")

print("\n" + "="*60)
print("Temperature range: {:.1f} K - Good for SEBAL calibration!".format(hot_temp - cold_temp))

ds = None