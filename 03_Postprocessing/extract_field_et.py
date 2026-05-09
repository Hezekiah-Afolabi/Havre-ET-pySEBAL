from osgeo import gdal
import numpy as np

# Field coordinates (UTM Zone 12N)
field_x = 588498
field_y = 5372733

et_file = r"C:\Users\hezekiahafolabi\Havre_ET_Project\SEBAL_Output_FullScene\2024-06-06\Output_evapotranspiration\LS9_LS9_ETact_24_30m_20240606.tif"

print("Extracting ET at Havre field location...")
print(f"Field coordinates: ({field_x}, {field_y}) UTM Zone 12N\n")

ds = gdal.Open(et_file)
band = ds.GetRasterBand(1)
gt = ds.GetGeoTransform()

# Convert coordinates to pixel indices
px = int((field_x - gt[0]) / gt[1])
py = int((field_y - gt[3]) / gt[5])

print(f"Pixel location: Row {py}, Col {px}")

# Extract value
et_array = band.ReadAsArray()
et_value = et_array[py, px]

print(f"ET at field: {et_value:.3f} mm/day")

# Extract 3x3 window around field
window_size = 3
half = window_size // 2
window = et_array[py-half:py+half+1, px-half:px+half+1]

valid_window = window[window != -9999]
if len(valid_window) > 0:
    print(f"\n3x3 pixel window around field:")
    print(f"  Mean: {np.mean(valid_window):.3f} mm/day")
    print(f"  Std: {np.std(valid_window):.3f} mm/day")
    print(f"  Min: {np.min(valid_window):.3f} mm/day")
    print(f"  Max: {np.max(valid_window):.3f} mm/day")

ds = None
print("\n" + "="*60)
print("Field ET extracted successfully!")