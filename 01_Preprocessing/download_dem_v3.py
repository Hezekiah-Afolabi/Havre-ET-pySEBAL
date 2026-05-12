from osgeo import gdal
import numpy as np
import os

# Havre field coordinates
lat = 48.50147466261963
lon = -109.80196693590393

# Create bounds with buffer (0.1 degrees ~ 10 km)
buffer = 0.1
minx = lon - buffer
maxx = lon + buffer
miny = lat - buffer
maxy = lat + buffer

# AWS Terrain Tiles - SRTM 30m
# Format: /vsis3/elevation-tiles-prod/geotiff/{z}/{x}/{y}.tif
# For simplicity, we'll use GDAL's virtual file system to access SRTM from NASA

# NASA SRTM via GDAL virtual file system
output_file = r'C:\Users\hezekiahafolabi\Havre_ET_Project\DEM_Havre.tif'

# Use GDAL warp to download and clip SRTM data
srtm_vrt = '/vsicurl/https://srtm.csi.cgiar.org/wp-content/uploads/files/srtm_5x5/TIFF/srtm_12_03.zip/srtm_12_03.tif'

print("Downloading and clipping DEM from SRTM...")
print(f"Bounds: {minx}, {miny}, {maxx}, {maxy}")

# Use gdal.Warp to clip the region
options = gdal.WarpOptions(
    outputBounds=(minx, miny, maxx, maxy),
    format='GTiff',
    dstSRS='EPSG:4326'
)

gdal.Warp(output_file, srtm_vrt, options=options)

if os.path.exists(output_file):
    size_mb = os.path.getsize(output_file) / (1024 * 1024)
    print(f"DEM saved: {output_file}")
    print(f"Size: {size_mb:.2f} MB")
else:
    print("Error: DEM download failed")