import pandas as pd
import numpy as np
import os

ds_path = '/home/c-cc2026/ra306451/Documents/LungHist700'
data_path =  '/home/c-cc2026/ra306451/Documents/LungHist700/data/data.csv'

df = pd.read_csv(data_path)

# Split the csv file into the three superclasses
first_col = df.columns[0]

df[df[first_col] == "aca"].to_csv("aca_data.csv", index=False)
df[df[first_col] == "scc"].to_csv("scc_data.csv", index=False)
df[df[first_col] == "nor"].to_csv("nor_data.csv", index=False)

