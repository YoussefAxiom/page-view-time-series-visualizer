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

## The working module and the plots

`time_series_visualizer.py` draws all three figures from the committed data (`fcc-forum-pageviews.csv`, 1,304 days):

```bash
pip install -r requirements.txt
python time_series_visualizer.py     # writes line_plot.png, bar_plot.png, box_plot.png
MPLBACKEND=Agg python -m unittest -v # the official freeCodeCamp test module, 11 tests
```

Real run: **1,238** days survive the 2.5th to 97.5th percentile filter, which is the number the official test asserts.

![Daily page views](line_plot.png)

![Monthly box plots](box_plot.png)

The line plot was also inspected by eye: the title, both axis labels and the 2016-05 to 2019-12 span are correct, and the two known spikes (early 2017, late 2018) are visible where the data has them.

## Interview question

**The bar plot averages page views per month, the box plot shows the distribution per month. When does the average mislead you here?**

When the distribution is skewed or the month is partial. A month with a few spike days drags its mean up while most days sit far below it, and a month that only has ten days of data averages ten days and looks like a full month. The box plot shows the median, the spread and the spike days for exactly that reason, and the two are drawn side by side so the mean is never read alone.
