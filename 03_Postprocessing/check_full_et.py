from osgeo import gdal
import numpy as np

et_file = r"C:\Users\hezekiahafolabi\Havre_ET_Project\SEBAL_Output_FullScene\2024-06-06\Output_evapotranspiration\LS9_LS9_ETact_24_30m_20240606.tif"

print("Checking full scene ET output...")
ds = gdal.Open(et_file)
band = ds.GetRasterBand(1)
et_array = band.ReadAsArray()
nodata = band.GetNoDataValue()

print(f"Array shape: {et_array.shape}")
print(f"NoData value: {nodata}")
print(f"Data type: {et_array.dtype}")
print(f"\nArray statistics:")
print(f"  Min: {np.min(et_array):.2f}")
print(f"  Max: {np.max(et_array):.2f}")
print(f"  Mean: {np.mean(et_array):.2f}")

# Check valid data
if nodata is not None:
    valid_data = et_array[et_array != nodata]
    print(f"\nValid data statistics:")
    print(f"  Valid pixels: {len(valid_data):,} out of {et_array.size:,}")
    print(f"  Percentage valid: {100 * len(valid_data) / et_array.size:.2f}%")
    print(f"  Mean ET (valid): {np.mean(valid_data):.2f} mm/day")
    print(f"  Min ET (valid): {np.min(valid_data):.2f} mm/day")
    print(f"  Max ET (valid): {np.max(valid_data):.2f} mm/day")

ds = None
print("\n" + "="*60)
print("SUCCESS! ET values calculated!")