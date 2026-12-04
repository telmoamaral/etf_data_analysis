#!/usr/bin/env python
# coding: utf-8

# In[1]:


import warnings

warnings.filterwarnings("ignore")

import matplotlib as mpl
import matplotlib.pyplot as plt

# Udacity brand colors
UB = {
    "Brand Blue": "#175CFF",
    "Medium Blue": "#7BA2FF",
    "Light Blue": "#D2DFFF",
    "Navy": "#031643",
}
UN = {
    "Black": "#0A0B0F",
    "Dark Gray": "#5A5C62",
    "Medium Gray": "#9C9FA8",
    "Gray": "#CECFD4",
    "Light Gray": "#F2F2F2",
    "White": "#FFFFFF",
}
US = {
    "Orange": "#EE7622",
    "Yellow": "#F9DC5C",
    "Red": "#9C0D22",
    "Green": "#23CE6B",
}
mpl.rcParams["lines.linewidth"] = 3
mpl.rcParams["axes.linewidth"] = 2


# # Working with Time-Series Data in pandas
# 

# In[2]:


import pandas as pd
import numpy as np
import matplotlib.pyplot as plt


# ## Loading and Parsing Dates
# 

# In[3]:


# Without parse_dates -- pandas treats the date column as
# # a plain string
df_raw = pd.read_csv("../data/bikeshare_rides.csv")
print(f"date column type: {df_raw['date'].dtype}")
print(f"Index type: {type(df_raw.index)}")
df_raw.head()


# ## Checking for Gaps
# 

# In[4]:


df = pd.read_csv(
    "../data/bikeshare_rides.csv", parse_dates=["date"]
)
df = df.set_index("date")

full_range = pd.date_range(
    df.index.min(), df.index.max(), freq="D"
)
missing = full_range.difference(df.index)
dupes = df.index[df.index.duplicated()].unique()

print(f"Expected:   {len(full_range)} days")
print(f"Actual:     {len(df)} rows")
print(f"Missing:    {len(missing)} dates")
n_duped = df.index.duplicated().sum()
print(
    f"Duplicates: {len(dupes)} dates "
    f"({n_duped} extra rows)"
)
net = len(full_range) - len(missing)
print(f"Net: {net} = {len(df)}")

for d in missing[:3]:
    print(f"Missing    {d.date()}")
for d in dupes:
    print(f"Duplicate  {d.date()}")

df = df[~df.index.duplicated(keep="first")]
print()
print(f"After dedup: {len(df)} rows")


# ## Resampling
# 

# In[5]:


weekly = df["rides"].resample("W").sum()
monthly = df["rides"].resample("MS").sum()

print(f"Daily:   {len(df)} rows")
print(f"Weekly:  {len(weekly)} rows")
print(f"Monthly: {len(monthly)} rows")


# ## Plotting at Different Frequencies
# 

# In[ ]:


fig, axes = plt.subplots(
    3, 1, figsize=(14, 10), sharex=True
)

axes[0].plot(df.index, df["rides"], color=UB["Brand Blue"])
axes[0].set_ylabel("Rides", fontsize=16)
axes[0].set_title("Daily", fontsize=18, fontweight="bold")
axes[0].tick_params(axis="both", labelsize=14)

axes[1].plot(
    weekly.index, weekly.values, color=UB["Medium Blue"]
)
axes[1].set_ylabel("Rides", fontsize=16)
axes[1].set_title("Weekly", fontsize=18, fontweight="bold")
axes[1].tick_params(axis="both", labelsize=14)

axes[2].plot(
    monthly.index, monthly.values, color=UN["Dark Gray"]
)
axes[2].set_ylabel("Rides", fontsize=16)
axes[2].set_title(
    "Monthly", fontsize=18, fontweight="bold"
)
axes[2].tick_params(axis="both", labelsize=14)
axes[2].tick_params(axis="x", rotation=30, labelsize=14)

plt.tight_layout()
plt.show()

