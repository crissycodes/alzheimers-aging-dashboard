import streamlit as st
import plotly.express as px
from src.clean import load_and_clean

st.set_page_config(page_title="Alzheimer's & Healthy Aging", layout="wide")


@st.cache_data
def get_data():
    # Cached so the CSV is only read and cleaned once per session
    return load_and_clean("data/raw/alzheimers_brfss.csv")


def options(series, first=None):
    """Sorted unique values, with one preferred value (e.g. 'Overall') first."""
    vals = sorted(series.dropna().unique())
    if first in vals:
        vals.remove(first)
        vals.insert(0, first)
    return vals


df = get_data()

st.title("Alzheimer's & Healthy Aging: US State Trends")
st.caption("Source: CDC BRFSS. Survey estimates, not clinical diagnoses.")

# ---- Sidebar filters, narrowing step by step: class > topic > question ----
st.sidebar.header("Filters")

classes = options(df["class"])
default_class = classes.index("Cognitive Decline") if "Cognitive Decline" in classes else 0
cls = st.sidebar.selectbox("Category", classes, index=default_class)
sub = df[df["class"] == cls]

topic = st.sidebar.selectbox("Topic", options(sub["topic"]))
sub = sub[sub["topic"] == topic]

question = st.sidebar.selectbox("Question", options(sub["question"]))
sub = sub[sub["question"] == question]

# A question can be reported as different value types (e.g. crude vs
# age-adjusted). Mixing them would double count, so pick one.
vtype = st.sidebar.selectbox("Value type", options(sub["data_value_type"]))
sub = sub[sub["data_value_type"] == vtype]

# Pick ONE breakdown and ONE group to avoid double counting
cat = st.sidebar.selectbox(
    "Breakdown", options(sub["stratificationcategory1"], first="Overall")
)
sub = sub[sub["stratificationcategory1"] == cat]
group = st.sidebar.selectbox("Group", options(sub["stratification1"], first="Overall"))
sub = sub[sub["stratification1"] == group]

# Keep real US states + DC only, so national and territory rows don't
# distort the map, the trend line, or the averages
sub = sub[sub["is_state"]]

# Stop gracefully if this filter combination has no data
if sub.empty:
    st.warning("No data for this combination. Try a different filter.")
    st.stop()

unit = sub["data_value_unit"].iloc[0]
years = sorted(sub["year"].unique())

# A single-year dataset can't use a slider, so handle that case
if len(years) > 1:
    year = st.sidebar.select_slider("Year", options=years, value=years[-1])
else:
    year = years[0]
current = sub[sub["year"] == year]

st.subheader(question)
st.caption(f"Value type: {vtype} | Unit: {unit} | Breakdown: {cat}: {group}")

# ---- Charts ----
col1, col2 = st.columns(2)
with col1:
    fig = px.choropleth(
        current,
        locations="locationabbr",
        locationmode="USA-states",
        color="data_value",
        scope="usa",
        hover_name="locationdesc",
        # Same colour scale for every year, so years are comparable
        range_color=(sub["data_value"].min(), sub["data_value"].max()),
        labels={"data_value": unit},
        title=f"{year} by state",
    )
    st.plotly_chart(fig, use_container_width=True)

with col2:
    # Simple (unweighted) mean of state values, not a true national figure,
    # because states have different populations
    trend = sub.groupby("year")["data_value"].mean().reset_index()
    fig2 = px.line(
        trend, x="year", y="data_value", markers=True,
        labels={"data_value": unit},
        title="Average of state values over time (unweighted)",
    )
    st.plotly_chart(fig2, use_container_width=True)

# ---- Data table with confidence limits ----
st.subheader(f"Data for {year}")
table = current[
    ["locationdesc", "data_value", "low_confidence_limit", "high_confidence_limit"]
].rename(columns={
    "locationdesc": "State",
    "data_value": f"Value ({unit})",
    "low_confidence_limit": "Lower CI",
    "high_confidence_limit": "Upper CI",
})
st.dataframe(table.sort_values(f"Value ({unit})", ascending=False),
             use_container_width=True, hide_index=True)