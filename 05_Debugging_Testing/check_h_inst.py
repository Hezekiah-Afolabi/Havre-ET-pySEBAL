from osgeo import gdal
import numpy as np

h_file = r"C:\Users\hezekiahafolabi\Havre_ET_Project\SEBAL_Output_FullScene\2024-07-24\Output_energy_balance\LS9_LS9_h_inst_30m_20240724.tif"

print("Checking h_inst (sensible heat) for Scene 3:")
print("="*60)

ds = gdal.Open(h_file)
array = ds.GetRasterBand(1).ReadAsArray()

valid = array[array > -9000]
total = array.size
valid_count = len(valid)

print(f"Valid pixels: {valid_count:,} / {total:,} ({valid_count/total*100:.1f}%)")

if valid_count > 0:
    print(f"\nh_inst statistics:")
    print(f"  Min:    {np.min(valid):10.2f} W/m²")
    print(f"  Median: {np.median(valid):10.2f} W/m²")
    print(f"  Max:    {np.max(valid):10.2f} W/m²")
    
    # Check for extreme values
    negative = np.sum(valid < 0)
    very_high = np.sum(valid > 1000)
    
    if negative > 0:
        print(f"\n  ⚠ Negative H: {negative:,} pixels ({negative/valid_count*100:.1f}%)")
    if very_high > 0:
        print(f"  ⚠ Very high H (>1000): {very_high:,} pixels ({very_high/valid_count*100:.1f}%)")
else:
    print("\n✗ ALL NODATA!")

# Check field location
field_x = 588498
field_y = 5372733
gt = ds.GetGeoTransform()
px = int((field_x - gt[0]) / gt[1])
py = int((field_y - gt[3]) / gt[5])
field_h = array[py, px]

print(f"\nField h_inst: {field_h:.2f} W/m²")

ds = None