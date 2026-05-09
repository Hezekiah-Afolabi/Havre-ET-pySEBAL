from osgeo import gdal
from pathlib import Path

field_x = 588498
field_y = 5372733

def get_pixel(filepath, x, y):
    ds = gdal.Open(str(filepath))
    gt = ds.GetGeoTransform()
    px = int((x - gt[0]) / gt[1])
    py = int((y - gt[3]) / gt[5])
    val = ds.GetRasterBand(1).ReadAsArray()[py, px]
    ds = None
    return val

for scene_num, date in [(5, '2024-09-27'), (9, '2025-09-21')]:
    print(f"\nScene {scene_num} ({date}) - Energy Balance at Field:")
    print("="*60)
    
    base = Path(rf"C:\Users\hezekiahafolabi\Havre_ET_Project\SEBAL_Output_FullScene\{date}")
    
    rn = get_pixel(list((base / "Output_energy_balance").glob("*Rn_inst*.tif"))[0], field_x, field_y)
    g = get_pixel(list((base / "Output_energy_balance").glob("*G_inst*.tif"))[0], field_x, field_y)
    h = get_pixel(list((base / "Output_energy_balance").glob("*h_inst*.tif"))[0], field_x, field_y)
    le = get_pixel(list((base / "Output_energy_balance").glob("*LEinst*.tif"))[0], field_x, field_y)
    ef = get_pixel(list((base / "Output_energy_balance").glob("*EFinst*.tif"))[0], field_x, field_y)
    
    print(f"  Rn:  {rn:8.2f} W/m²")
    print(f"  G:   {g:8.2f} W/m²")
    print(f"  H:   {h:8.2f} W/m²")
    print(f"  LE:  {le:8.2f} W/m²")
    print(f"  EF:  {ef:8.4f}")
    
    if le > 0:
        print(f"  ✓ LE is POSITIVE!")
        etact = get_pixel(list((base / "Output_evapotranspiration").glob("*ETact*.tif"))[0], field_x, field_y)
        print(f"  ETact: {etact:.2f} mm/day")
    else:
        print(f"  ✗ LE is negative or zero")