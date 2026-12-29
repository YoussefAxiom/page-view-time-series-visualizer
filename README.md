# Page View Time Series Visualizer

Visualises freeCodeCamp forum page views from May 2016 to December 2019: a line plot of the daily series, a bar plot of average views per month, and two box plots that show the yearly trend and the monthly seasonality.

This is project 4 of the four freeCodeCamp **Data Analysis with Python** certification projects. The notebook holds the solution and the official freeCodeCamp unit tests that grade it.

## What it does

- Daily page views are filtered to the 2.5th to 97.5th percentile, which removes the spike days and leaves 1,238 observations
- Line plot of the daily series across the whole period
- Bar plot of the average page views for each month, grouped by year, with a legend of month names
- Two box plots: one drawn per year to show the yearly trend, one drawn per month to show seasonality

## Data

fcc-forum-pageviews.csv, loaded from the freeCodeCamp boilerplate repository

## Files

| File | What it is |
| --- | --- |
| `4-Page-View-Time-Series-Visualizer.ipynb` | The notebook: solution cells plus the official freeCodeCamp test suite |
| `requirements.txt` | The packages the notebook imports |

## Run it

```bash
pip install -r requirements.txt
jupyter notebook 4-Page-View-Time-Series-Visualizer.ipynb
```

The notebook reads its data over HTTP from the freeCodeCamp boilerplate repository, so the first run needs an internet connection. After that the data is cached by pandas in the kernel only; nothing is written to disk.

## Notebook

The same notebook is also on Google Colab: https://colab.research.google.com/drive/1JqHPYk7p_Lzqk78reTjjqrWF3dbIXPoy

## Notes

- The tests in the last cell are the ones freeCodeCamp ships with the project, unmodified.
- The data is the freeCodeCamp boilerplate data set, not personal data.
