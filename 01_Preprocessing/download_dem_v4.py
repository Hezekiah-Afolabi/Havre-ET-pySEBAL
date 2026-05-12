import urllib.request
import os

# Direct download from USGS National Map
# We'll download a larger tile that covers Montana and then we can clip it later if needed

# For Havre, Montana (lat ~48.5, lon ~-109.8), we need the n49w110 tile
url = "https://prd-tnm.s3.amazonaws.com/StagedProducts/Elevation/1/TIFF/current/n49w110/USGS_1_n49w110.tif"

output_file = r'C:\Users\hezekiahafolabi\Havre_ET_Project\DEM_Havre_full.tif'

print(f"Downloading DEM tile n49w110 from USGS...")
print("This covers the Havre area.")
print("File size: ~100 MB, may take 2-3 minutes...")

try:
    urllib.request.urlretrieve(url, output_file)
    
    size_mb = os.path.getsize(output_file) / (1024 * 1024)
    print(f"\nDEM downloaded successfully!")
    print(f"Saved to: {output_file}")
    print(f"Size: {size_mb:.2f} MB")
    
except Exception as e:
    print(f"Error: {e}")
    print("\nTrying alternative URL...")
    
    # Try alternative SRTM source
    url_alt = "https://srtm.csi.cgiar.org/wp-content/uploads/files/srtm_5x5/TIFF/srtm_12_03.zip"
    print(f"Downloading from: {url_alt}")
    urllib.request.urlretrieve(url_alt, output_file.replace('.tif', '.zip'))
    print("Downloaded as ZIP - you'll need to extract it")