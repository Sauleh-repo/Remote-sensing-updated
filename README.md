# Remote Sensing for Land Use Land Cover (LULC) Analysis and Forecasting

## Overview

This project applies remote sensing and geospatial analysis techniques to study Land Use Land Cover (LULC) changes in the North Kashmir region of Jammu and Kashmir, India. Using multi-temporal satellite imagery and Google Earth Engine (GEE), the project quantifies land cover changes over a 20-year period and investigates long-term trends in landscape transformation.

The project is divided into two phases:

* **Phase I:** Historical LULC classification and change detection.
* **Phase II:** Forecasting future land use and land cover patterns using historical observations and predictive modeling.

The overall objective is to understand how the region has evolved over time and to estimate future land cover scenarios that can support sustainable planning, environmental conservation, and policy making.

---

## Project Objectives

### Phase I - Historical LULC Analysis

* Generate Land Use Land Cover maps for multiple years.
* Quantify the spatial extent of each land cover class.
* Detect changes between different time periods.
* Analyze trends in land cover over the past 20 years.
* Identify regions experiencing significant land transformation.

### Phase II - LULC Forecasting

* Develop predictive models using historical LULC observations.
* Forecast future land cover distribution.
* Estimate future expansion or decline of different land cover classes.
* Compare predicted land cover with historical trends.
* Support long-term environmental planning and decision-making.

---

## Study Area

The study focuses on the North Kashmir region of Jammu and Kashmir, India.

The analysis investigates land cover dynamics across approximately two decades, including forests, agriculture, urban development, water bodies, and other major land cover classes.

---

## Methodology

### Phase I

1. Acquire multi-temporal satellite imagery.
2. Perform image preprocessing.
3. Cloud masking and image enhancement.
4. Land Use Land Cover classification.
5. Accuracy assessment.
6. Area estimation for each land cover class.
7. Change detection analysis.
8. Trend visualization.

### Phase II

1. Prepare historical LULC datasets.
2. Analyze temporal transition patterns.
3. Train forecasting models.
4. Predict future LULC distribution.
5. Validate forecasting performance.
6. Generate future land cover maps.

---

## Land Cover Classes

* Tree cover
* Shrubland
* Grassland
* Cropland
* Built-up
* Bare/sparse vegetation
* Snow and Ice
* Permanent water bodies
* Herbaceous wetland
* Sparse Tree Cover
* Moss and lichen

---

## Repository Structure

```text
Remote_Sensing_GEE/
|-- gee/
|   `-- lulc_north_kashmir.js
|-- forecasting/
|   `-- ca_markov.py
|-- config/
|-- docs/
|   |-- methodology.md
|   `-- forecasting.md
|-- outputs/
|   `-- examples/
|-- README.md
|-- requirements.txt
`-- .gitignore
```

---

## Usage

### Phase I - Historical LULC Analysis

Open `gee/lulc_north_kashmir.js` in the Google Earth Engine Code Editor. Run the script to generate North Kashmir LULC classifications, review the map layers and charts, and start the configured Google Drive export tasks.

### Phase II - LULC Forecasting

Install the Python dependencies:

```bash
pip install -r requirements.txt
```

Place the exported LULC images in `outputs/examples/` using these filenames:

* `LULC_NK_2000.png`
* `LULC_NK_2010.png`
* `LULC_NK_2024.png`

Run the CA-Markov forecasting script:

```bash
python forecasting/ca_markov.py
```

The default predicted output is written to `outputs/examples/LULC_Predicted_2024.png`.

---

## Technologies

* Google Earth Engine (GEE)
* Python
* NumPy
* Pillow
* Tabulate
* GeoPandas
* Rasterio
* GDAL
* Pandas
* Matplotlib
* Scikit-learn (forecasting)
* QGIS / ArcGIS

---

## Expected Outputs

### Historical Analysis

* LULC maps
* Area statistics
* Change matrices
* Land cover transition maps
* Trend analysis

### Forecasting

* Predicted LULC maps
* Future land cover statistics
* Forecast accuracy metrics
* Comparative historical vs predicted analysis

---

## Applications

* Environmental monitoring
* Forest management
* Urban expansion assessment
* Agricultural land monitoring
* Watershed management
* Climate change studies
* Land resource planning
* Decision support for policymakers

---

## Future Work

* Improve classification using deep learning models.
* Integrate higher-resolution satellite imagery.
* Compare multiple forecasting approaches.
* Develop an interactive web dashboard for visualization.
* Extend the study to other regions of Jammu and Kashmir.

---

## License

This project is intended for academic and research purposes.
