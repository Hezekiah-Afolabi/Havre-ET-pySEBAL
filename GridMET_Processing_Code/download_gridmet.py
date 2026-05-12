import xarray as xr
import numpy as np
from datetime import datetime
from pathlib import Path
import time

# Create output directory
output_dir = Path(r"C:\Users\hezekiahafolabi\Havre_ET_Project\GridMET_Data")
output_dir.mkdir(exist_ok=True)

# Your field location (for extracting nearby grid cells)
field_lat = 48.50147466261963
field_lon = -109.80196693590393

# Your 8 Landsat scene dates
dates = [
    '2024-06-06',
    '2024-07-24',
    '2024-08-25',
    '2024-09-27',
    '2025-06-10',
    '2025-07-11',
    '2025-08-13',
    '2025-09-21'
]

# GridMET variables we need
variables = {
    'tmmx': 'Maximum Temperature (K)',
    'tmmn': 'Minimum Temperature (K)',
    'vs': 'Wind Speed (m/s)',
    'srad': 'Solar Radiation (W/m²)',
    'rmax': 'Maximum Relative Humidity (%)',
    'rmin': 'Minimum Relative Humidity (%)'
}

# GridMET OPeNDAP server base URL
base_url = "http://thredds.northwestknowledge.net:8080/thredds/dodsC/MET/{var}/gridmet_{var}_{year}.nc"

print("="*80)
print("DOWNLOADING GRIDMET DATA FOR 8 LANDSAT DATES")
print("="*80)
print(f"\nField location: {field_lat}°N, {field_lon}°W")
print(f"Output directory: {output_dir}\n")

# Determine lat/lon bounds (get 10x10 grid cells around field, ~40km x 40km)
lat_buffer = 0.2  # degrees
lon_buffer = 0.2

lat_min = field_lat - lat_buffer
lat_max = field_lat + lat_buffer
lon_min = field_lon - lon_buffer
lon_max = field_lon + lon_buffer

print(f"Downloading region: {lat_min:.2f} to {lat_max:.2f}°N, {lon_min:.2f} to {lon_max:.2f}°W")
print("(~40km x 40km area around field)\n")

# Download data for each date
for date_str in dates:
    print(f"\n{'='*80}")
    print(f"Processing: {date_str}")
    print(f"{'='*80}")
    
    date_obj = datetime.strptime(date_str, '%Y-%m-%d')
    year = date_obj.year
    
    # Create date-specific folder
    date_folder = output_dir / date_str
    date_folder.mkdir(exist_ok=True)
    
    # Download each variable
    for var_name, var_description in variables.items():
        print(f"\n  Downloading: {var_description}")
        
        try:
            # Construct URL
            url = base_url.format(var=var_name, year=year)
            
            # Open dataset
            print(f"    Connecting to: {url}")
            ds = xr.open_dataset(url)
            
            # Select specific date and region
            data = ds[var_name].sel(
                day=date_str,
                lat=slice(lat_min, lat_max),
                lon=slice(lon_min, lon_max)
            )
            
            # Load data into memory
            data_loaded = data.load()
            
            # Save as NetCDF
            output_file = date_folder / f"{var_name}_{date_str}.nc"
            data_loaded.to_netcdf(output_file)
            
            print(f"    ✓ Saved: {output_file.name}")
            print(f"    Shape: {data_loaded.shape}, Min: {float(data_loaded.min()):.2f}, Max: {float(data_loaded.max()):.2f}")
            
            # Close dataset
            ds.close()
            
            # Small delay to be respectful to server
            time.sleep(0.5)
            
        except Exception as e:
            print(f"    ✗ ERROR downloading {var_name}: {str(e)}")
            continue
    
    print(f"\n  ✓ Completed {date_str}")

print(f"\n{'='*80}")
print("DOWNLOAD COMPLETE!")
print("="*80)
print(f"\nAll data saved to: {output_dir}")
print("\nNext steps:")
print("1. Verify downloads completed successfully")
print("2. Create spatially-distributed rasters from GridMET data")
print("3. Rerun pySEBAL with new inputs")
print("="*80)