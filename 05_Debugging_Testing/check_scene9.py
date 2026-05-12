from osgeo import gdal

field_x = 588498
field_y = 5372733

et_file = r"C:\Users\hezekiahafolabi\Havre_ET_Project\SEBAL_Output_FullScene\2024-08-02\Output_evapotranspiration\*ETact_24*.tif"

import glob
files = glob.glob(et_file)

if files:
    ds = gdal.Open(files[0])
    gt = ds.GetGeoTransform()
    px = int((field_x - gt[0]) / gt[1])
    py = int((field_y - gt[3]) / gt[5])
    etact = ds.GetRasterBand(1).ReadAsArray()[py, px]
    
    if etact > 0 and etact < 100:
        print(f"✓ Scene 9 (2024-08-02) SUCCESS: ETact = {etact:.2f} mm/day")
    else:
        print(f"✗ Scene 9 FAILED: ETact = {etact:.2f}")
    ds = None
else:
    print("✗ Output files not found")