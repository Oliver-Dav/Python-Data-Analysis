# Mineral Dataset Analysis

A Python data analysis project exploring relationships between the physical properties of naturally occurring minerals.

The project demonstrates a complete exploratory data analysis workflow using Python's scientific computing ecosystem, including data validation, cleaning, statistical analysis, visualisation and linear regression.

## Features

* Loads and validates a CSV dataset
* Detects and filters invalid records
* Calculates descriptive statistics
* Generates scatter plots for exploratory analysis
* Creates a multi-variable visualisation using colour mapping
* Performs linear regression to investigate correlations
* Saves generated figures as image files

## Technologies

* Python
* Pandas
* NumPy
* Matplotlib
* SciPy

## Dataset

The included dataset contains physical and chemical properties for a large collection of minerals, including:

* Molar mass
* Molar volume
* Density
* Refractive index
* Mohs hardness

## Analysis Performed

### Data Cleaning

Records containing invalid or physically impossible values were removed before analysis. Separate filtered datasets were created depending on the variables required for each investigation.

### Statistical Analysis

Summary statistics were calculated for selected numerical variables, including:

* Mean
* Median
* Standard deviation
* Minimum
* Maximum

### Visualisation

Several scatter plots were generated to investigate relationships between mineral properties, including:

* Molar Mass vs Molar Volume
* Density vs Refractive Index
* Density vs Refractive Index coloured by Mohs Hardness

### Linear Regression

A linear regression model was fitted to investigate the relationship between density and refractive index. The project reports:

* Slope
* Intercept
* Correlation coefficient (R value)
* P value

The fitted regression line is displayed alongside the data for comparison.

## Example Outputs

| Molar Mass vs Volume | Multi-variable Scatter |
|----------------------|------------------------|
| ![](images/viszoomed.jpg) | ![](images/mva.jpg) |

Regression Analysis

![](images/lr.jpg)

## Running

Install the required packages.

```bash
pip install -r requirements.txt
```

Run the analysis.

```bash
python analysis.py
```

Generated figures will be saved in the project directory.

## Skills Demonstrated

* Data cleaning
* Exploratory Data Analysis (EDA)
* Scientific computing
* Statistical analysis
* Data visualisation
* Linear regression
* Python scripting
* Working with external datasets

## Notes

This project was originally developed as part of an academic data analysis exercise and has been adapted for inclusion in my software development portfolio. References to the original course and institution have been intentionally omitted.