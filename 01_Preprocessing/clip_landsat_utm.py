from osgeo import gdal
from pathlib import Path

# Field center in UTM Zone 12N
field_x = 588498
field_y = 5372733

# Create bounding box (1000m buffer = 1km x 1km field)
buffer = 1000
minx = field_x - buffer
maxx = field_x + buffer
miny = field_y - buffer
maxy = field_y + buffer

print(f"Clipping to field bounds (UTM Zone 12N):")
print(f"  X: {minx} to {maxx}")
print(f"  Y: {miny} to {maxy}")
print(f"  Size: {(maxx-minx)/1000}km x {(maxy-miny)/1000}km\n")

landsat_dir = Path(r"C:\Users\hezekiahafolabi\Havre_ET_Project\Landsat_Data")
output_dir = Path(r"C:\Users\hezekiahafolabi\Havre_ET_Project\Landsat_Clipped")
output_dir.mkdir(exist_ok=True)

dates = ['2024-06-06', '2024-07-24', '2024-08-25', '2024-09-27',
         '2025-06-10', '2025-07-11', '2025-08-13', '2025-09-21']

for date in dates:
    print(f"Processing {date}...")
    scene_dir = landsat_dir / date
    output_scene_dir = output_dir / date
    output_scene_dir.mkdir(exist_ok=True)
    
    tif_files = list(scene_dir.glob("*.TIF"))
    clipped_count = 0
    
    for tif_file in tif_files:
        output_file = output_scene_dir / tif_file.name
        
        # Clip using gdal.Warp
        result = gdal.Warp(
            str(output_file),
            str(tif_file),
            outputBounds=(minx, miny, maxx, maxy),
            dstNodata=-9999
        )
        
        if result is not None:
            clipped_count += 1
            result = None
    
    print(f"  ✓ Clipped {clipped_count}/{len(tif_files)} files\n")

print("="*60)
print("All scenes clipped successfully!")
print(f"Output location: {output_dir}")