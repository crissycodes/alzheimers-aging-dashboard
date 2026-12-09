"""Load and clean the CDC BRFSS Alzheimer's & Healthy Aging dataset."""

import pandas as pd

# 50 states + DC. The data also has national ("US"), territory (PR, GU, VI)
# and Census-region (MDW, NRE, SOU, WEST) rows, which can't go on a state map.
STATE_CODES = {
    "AL", "AK", "AZ", "AR", "CA", "CO", "CT", "DE", "DC", "FL", "GA", "HI",
    "ID", "IL", "IN", "IA", "KS", "KY", "LA", "ME", "MD", "MA", "MI", "MN",
    "MS", "MO", "MT", "NE", "NV", "NH", "NJ", "NM", "NY", "NC", "ND", "OH",
    "OK", "OR", "PA", "RI", "SC", "SD", "TN", "TX", "UT", "VT", "VA", "WA",
    "WV", "WI", "WY",
}

# Only load columns the dashboard uses (saves memory on free hosting).
# Both breakdown layers are needed: each row is a combination of two
# subgroups, so using only layer 1 would double count.
COLUMNS = [
    "rowid", "yearstart", "locationabbr", "locationdesc", "class", "topic",
    "question", "data_value_unit", "data_value_type", "data_value",
    "data_value_footnote", "low_confidence_limit", "high_confidence_limit",
    "stratificationcategory1", "stratification1",
    "stratificationcategory2", "stratification2",
]

TEXT_COLS = [
    "locationabbr", "locationdesc", "class", "topic", "question",
    "data_value_unit", "data_value_type",
    "stratificationcategory1", "stratification1",
    "stratificationcategory2", "stratification2",
]


def load_and_clean(path):
    df = pd.read_csv(path, usecols=COLUMNS)
    df.columns = df.columns.str.lower()

    # NOTE: rowid is NOT unique (36,046 distinct values in 284,142 rows),
    # so it must not be used to remove duplicates. Drop only rows identical
    # in every loaded column (expected to be none).
    df = df.drop_duplicates()

    # Trim stray whitespace so dropdown filters match exactly
    for col in TEXT_COLS:
        df[col] = df[col].astype("string").str.strip()

    # Convert numbers; non-numeric text becomes NaN instead of crashing
    for col in ["data_value", "low_confidence_limit", "high_confidence_limit"]:
        df[col] = pd.to_numeric(df[col], errors="coerce")
    df["year"] = pd.to_numeric(df["yearstart"], errors="coerce")

    # Drop rows with no published estimate. The CDC suppresses estimates when
    # sample size < 50 or relative standard error > 30% (or "No Data Available").
    df = df.dropna(subset=["data_value", "year"])
    df["year"] = df["year"].astype(int)

    # Flag real states + DC for the map
    df["is_state"] = df["locationabbr"].isin(STATE_CODES)

    # Label missing values so filters and groupbys never hit nulls
    df["data_value_unit"] = df["data_value_unit"].fillna("Unknown")
    df["stratificationcategory2"] = df["stratificationcategory2"].fillna("None")
    df["stratification2"] = df["stratification2"].fillna("None")

    df = df.sort_values(["topic", "question", "year", "locationabbr"])
    return df.reset_index(drop=True)