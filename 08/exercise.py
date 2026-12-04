#!/usr/bin/env python
# coding: utf-8

import warnings

warnings.filterwarnings("ignore")

import matplotlib as mpl

UB = {"Brand Blue": "#175CFF", "Medium Blue": "#7BA2FF"}
UN = {"Black": "#0A0B0F", "Dark Gray": "#5A5C62"}
US = {"Orange": "#EE7622"}
mpl.rcParams["lines.linewidth"] = 3
mpl.rcParams["axes.linewidth"] = 2

# # Exercise: Representing Time-Series Data in pandas

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

DATA_PATH = "../data/bikeshare_rides.csv"

# The operations team wants to know whether weekend rides are consistently higher, and whether that pattern is seasonal (stronger in summer) or structural (consistent year-round). Complete the analysis below.

# Load the CSV, parse the date column, and set it as the index
df = pd.read_csv(DATA_PATH, parse_dates=["date"])
df = df.set_index("date")
print(df.head())

# Remove any duplicate dates
print(len(df))
df = df[~df.index.duplicated(keep="first")]
print(len(df))

# Create a month column (as a period) and a day-of-week column
df["month"] = df.index.to_period("M")
df["dayofweek"] = df.index.day_name()
print(df.head())

# Compute average rides by month and day of week
pivot = (
    df.groupby(["month","dayofweek"])["rides"]
    .mean()
    .unstack()
)

# Reorder columns so days read left-to-right Monday → Sunday
day_order = [
    "Monday",
    "Tuesday",
    "Wednesday",
    "Thursday",
    "Friday",
    "Saturday",
    "Sunday",
]
pivot = pivot.reindex(columns=day_order)
print(pivot.head())

# Compute weekend (Saturday, Sunday) and weekday averages per month
weekend = pivot[["Saturday", "Sunday"]].mean(
    axis=1
)
weekday = pivot[
    [
        "Monday", "Tuesday", "Wednesday",
        "Thursday", "Friday",
    ]
].mean(axis=1)
print(weekend.head())
print(weekday.head())

# Compute the ratio of weekend to weekday rides
ratio = weekend / weekday
print(ratio.head())

# Return True if the standard deviation of the ratio exceeds this threshold
is_seasonal = ratio.std() > 0.1
print(f"Seasonal variation: {is_seasonal}")

fig, ax = plt.subplots(figsize=(12, 5))

# Plot the ratio directly — this answers whether the pattern is seasonal or structural
ratio.plot(
    ax=ax,
    color=UB["Brand Blue"],
    linewidth=3,
    marker="o",
    markersize=8,
)

# Reference line at 1.0 (equal weekend and weekday ridership)
ax.axhline(
    1.0,
    color=UN["Dark Gray"],
    linestyle="--",
    linewidth=2,
    label="Equal ridership",
)

ax.set_title(
    "Weekend-to-Weekday Ridership Ratio by Month",
    fontsize=16,
    fontweight="bold",
)
ax.set_ylabel("Ratio", fontsize=14)
ax.set_xlabel("Month", fontsize=14)
ax.tick_params(axis="both", labelsize=12)

# Rotate x-axis labels for readability
plt.setp(
    ax.xaxis.get_majorticklabels(), rotation=45, ha="right"
)

ax.legend(fontsize=12)
plt.tight_layout()
plt.show()
