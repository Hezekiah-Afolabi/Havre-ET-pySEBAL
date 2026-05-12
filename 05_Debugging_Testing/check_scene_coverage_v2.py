from osgeo import gdal, osr
from pathlib import Path

# Field coordinates (WGS84 lat/lon)
lat = 48.50147466261963
lon = -109.80196693590393

# Create coordinate transformation
source_srs = osr.SpatialReference()
source_srs.ImportFromEPSG(4326)  # WGS84

landsat_dir = Path(r"C:\Users\hezekiahafolabi\Havre_ET_Project\Landsat_Data")
dates = ['2024-06-06', '2024-07-24', '2024-08-25', '2024-09-27',
         '2025-06-10', '2025-07-11', '2025-08-13', '2025-09-21']

print(f"Checking if field ({lat}, {lon}) is within each scene...\n")

valid_scenes = []

for date in dates:
    scene_dir = landsat_dir / date
    sr_files = list(scene_dir.glob("*SR_B4.TIF"))
    
    if sr_files:
        ds = gdal.Open(str(sr_files[0]))
        
        # Get the image's spatial reference
        target_srs = osr.SpatialReference()
        target_srs.ImportFromWkt(ds.GetProjection())
        
        # Create transformation
        transform = osr.CoordinateTransformation(source_srs, target_srs)
        
        # Transform field coordinates to image projection
        field_x, field_y, _ = transform.TransformPoint(lon, lat)
        
        # Get image bounds in its native projection
        gt = ds.GetGeoTransform()
        minx = gt[0]
        maxx = gt[0] + gt[1] * ds.RasterXSize
        miny = gt[3] + gt[5] * ds.RasterYSize
        maxy = gt[3]
        
        # Check if field is within bounds
        if minx <= field_x <= maxx and miny <= field_y <= maxy:
            print(f"✓ {date}: Field IS within scene")
            print(f"  Field in UTM: ({field_x:.2f}, {field_y:.2f})")
            valid_scenes.append(date)
        else:
            print(f"✗ {date}: Field is OUTSIDE scene")
            print(f"  Field in UTM: ({field_x:.2f}, {field_y:.2f})")
            print(f"  Scene bounds: {minx:.2f} to {maxx:.2f} (X), {miny:.2f} to {maxy:.2f} (Y)")
        
        ds = None

print(f"\n{'='*60}")
print(f"Valid scenes: {len(valid_scenes)} out of {len(dates)}")
print(f"Dates: {valid_scenes}")