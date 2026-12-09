# Alzheimer's & Healthy Aging Dashboard

Interactive Streamlit dashboard of US state-level Alzheimer's and healthy aging indicators from CDC BRFSS data.

**Live app:** [Open the dashboard](https://alzheimers-aging-dashboard-qhxttpcrm5m5ppictkulkq.streamlit.app)

![Dashboard screenshot](docs/screenshot.png)

## Why I built this
I believe open data is most useful when people can actually explore it. Coming from 5+ years of software development and currently studying for an MSc in Data Science, I built this dashboard to learn how to clean, analyse, and present health data in a transparent, reproducible way, with a growing interest in how AI and open data can support aging and Alzheimer's research.

## What it does
- Explore indicators by category, topic, question, year, and state
- Map of state-level values for a chosen year, plus a trend chart over time
- Filter by age group and, optionally, one extra split (sex or race/ethnicity) so groups are never double counted
- Separate value types (percentages vs. mean days) so incompatible measures are never mixed
- Data table with 95% confidence limits

## Data
- **Source:** CDC, *Alzheimer's Disease and Healthy Aging Data* (Behavioral Risk Factor Surveillance System, BRFSS), via data.cdc.gov
- **Downloaded:** 09 Dec 2026
- **Raw file:** 284,142 rows, about 117 MB. It is too large for GitHub, so it is not in the repo (`data/raw/` is git-ignored).
- **App file:** `data/alzheimers_brfss_slim.csv.gz` (about 4 MB). `make_slim.py` builds it from the raw file, keeping only the columns the app uses and the rows with a published estimate.
- To rebuild: download the full dataset from data.cdc.gov into `data/raw/alzheimers_brfss.csv` (in pages, since the API caps a single request at 100,000 rows), then run `python make_slim.py`.
- Values are survey estimates, not clinical diagnoses.

## Data cleaning
- Downloaded the full dataset in pages (284,142 rows). A single API request is capped at 100,000 rows.
- Removed 91,334 rows with no published estimate. The CDC suppresses estimates when the sample size is under 50 or the relative standard error exceeds 30% (78,875 rows), or marks them "No Data Available" (12,459 rows).
- Kept 192,808 rows. No duplicate rows were found.
- `rowid` is not a unique key (36,046 distinct values across 284,142 rows), so it was not used to deduplicate. An early version of the cleaning code did this and silently dropped about 163,000 rows. I caught it by reconciling row counts at each step.
- Each row combines two breakdown layers: age group (Overall, 50-64, 65+), plus an optional sex or race/ethnicity split. The dashboard filters both layers to avoid double counting.
- Flagged the 50 states and DC for mapping. National (US), territory (PR, GU, VI) and Census region (MDW, NRE, SOU, WEST) rows are excluded from the map and charts.

## Key findings
*Adults aged 50+; self-reported survey data on subjective cognitive decline (SCD) or memory loss.*

- **Participation varies a lot by year.** The SCD questions come from an optional survey module. Among the 50 states and DC, the number reporting overall estimates was 34 (2015), 21 (2016), 9 (2017), 6 (2018), 48 (2019), 22 (2020), 15 (2021) and 18 (2022). Because the participating states change, comparing years or reading a trend from summary values would be misleading.
- **Estimates differ across states, with wide uncertainty.** In 2022, among the 18 reporting states, the share of older adults with SCD who said it interferes with social activities or household chores ranged from 26.6% in Arizona to 41.6% in South Carolina. Arizona's 95% confidence interval was 21.0 to 33.0, so small differences between states may be within sampling error.
- **Talking with a health care professional.** In 2022, the share of older adults with SCD who had discussed it with a health care professional ranged from 36.1% in Arizona to 54.0% in Maine (Arizona's confidence interval: 29.9 to 42.7).

These are survey estimates of self-reported memory problems, not diagnoses. They cannot explain why states differ.

## Limitations
- Self-reported survey data, subject to reporting bias
- Shows patterns, not causes
- The SCD questions are an optional module, so participating states differ by year and no national trend can be read from this dashboard
- Confidence intervals are wide for some states, so rankings of individual states should be treated cautiously
- Question wording and sample sizes may change across years
- Some subgroup estimates (small racial or ethnic groups, small states) are suppressed by the CDC and do not appear

## Run locally
```bash
git clone https://github.com/crissycodes/alzheimers-aging-dashboard.git
cd alzheimers-aging-dashboard
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\Activate.ps1
pip install -r requirements.txt
streamlit run app.py
```

## Project structure
```
├── app.py                          # Streamlit app
├── make_slim.py                    # Builds the compressed dataset the app uses
├── src/clean.py                    # Data loading and cleaning
├── notebooks/                      # Data exploration
├── data/
│   ├── alzheimers_brfss_slim.csv.gz  # Dataset used by the app
│   └── raw/                        # Full CDC download (git-ignored)
├── docs/screenshot.png
└── requirements.txt
```

## Tech stack
Python, pandas, Streamlit, Plotly

## Next steps
- Investigate duplicate summary rows for 2019 (two "United States, DC & Territories" values for some questions) and add the missing field to the cleaning step
- Replace the unweighted average trend line with a state-by-state comparison, and show how many states reported each year
- Add confidence intervals to charts
- Build a baseline ML model on a related dataset

## Disclaimer
This project is for education and research exploration. It does not provide medical advice.

## License
MIT. Data courtesy of the US CDC.

## Author
**Christopher Kada** · [LinkedIn](https://www.linkedin.com/in/christopher-kada) · [GitHub](https://github.com/crissycodes)