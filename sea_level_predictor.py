import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress
import numpy as np


def draw_plot():
    # Read data
    df = pd.read_csv("epa-sea-level.csv")

    # Create scatter plot
    fig, ax = plt.subplots(figsize=(10, 6))
    ax.scatter(df["Year"], df["CSIRO Adjusted Sea Level"])

    # First line of best fit (all data)
    x = df["Year"]
    y = df["CSIRO Adjusted Sea Level"]

    res = linregress(x, y)

    x_pred = np.arange(1880, 2051)
    y_pred = res.intercept + res.slope * x_pred

    ax.plot(x_pred, y_pred, 'r', label='All Data Fit')

    # Second line of best fit (2000 onwards)
    df_recent = df[df["Year"] >= 2000]

    x_recent = df_recent["Year"]
    y_recent = df_recent["CSIRO Adjusted Sea Level"]

    res_recent = linregress(x_recent, y_recent)

    x_recent_pred = np.arange(2000, 2051)
    y_recent_pred = (
        res_recent.intercept +
        res_recent.slope * x_recent_pred
    )

    ax.plot(
        x_recent_pred,
        y_recent_pred,
        'green',
        label='2000+ Fit'
    )

    # Labels and title
    ax.set_xlabel("Year")
    ax.set_ylabel("Sea Level (inches)")
    ax.set_title("Rise in Sea Level")

    # Save plot
    plt.savefig('sea_level_plot.png')

    return ax
