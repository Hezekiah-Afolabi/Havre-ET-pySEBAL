# Havre ET pySEBAL - Complete Code Archive

Author: Hezekiah Afolabi
Montana State University
May 2026

## Project Overview

Evapotranspiration estimation using pySEBAL for an agricultural field in Havre, Montana.
Comparison with OpenET ensemble estimates for validation.

Field Location: 48.50147466261963 N, -109.80196693590 W

## Folder Organization

### 01_Preprocessing
Scripts for preparing input data:
- Duplicating thermal bands (B10 to B11)
- Creating meteorological input rasters
- Creating soil property rasters
- Excel configuration file generation
- DEM download and preparation

### 02_Processing
Scripts for running pySEBAL:
- Single scene testing
- Batch processing all scenes
- Scene-specific processing attempts
- Various calibration approaches

### 03_Postprocessing
Scripts for extracting results:
- ET value extraction at field coordinates
- Actual ET extraction
- Potential ET extraction
- Quality checking outputs

### 04_Analysis
Scripts for statistical analysis and comparison:
- OpenET data retrieval
- Statistical metrics calculation (R2, RMSE, MBE, NSE)
- Comparison plots
- Temperature anchor analysis

### 05_Debugging_Testing
Diagnostic scripts used during troubleshooting:
- Energy balance component checking
- Pixel value verification
- Mask and quality flag checking
- Scene coverage verification
- Excel configuration debugging

### 06_Documentation
Scripts that generated the final documentation:
- Clean narrative documentation
- PDF generation
- Word document generation

## Note on Multiple Versions

You'll notice many scripts with similar names (e.g., download_dem.py, download_dem_v2.py, etc.).
This reflects the iterative research process - each version represents a debugging attempt or 
methodology refinement. This is NORMAL in research coding!

## Key Results

- 3 out of 8 scenes produced valid ET estimates (37.5% success rate)
- pySEBAL underestimated ET by 65-91% compared to OpenET
- R2 = 0.70 (moderate correlation)
- RMSE = 5.16 mm/day
- Main limitation: Simplified uniform meteorological inputs

## Software Requirements

Python 3.10+
- GDAL 3.8
- rasterio 1.4.3
- numpy 1.26.4
- pandas
- scipy
- matplotlib
- openpyxl
- python-docx
- reportlab

pySEBAL: https://github.com/TimHessels/SEBAL
