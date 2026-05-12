from osgeo import gdal
import numpy as np

field_x = 588498
field_y = 5372733

ef_file = r"C:\Users\hezekiahafolabi\Havre_ET_Project\SEBAL_Output_FullScene\2024-07-24\Output_energy_balance\LS9_LS9_EFinst_30m_20240724.tif"

ds = gdal.Open(ef_file)
gt = ds.GetGeoTransform()
px = int((field_x - gt[0]) / gt[1])
py = int((field_y - gt[3]) / gt[5])

# Get 21x21 window around field
array = ds.GetRasterBand(1).ReadAsArray(px-10, py-10, 21, 21)

print("EF_inst values in 21x21 window around field:")
print("(Field is at center, marked with X)")
print("="*60)

valid_count = np.sum(array > -9000)
nodata_count = np.sum(array <= -9000)

print(f"Valid pixels:  {valid_count} / 441 ({valid_count/441*100:.1f}%)")
print(f"Nodata pixels: {nodata_count} / 441 ({nodata_count/441*100:.1f}%)")

if valid_count > 0:
    print(f"\nValid EF_inst range: {np.min(array[array > -9000]):.3f} to {np.max(array[array > -9000]):.3f}")

print("\nSample of nearby values:")
for i in range(8, 13):
    row_str = ""
    for j in range(8, 13):
        val = array[i, j]
        if i == 10 and j == 10:
            marker = "X"
        else:
            marker = " "
        if val > -9000:
            row_str += f"{val:6.2f}{marker} "
        else:
            row_str += f"{'----':>6s}{marker} "
    print(row_str)

ds = None