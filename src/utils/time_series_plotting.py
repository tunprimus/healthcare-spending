#!/usr/bin/env python3
# From https://woteq.com/how-to-analyze-and-plot-time-series-correlations-using-seaborn/
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import sys
from os.path import expanduser, realpath
from pathlib import Path

from matplotlib_inline.backend_inline import set_matplotlib_formats

set_matplotlib_formats("svg")

proj_dir_path = Path.cwd().parent.parent
proj_dir_name = Path.cwd().parent.parent.name
sys.path.append(realpath(expanduser(proj_dir_path)))

from src.config.config import CONSTANTS_DICT

# Set seaborn style for better visuals
sns.set_style("whitegrid")
sns.set_palette("husl")


def plot_multiple_subplots(data=None, x=None, y_list=[], num_subplots=None, title=None):
    if data is None or len(y_list) < 1:
        return

    if num_subplots is None:
        num_subplots = len(y_list)

    plt.figure(figsize=CONSTANTS_DICT["FIG_SIZE"], dpi=CONSTANTS_DICT["FIG_DPI"])

    if x is None:
        x = data.index if data.index.name == "date" else (data["date"] or data["year"])
    if title is not None:
        plt.suptitle(title)

    for y in y_list:
        if y not in data.columns:
            continue
        plt.subplot(num_subplots, 1, y_list.index(y) + 1)
        sns.lineplot(data=data, x=x, y=data[y], label=y)
        plt.tight_layout()
        plt.show()


def plot_facet_grid(data=None, id_var_str=None):
    if data is None:
        return
    value_vars_list = data.select_dtypes(include=["number"]).columns.tolist()
    df_melted = data.reset_index().melt(
        id_vars=data[id_var_str],
        value_vars=value_vars_list,
        var_name="metric",
        value_name="value",
    )

    g = sns.FacetGrid(
        df_melted,
        col="metric",
        hue="metric",
        col_wrap=1,
        height=4,
        aspect=3,
        sharey=False,
    )
    g.map(sns.lineplot, "date", "value")
    g.set_titles("{col_name}")
    g.add_legend()
    plt.show()


def plot_time_series_corr_heatmap(data=None):
    if data is None:
        return
    correlation_matrix = data.corr()
    plt.figure(figsize=CONSTANTS_DICT["FIG_SIZE"], dpi=CONSTANTS_DICT["FIG_DPI"])
    sns.heatmap(
        correlation_matrix,
        annot=True,
        cmap="coolwarm",
        center=0,
        square=True,
        fmt=".2f",
        cbar_kws={"shrink": 0.73},
        linewidths=0.5,
    )
    plt.title("Time Series Correlation Matrix")
    plt.tight_layout()
    plt.show()


def plot_lag_correlation(series1, series2, max_lag=7, title="Lag Correlation"):
    lags = range(-max_lag, max_lag + 1)
    correlations = []

    for lag in lags:
        if lag < 0:
            corr = np.corrcoef(series1[:lag], series2[-lag:])[0, 1]
        elif lag > 0:
            corr = np.corrcoef(series1[lag:], series2[:-lag])[0, 1]
        else:
            corr = np.corrcoef(series1, series2)[0, 1]
        correlations.append(corr)

    plt.figure(figsize=CONSTANTS_DICT["FIG_SIZE"], dpi=CONSTANTS_DICT["FIG_DPI"])
    sns.barplot(x=list(lags), y=correlations, palette="viridis")
    plt.axhline(y=0, color="red", linestyle="--", alpha=0.7)
    plt.xlabel("Lag")
    plt.ylabel("Correlation Coefficient")
    plt.title(title)
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()

    return lags, correlations


def plot_rolling_correlation(series1, series2, window=7, title="Rolling Correlation"):
    # Calculate rolling correlation
    rolling_corr = series1.rolling(window=window).corr(series2)

    plt.figure(figsize=CONSTANTS_DICT["FIG_SIZE"], dpi=CONSTANTS_DICT["FIG_DPI"])
    sns.lineplot(x=rolling_corr.index, y=rolling_corr.values)
    plt.axhline(y=0, color="red", linestyle="--", alpha=0.7)
    plt.xlabel("Date")
    plt.ylabel(f"Rolling Correlation (Window={window} intervals)")
    plt.title(title)
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.show()

    return rolling_corr


def calc_correlation_via_bootstrap(series1, series2, n_bootstrap=1024, num_df=3, messages=True):
    correlations = []
    n = max(len(series1), len(series2))

    for _ in range(n_bootstrap):
        # Sample with replacement
        indices = np.random.choice(n, n, replace=True)
        sample1 = series1.iloc[indices]
        sample2 = series2.iloc[indices]
        corr = np.corrcoef(sample1, sample2)[0, 1]
        correlations.append(corr)

    # Calculate bootstrap confidence intervals
    ci_low, median, ci_high = np.percentile(correlations, [2.5, 50, 97.5])

    if messages:
        print(f"Correlation: {median:.{num_df}f}")
        print(f"95% Confidence Interval: [{ci_low:.{num_df}f}, {ci_high:.{num_df}f}]")

    return ci_low, median, ci_high
