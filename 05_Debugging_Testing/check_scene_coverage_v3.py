from osgeo import gdal
from pyproj import Transformer
from pathlib import Path

# Field coordinates (WGS84 lat/lon)
lat = 48.50147466261963
lon = -109.80196693590393

landsat_dir = Path(r"C:\Users\hezekiahafolabi\Havre_ET_Project\Landsat_Data")
dates = ['2024-06-06', '2024-07-24', '2024-08-25', '2024-09-27',
         '2025-06-10', '2025-07-11', '2025-08-13', '2025-09-21']

print(f"Field coordinates: {lat}°N, {lon}°E\n")

valid_scenes = []

for date in dates:
    scene_dir = landsat_dir / date
    sr_files = list(scene_dir.glob("*SR_B4.TIF"))
    
    if sr_files:
        ds = gdal.Open(str(sr_files[0]))
        proj_wkt = ds.GetProjection()
        
        # Extract EPSG code from WKT
        # Landsat is typically UTM Zone 12N for Montana (EPSG:32612)
        if 'UTM zone 12N' in proj_wkt or '32612' in proj_wkt:
            epsg_code = 32612
        else:
            # Try to extract from WKT
            import re
            match = re.search(r'EPSG[",]+(\d+)', proj_wkt)
            if match:
                epsg_code = int(match.group(1))
            else:
                epsg_code = 32612  # Default for Montana
        
        # Transform coordinates
        transformer = Transformer.from_crs("EPSG:4326", f"EPSG:{epsg_code}", always_xy=True)
        field_x, field_y = transformer.transform(lon, lat)
        
        # Get image bounds
        gt = ds.GetGeoTransform()
        minx = gt[0]
        maxx = gt[0] + gt[1] * ds.RasterXSize
        miny = gt[3] + gt[5] * ds.RasterYSize
        maxy = gt[3]
        
        # Check coverage
        if minx <= field_x <= maxx and miny <= field_y <= maxy:
            print(f"✓ {date}: VALID")
            print(f"  Field UTM: ({field_x:.0f}, {field_y:.0f})")
            valid_scenes.append(date)
        else:
            print(f"✗ {date}: Outside")
            print(f"  Field UTM: ({field_x:.0f}, {field_y:.0f})")
            print(f"  Scene X: {minx:.0f} to {maxx:.0f}")
            print(f"  Scene Y: {miny:.0f} to {maxy:.0f}")
        
        ds = None
        print()

print(f"{'='*60}")
print(f"VALID SCENES: {len(valid_scenes)}/{len(dates)}")
print(f"Dates: {valid_scenes}")