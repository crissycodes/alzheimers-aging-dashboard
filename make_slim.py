"""Create a small, compressed copy of the dataset for the deployed app."""
import pandas as pd
from src.clean import COLUMNS

# Keep only the columns the dashboard uses
df = pd.read_csv("data/raw/alzheimers_brfss.csv", usecols=COLUMNS)

# Drop rows with no published estimate (same rule as clean.py)
df = df[pd.to_numeric(df["data_value"], errors="coerce").notna()]

df.to_csv("data/alzheimers_brfss_slim.csv.gz", index=False, compression="gzip")
print(len(df), "rows saved")