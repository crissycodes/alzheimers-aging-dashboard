# Alzheimer's & Healthy Aging Dashboard

Interactive Streamlit dashboard of US state-level Alzheimer's and healthy aging indicators from CDC BRFSS data.

**Live app:** [Open the dashboard](https://alzheimers-aging-dashboard-qhxttpcrm5m5ppictkulkq.streamlit.app)

![Dashboard screenshot](docs/screenshot.png)

## Why I built this
I believe open data is most useful when people can actually explore it. Coming from 5+ years of software development and currently studying for an MSc in Data Science, I built this dashboard to learn how to clean, analyse, and present health data in a transparent, reproducible way, with a growing interest in how AI and open data can support aging and Alzheimer's research.

## What it does
- Explore indicators by topic, question, year, and state
- Map view of state-level values, plus a trend line over time
- Filter by one breakdown at a time (age, sex, race/ethnicity) to avoid double counting
- View the underlying data table

## Data
- **Source:** CDC, *Alzheimer's Disease and Healthy Aging Data* (Behavioral Risk Factor Surveillance System, BRFSS), via data.cdc.gov
- **File:** `data/raw/alzheimers_brfss.csv`
- **Downloaded:** 09 Dec 2026
- Values are survey estimates, not clinical diagnoses.

## Data cleaning
- Downloaded the full dataset in pages (284,142 rows); a single API request is capped at 100,000 rows.
- Removed 91,334 rows with no published estimate. The CDC suppresses estimates when the sample size is under 50 or the relative standard error exceeds 30% (78,875 rows), or marks them "No Data Available" (12,459 rows).
- Kept 192,808 rows. No duplicate rows were found.
- `rowid` is not a unique key (36,046 distinct values across 284,142 rows), so it was not used to deduplicate.
- Each row combines two breakdown layers (age group, plus an optional sex or race/ethnicity split). The dashboard filters one breakdown at a time to avoid double counting.
- Flagged the 50 states and DC for mapping. National (US), territory (PR, GU, VI), and Census region (MDW, NRE, SOU, WEST) rows are excluded from the map and trend line.

## Clean data check (`src.clean.load_and_clean`)
Output from:
```python
from src.clean import load_and_clean

df = load_and_clean("data/raw/alzheimers_brfss.csv")
print(df.shape)
print(df["is_state"].value_counts())
print(sorted(df.loc[~df["is_state"], "locationabbr"].unique()))
print(df["data_value_type"].value_counts())
print(df["data_value_unit"].value_counts())
```

```text
(29673, 17)
is_state
True     24922
False     4751
Name: count, dtype: int64
['GU', 'MDW', 'NRE', 'PR', 'SOU', 'US', 'VI', 'WEST']
data_value_type
Percentage    27353
Mean           2320
Name: count, dtype: int64[pyarrow]
data_value_unit
%         27353
Number     2320
Name: count, dtype: int64[pyarrow]
```

## Limitations
- Self-reported survey data, subject to reporting bias
- Shows patterns, not causes
- Question wording and sample sizes may change across years
- Some states or years have missing values

## Run locally
```bash
git clone https://github.com/crissycodes/alzheimers-aging-dashboard.git
cd alzheimers-aging-dashboard
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py
```

## Project structure
```
├── app.py            # Streamlit app
├── src/clean.py      # Data loading and cleaning
├── notebooks/        # Data exploration
├── data/raw/         # Source CSV
└── requirements.txt
```

## Tech stack
Python, pandas, Streamlit, Plotly

## Next steps
- Add a state comparison view
- Add confidence intervals to charts
- Build a baseline ML model on a related dataset

## Disclaimer
This project is for education and research exploration. It does not provide medical advice.

## License
MIT. Data courtesy of the US CDC.

## Author
**Christopher Kada** · [LinkedIn](https://www.linkedin.com/in/christopher-kada) · [GitHub](https://github.com/crissycodes)
