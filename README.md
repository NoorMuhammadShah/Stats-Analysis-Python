A reusable Python script for quick exploratory data analysis (EDA) of Excel datasets. It helps analyze data efficiently by providing statistics, detecting outliers, identifying correlations, and creating visualizations.

## Features

- Compute basic statistics: mean, median, standard deviation, variance, min, max, and range  
- Detect top outliers using the IQR method  
- Find strong correlations between columns  
- Generate visualizations: line plots, boxplots, and correlation heatmaps  
- Clear, formatted console output using the Rich library  

## Installation

Make sure you have Python installed. Then install the required packages:

```bash
pip install pandas numpy matplotlib seaborn rich openpyxl
