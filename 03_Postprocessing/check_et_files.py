from osgeo import gdal
import numpy as np
from pathlib import Path

output_dir = Path(r"C:\Users\hezekiahafolabi\Havre_ET_Project\SEBAL_Output")
date = '2024-06-06'

et_dir = output_dir / date / "Output_evapotranspiration"
et_file = list(et_dir.glob("*ETact_24*.tif"))[0]

print(f"Checking: {et_file.name}\n")

ds = gdal.Open(str(et_file))
band = ds.GetRasterBand(1)
et_array = band.ReadAsArray()
nodata = band.GetNoDataValue()

print(f"Array shape: {et_array.shape}")
print(f"NoData value: {nodata}")
print(f"Data type: {et_array.dtype}")
print(f"\nArray statistics:")
print(f"  Min: {np.min(et_array)}")
print(f"  Max: {np.max(et_array)}")
print(f"  Mean: {np.mean(et_array)}")
print(f"  Unique values count: {len(np.unique(et_array))}")
print(f"\nFirst 10 unique values:")
print(np.unique(et_array)[:10])

# Check if entire array is nodata
if nodata is not None:
    non_nodata_count = np.sum(et_array != nodata)
    print(f"\nNon-nodata pixels: {non_nodata_count} out of {et_array.size}")
    print(f"Percentage valid: {100 * non_nodata_count / et_array.size:.2f}%")

ds = None