from osgeo import gdal
import numpy as np

scenes = [
    ('2024-06-06', 'WORKING'),
    ('2024-07-24', 'FAILED'),
]

print("Comparing input data between working and failed scenes:")
print("="*80)

for date, status in scenes:
    print(f"\n{date} ({status}):")
    
    # Check meteorological inputs
    temp_file = rf"C:\Users\hezekiahafolabi\Havre_ET_Project\Meteo_Inputs_Full\LS9_LS9_temp_inst_30m_{date}.tif"
    wind_file = rf"C:\Users\hezekiahafolabi\Havre_ET_Project\Meteo_Inputs_Full\LS9_LS9_wind_inst_30m_{date}.tif"
    
    for name, filepath in [('Temperature', temp_file), ('Wind', wind_file)]:
        try:
            ds = gdal.Open(filepath)
            array = ds.GetRasterBand(1).ReadAsArray()
            valid = array[array > -9000]
            
            if len(valid) > 0:
                unique_vals = len(np.unique(valid))
                print(f"  {name:12s}: Min={np.min(valid):.2f}, Max={np.max(valid):.2f}, Unique={unique_vals}")
                if unique_vals == 1:
                    print(f"               ⚠ UNIFORM! (all pixels = {valid[0]:.2f})")
            else:
                print(f"  {name:12s}: NO DATA")
            ds = None
        except:
            print(f"  {name:12s}: FILE NOT FOUND")
    
    # Check surface temperature range
    surf_temp_file = rf"C:\Users\hezekiahafolabi\Havre_ET_Project\SEBAL_Output_FullScene\{date}\Output_vegetation\LS9_LS9_surface_temp_sharpened_30m_{date}.tif"
    try:
        ds = gdal.Open(surf_temp_file)
        array = ds.GetRasterBand(1).ReadAsArray()
        valid = array[array > -9000]
        
        if len(valid) > 0:
            print(f"  Surface Temp: Min={np.min(valid):.1f}K, Max={np.max(valid):.1f}K, Range={np.max(valid)-np.min(valid):.1f}K")
        ds = None
    except:
        print(f"  Surface Temp: FILE NOT FOUND")

print("\n" + "="*80)