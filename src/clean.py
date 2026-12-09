"""Load and clean the CDC BRFSS Alzheimer's & Healthy Aging dataset."""

import pandas as pd

# The 50 states + DC. The dataset also has rows for national totals ("US")
# and territories (e.g. PR, GU, VI), which can't be drawn on a US state map.
# Keeping them in the data but flagging them lets the app choose what to show.
STATE_CODES = {
    "AL", "AK", "AZ", "AR", "CA", "CO", "CT", "DE", "DC", "FL", "GA", "HI",
    "ID", "IL", "IN", "IA", "KS", "KY", "LA", "ME", "MD", "MA", "MI", "MN",
    "MS", "MO", "MT", "NE", "NV", "NH", "NJ", "NM", "NY", "NC", "ND", "OH",
    "OK", "OR", "PA", "RI", "SC", "SD", "TN", "TX", "UT", "VT", "VA", "WA",
    "WV", "WI", "WY",
}

# Only load the columns the dashboard uses. This cuts memory use, which
# matters on Streamlit Community Cloud's limited free resources.
COLUMNS = [
    "rowid", "yearstart", "locationabbr", "locationdesc", "class", "topic",
    "question", "data_value_unit", "data_value_type", "data_value",
    "data_value_footnote", "low_confidence_limit", "high_confidence_limit",
    "stratificationcategory1", "stratification1",
]


def load_and_clean(path):
    # Read only the needed columns
    df = pd.read_csv(path, usecols=COLUMNS)

    # Standardise column names to lowercase (safe if the source changes casing)
    df.columns = df.columns.str.lower()

    # Remove accidental duplicate rows (rowid is the dataset's unique row ID)
    df = df.drop_duplicates(subset="rowid")

    # Trim stray whitespace in text columns so filters and dropdowns match
    text_cols = [
        "locationabbr", "locationdesc", "class", "topic", "question",
        "data_value_unit", "data_value_type",
        "stratificationcategory1", "stratification1",
    ]
    for col in text_cols:
        df[col] = df[col].astype("string").str.strip()

    # Convert numeric columns. errors="coerce" turns non-numeric text
    # (symbols, blanks) into NaN instead of crashing.
    for col in ["data_value", "low_confidence_limit", "high_confidence_limit"]:
        df[col] = pd.to_numeric(df[col], errors="coerce")
    df["year"] = pd.to_numeric(df["yearstart"], errors="coerce")

    # Drop rows with no value or year. These are usually suppressed estimates
    # (small samples); data_value_footnote explains why. Dropping them is a
    # documented decision, so record how many were removed in the README.
    df = df.dropna(subset=["data_value", "year"])
    df["year"] = df["year"].astype(int)

    # Flag real US states + DC so the map can exclude national and territory
    # rows, while the data table can still show them.
    df["is_state"] = df["locationabbr"].isin(STATE_CODES)

    # Fill missing unit labels so dropdowns and charts never hit a null
    df["data_value_unit"] = df["data_value_unit"].fillna("Unknown")

    # Consistent order makes line charts and tables behave predictably
    df = df.sort_values(["topic", "question", "year", "locationabbr"])
    return df.reset_index(drop=True)