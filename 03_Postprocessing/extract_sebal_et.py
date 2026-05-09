from osgeo import gdal
import numpy as np
from pathlib import Path
import pandas as pd

output_dir = Path(r"C:\Users\hezekiahafolabi\Havre_ET_Project\SEBAL_Output")

dates = ['2024-06-06', '2024-07-24', '2024-08-25', '2024-09-27',
         '2025-06-10', '2025-07-11', '2025-08-13', '2025-09-21']

results = []

print("Extracting ET values from pySEBAL outputs...\n")

for date in dates:
    # Find the ETact_24 file (actual daily ET in mm/day)
    et_dir = output_dir / date / "Output_evapotranspiration"
    et_files = list(et_dir.glob("*ETact_24*.tif"))
    
    if et_files:
        et_file = et_files[0]
        
        # Open and read the file
        ds = gdal.Open(str(et_file))
        band = ds.GetRasterBand(1)
        et_array = band.ReadAsArray()
        nodata = band.GetNoDataValue()
        
        # Mask nodata values
        if nodata is not None:
            et_array = np.ma.masked_equal(et_array, nodata)
        
        # Calculate mean ET (mm/day)
        mean_et = np.ma.mean(et_array)
        
        results.append({
            'Date': date,
            'pySEBAL_ET_mm_day': round(float(mean_et), 2)
        })
        
        print(f"{date}: ET = {mean_et:.2f} mm/day")
        
        ds = None

# Save to CSV
df = pd.DataFrame(results)
csv_file = r"C:\Users\hezekiahafolabi\Havre_ET_Project\pySEBAL_ET_Results.csv"
df.to_csv(csv_file, index=False)

print(f"\n{'='*60}")
print(f"pySEBAL ET values extracted!")
print(f"Saved to: {csv_file}")
print(f"\n{df.to_string(index=False)}")