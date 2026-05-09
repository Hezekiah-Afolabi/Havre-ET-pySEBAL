from osgeo import gdal
import numpy as np
from pathlib import Path

field_x = 588498
field_y = 5372733

output_dir = Path(r"C:\Users\hezekiahafolabi\Havre_ET_Project\SEBAL_Output_FullScene\2024-06-06")

def get_pixel(file_path, x, y):
    ds = gdal.Open(str(file_path))
    band = ds.GetRasterBand(1)
    gt = ds.GetGeoTransform()
    px = int((x - gt[0]) / gt[1])
    py = int((y - gt[3]) / gt[5])
    array = band.ReadAsArray()
    value = array[py, px]
    ds = None
    return value

print(f"Checking EF_inst calculation at field ({field_x}, {field_y}):\n")

# Get the components of EF_inst calculation
# From line 1436: EF_inst = LE_inst / (rn_inst - g_inst)

rn_inst_file = list((output_dir / "Output_energy_balance").glob("*Rn_inst*.tif"))[0]
g_inst_file = list((output_dir / "Output_energy_balance").glob("*G_inst*.tif"))[0]
h_inst_file = list((output_dir / "Output_energy_balance").glob("*H_inst*.tif"))[0]
ef_inst_file = list((output_dir / "Output_energy_balance").glob("*EFinst*.tif"))[0]
le_inst_file = list((output_dir / "Output_energy_balance").glob("*LEinst*.tif"))[0]

rn_inst = get_pixel(rn_inst_file, field_x, field_y)
g_inst = get_pixel(g_inst_file, field_x, field_y)
h_inst = get_pixel(h_inst_file, field_x, field_y)
ef_inst = get_pixel(ef_inst_file, field_x, field_y)
le_inst = get_pixel(le_inst_file, field_x, field_y)

print("Energy Balance Components:")
print(f"  Rn (Net Radiation):     {rn_inst:10.2f} W/m²")
print(f"  G (Ground Heat Flux):   {g_inst:10.2f} W/m²")
print(f"  H (Sensible Heat):      {h_inst:10.2f} W/m²")
print(f"  LE (Latent Heat):       {le_inst:10.2f} W/m²")
print(f"\n  Available Energy:       {rn_inst - g_inst:10.2f} W/m²")
print(f"  H + LE:                 {h_inst + le_inst:10.2f} W/m²")
print(f"  Closure:                {(h_inst + le_inst)/(rn_inst - g_inst)*100:10.2f}%")

print(f"\nEvaporative Fraction (EF_inst):")
print(f"  Calculated:             {ef_inst:.4f}")
print(f"  Formula check:          {le_inst / (rn_inst - g_inst):.4f}")

print("\n" + "="*60)
if le_inst <= 0:
    print("PROBLEM: LE_inst is zero or negative!")
    print("This causes EF_inst = 0, which then causes ETA_24 = 0")
elif ef_inst == 0:
    print("PROBLEM: EF_inst is zero even though LE > 0")
    print("Check line 1438: EF_inst[LE_inst<0] = 0")
else:
    print(f"EF_inst looks OK: {ef_inst:.4f}")