from osgeo import gdal
import numpy as np

ef_file = r"C:\Users\hezekiahafolabi\Havre_ET_Project\SEBAL_Output_FullScene\2024-07-24\Output_energy_balance\LS9_LS9_EFinst_30m_20240724.tif"

print("Checking entire Scene 3 EF_inst raster...")

ds = gdal.Open(ef_file)
array = ds.GetRasterBand(1).ReadAsArray()

total_pixels = array.size
valid_pixels = np.sum(array > -9000)
nodata_pixels = np.sum(array <= -9000)

print("="*60)
print(f"Total pixels:    {total_pixels:,}")
print(f"Valid pixels:    {valid_pixels:,} ({valid_pixels/total_pixels*100:.2f}%)")
print(f"Nodata pixels:   {nodata_pixels:,} ({nodata_pixels/total_pixels*100:.2f}%)")

if valid_pixels > 0:
    valid_data = array[array > -9000]
    print(f"\nValid EF_inst statistics:")
    print(f"  Min:     {np.min(valid_data):.4f}")
    print(f"  Median:  {np.median(valid_data):.4f}")
    print(f"  Max:     {np.max(valid_data):.4f}")
    
    # Check if any valid pixels are near 0.24 (expected EF for working scenes)
    reasonable = np.sum((valid_data > 0.1) & (valid_data < 0.8))
    print(f"  Reasonable EF (0.1-0.8): {reasonable:,} pixels")
else:
    print("\n✗ ENTIRE SCENE IS NODATA!")
    print("\nThis means the energy balance calculation failed completely.")
    print("Possible causes:")
    print("  1. LE calculation produced all negative/invalid values")
    print("  2. Available energy (Rn - G) was invalid")
    print("  3. Division by zero in EF = LE / (Rn - G)")

ds = None