\# GridMET Data Processing for pySEBAL



This directory contains scripts for downloading and processing GridMET meteorological data for use with pySEBAL.



\## Scripts



\### 1. download\_gridmet.py

Downloads daily GridMET point data for each Landsat scene date.



\*\*Output:\*\* `GridMET\_Point\_Data/gridmet\_point\_data.csv`



\*\*Variables downloaded:\*\*

\- tmmn, tmmx: Min/max temperature (K)

\- rmin, rmax: Min/max relative humidity (%)

\- vs: Wind speed (m/s)

\- srad: Solar radiation (W/m²)



\*\*Usage:\*\*

```bash

python download\_gridmet.py

```



\### 2. create\_gridmet\_rasters.py

Converts point data to spatially-distributed 30-m rasters matching Landsat geometry.



\*\*Output:\*\* `GridMET\_Inputs\_Full/{date}/` with 8 rasters per date:

\- Temp\_inst.tif, Temp\_24.tif

\- RH\_inst.tif, RH\_24.tif

\- Wind\_inst.tif, Wind\_24.tif

\- Rs\_inst.tif, Rs\_24.tif



\*\*Spatial distribution methods:\*\*

\- Temperature: Elevation lapse rate (-6.5°C/km)

\- Humidity: Inverse elevation gradient

\- Wind/Radiation: Spatially uniform



\*\*Usage:\*\*

```bash

python create\_gridmet\_rasters.py

```



\## Workflow



1\. Run `download\_gridmet.py` to get point data

2\. Run `create\_gridmet\_rasters.py` to generate rasters

3\. Use rasters as pySEBAL meteorological inputs



\## Requirements



```

numpy

pandas

rasterio

requests

```

