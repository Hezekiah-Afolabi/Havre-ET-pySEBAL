from osgeo import gdal
from pathlib import Path

# Field coordinates
lat = 48.50147466261963
lon = -109.80196693590393

landsat_dir = Path(r"C:\Users\hezekiahafolabi\Havre_ET_Project\Landsat_Data")
dates = ['2024-06-06', '2024-07-24', '2024-08-25', '2024-09-27',
         '2025-06-10', '2025-07-11', '2025-08-13', '2025-09-21']

print(f"Checking if field ({lat}, {lon}) is within each scene...\n")

valid_scenes = []

for date in dates:
    scene_dir = landsat_dir / date
    # Get any SR band to check extent
    sr_files = list(scene_dir.glob("*SR_B4.TIF"))
    
    if sr_files:
        ds = gdal.Open(str(sr_files[0]))
        gt = ds.GetGeoTransform()
        
        # Get image bounds
        minx = gt[0]
        maxx = gt[0] + gt[1] * ds.RasterXSize
        miny = gt[3] + gt[5] * ds.RasterYSize
        maxy = gt[3]
        
        # Check if field is within bounds
        if minx <= lon <= maxx and miny <= lat <= maxy:
            print(f"✓ {date}: Field IS within scene bounds")
            print(f"  Scene bounds: {minx:.4f} to {maxx:.4f} (lon), {miny:.4f} to {maxy:.4f} (lat)")
            valid_scenes.append(date)
        else:
            print(f"✗ {date}: Field is OUTSIDE scene bounds")
            print(f"  Scene bounds: {minx:.4f} to {maxx:.4f} (lon), {miny:.4f} to {maxy:.4f} (lat)")
            print(f"  Field location: {lon:.4f} (lon), {lat:.4f} (lat)")
        
        ds = None

print(f"\nValid scenes with field coverage: {len(valid_scenes)} out of {len(dates)}")
print(f"Valid dates: {valid_scenes}")