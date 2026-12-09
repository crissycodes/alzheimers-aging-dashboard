# Alzheimer's & Healthy Aging Dashboard

Interactive Streamlit dashboard of US state-level Alzheimer's and healthy aging indicators from CDC BRFSS data.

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
