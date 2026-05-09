# Read MTL file to get thermal band scaling
mtl_file = r"C:\Users\hezekiahafolabi\Havre_ET_Project\Landsat_Data\2024-06-06\LC09_L2SP_039026_20240606_20240612_02_T1_MTL.txt"

print("Reading thermal band metadata...\n")

with open(mtl_file, 'r') as f:
    lines = f.readlines()
    
in_thermal = False
for line in lines:
    if 'THERMAL_CONSTANTS' in line or 'ST_B10' in line:
        in_thermal = True
    
    if in_thermal and any(x in line for x in ['SCALE', 'OFFSET', 'MAXIMUM', 'MINIMUM', 'MULTIPLICATIVE', 'ADDITIVE']):
        print(line.strip())
    
    if in_thermal and 'GROUP = ' in line and 'ST_B10' not in line:
        in_thermal = False