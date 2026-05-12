from osgeo import gdal

field_x = 588498
field_y = 5372733

ef_file = r"C:\Users\hezekiahafolabi\Havre_ET_Project\SEBAL_Output_FullScene\2024-08-25\Output_evapotranspiration\LS9_LS9_ETact_24_30m_20240825.tif"

ds = gdal.Open(ef_file)
band = ds.GetRasterBand(1)
gt = ds.GetGeoTransform()
px = int((field_x - gt[0]) / gt[1])
py = int((field_y - gt[3]) / gt[5])
array = band.ReadAsArray()
etact = array[py, px]
ds = None

print(f"Scene 4 (2024-08-25) ETact: {etact:.2f} mm/day")
if etact > 0 and etact < 100:
    print("✓ SUCCESS!")
else:
    print("✗ FAILED")