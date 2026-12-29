"""The three plots behind the freeCodeCamp page-view-time-series-visualizer project."""

import matplotlib.pyplot as plt
import pandas as pd
from pandas.plotting import register_matplotlib_converters

register_matplotlib_converters()

# Keep the middle 95% of days: the top and bottom 2.5% are spike and outage days.
df = pd.read_csv("fcc-forum-pageviews.csv", index_col="date", parse_dates=True)
df = df[
    (df["value"] >= df["value"].quantile(0.025))
    & (df["value"] <= df["value"].quantile(0.975))
]


def draw_line_plot():
    fig, ax = plt.subplots(figsize=(14, 5))
    ax.plot(df.index, df["value"], color="tab:red", linewidth=0.8)
    ax.set_title("Daily freeCodeCamp Forum Page Views 5/2016-12/2019")
    ax.set_xlabel("Date")
    ax.set_ylabel("Page Views")
    fig.savefig("line_plot.png")
    return fig


def monthly_averages():
    """One row per (year, month) with the average daily views."""
    frame = df.copy()
    frame["year"] = frame.index.year
    frame["month"] = frame.index.month
    return frame.groupby(["year", "month"])["value"].mean().unstack()


def draw_bar_plot():
    averages = monthly_averages()
    fig, ax = plt.subplots(figsize=(12, 8))
    averages.plot(kind="bar", ax=ax)
    ax.set_xlabel("Years")
    ax.set_ylabel("Average Page Views")
    ax.legend(
        title="Months",
        labels=["January", "February", "March", "April", "May", "June", "July",
                "August", "September", "October", "November", "December"],
    )
    fig.savefig("bar_plot.png")
    return fig


def draw_box_plot():
    frame = df.copy()
    frame["year"] = frame.index.year
    frame["month"] = frame.index.month
    frame["month_name"] = frame.index.strftime("%b")

    fig, axes = plt.subplots(1, 2, figsize=(20, 8))
    axes[0].set_title("Year-wise Box Plot (Trend)")
    axes[1].set_title("Month-wise Box Plot (Seasonality)")

    import seaborn as sns

    sns.boxplot(data=frame, x="year", y="value", ax=axes[0], color="tab:blue")
    axes[0].set_xlabel("Year")
    axes[0].set_ylabel("Page Views")

    months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
              "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    sns.boxplot(data=frame, x="month_name", y="value", order=months, ax=axes[1], color="tab:green")
    axes[1].set_xlabel("Month")
    axes[1].set_ylabel("Page Views")

    fig.savefig("box_plot.png")
    return fig


if __name__ == "__main__":
    print(f"{len(df)} days survive the percentile filter")
    draw_line_plot()
    draw_bar_plot()
    draw_box_plot()
    print("wrote line_plot.png, bar_plot.png and box_plot.png")
