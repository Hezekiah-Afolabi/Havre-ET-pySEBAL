import elevation
import os

# Havre field coordinates with buffer
lat = 48.50147466261963
lon = -109.80196693590393

# Add buffer around the point (0.1 degrees ~ 10 km)
bounds = (lon - 0.1, lat - 0.1, lon + 0.1, lat + 0.1)

# Output file
output_dem = r'C:\Users\hezekiahafolabi\Havre_ET_Project\DEM_Havre.tif'

print(f"Downloading DEM for bounds: {bounds}")
print("This may take 2-3 minutes...")

# Download DEM
elevation.clip(bounds=bounds, output=output_dem)

print(f"DEM saved to: {output_dem}")

# Check file size
size_mb = os.path.getsize(output_dem) / (1024 * 1024)
print(f"File size: {size_mb:.2f} MB")