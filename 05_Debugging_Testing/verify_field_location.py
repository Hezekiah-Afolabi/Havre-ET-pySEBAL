from osgeo import gdal
import numpy as np

# Get correct pixel location from one of the output files
et_file = r"C:\Users\hezekiahafolabi\Havre_ET_Project\SEBAL_Output_FullScene\2024-06-06\Output_evapotranspiration\LS9_LS9_ETpot_24_30m_20240606.tif"

field_x = 588498
field_y = 5372733

ds = gdal.Open(et_file)
gt = ds.GetGeoTransform()

# Calculate pixel coordinates
px = int((field_x - gt[0]) / gt[1])
py = int((field_y - gt[3]) / gt[5])

print(f"Field UTM coordinates: ({field_x}, {field_y})")
print(f"Pixel coordinates: Row {py}, Col {px}")
print(f"Array dimensions: {ds.RasterYSize} rows × {ds.RasterXSize} cols")

# Now get thermal temperature at correct location
thermal_file = r"C:\Users\hezekiahafolabi\Havre_ET_Project\Landsat_Data\2024-06-06\LC09_L2SP_039026_20240606_20240612_02_T1_ST_B10.TIF"
ds_thermal = gdal.Open(thermal_file)
thermal_raw = ds_thermal.GetRasterBand(1).ReadAsArray()

# Convert to Kelvin
T_min = 149.003418
T_max = 372.999941
QC_min = 1
QC_max = 65535
thermal_k = (thermal_raw - QC_min) * (T_max - T_min) / (QC_max - QC_min) + T_min

field_temp = thermal_k[py, px]
field_raw = thermal_raw[py, px]

print(f"\nField thermal values:")
print(f"  Raw DN: {field_raw}")
print(f"  Temperature: {field_temp:.2f} K ({field_temp - 273.15:.2f} °C)")

# Compare with surface temp from output
surf_temp_file = r"C:\Users\hezekiahafolabi\Havre_ET_Project\SEBAL_Output_FullScene\2024-06-06\Output_vegetation\LS9_LS9_surface_temp_sharpened_30m_20240606.tif"
ds_surf = gdal.Open(surf_temp_file)
surf_temp = ds_surf.GetRasterBand(1).ReadAsArray()[py, px]

print(f"  Surface temp (processed): {surf_temp:.2f} K ({surf_temp - 273.15:.2f} °C)")

print("\n" + "="*60)
if field_temp > 320:
    print("Field is HOT - this explains the high sensible heat!")
elif field_temp < 290:
    print("Field is COLD or nodata")
else:
    print("Field temperature is moderate")

ds = None
ds_thermal = None
ds_surf = None