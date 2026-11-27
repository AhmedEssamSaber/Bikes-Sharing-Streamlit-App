
import streamlit as st
import pandas as pd
from pathlib import Path

from utils.data_loader import load_data, filter_data
from utils.analysis import calculate_kpis, build_dynamic_insights
from utils.figures import (
    plot_daily, plot_hourly, plot_day_type,
    plot_heatmap, plot_season, plot_weather,
    plot_temperature, plot_correlation, plot_users
)

# Configuration
st.set_page_config(page_title="Bike Sharing Analysis", page_icon="🚲", layout="wide")

st.title("🚲 Bike Sharing Demand Analysis")
st.caption("Explore bike rental patterns, user behavior, and weather impact.")
st.write("**Question:** What drives bike rental demand, and when is it highest?")

# Load data
DATA_PATH = Path(__file__).parent / "data" / "hour.csv"
df = load_data(DATA_PATH)

# Sidebar
st.sidebar.header("Dashboard Filters")

show_data = st.sidebar.checkbox("Show sample data")
if show_data:
    st.sidebar.write("Preview")
    st.dataframe(df.head(100), hide_index=True)

min_date = df["date"].min().date()
max_date = df["date"].max().date()

dates = st.sidebar.date_input(
    "Date Range",
    value=(min_date, max_date),
    min_value=min_date,
    max_value=max_date
)

years = st.sidebar.multiselect(
    "Year", sorted(df["year"].unique()),
    default=sorted(df["year"].unique())
)

seasons = st.sidebar.multiselect(
    "Season", sorted(df["season_name"].dropna().unique()),
    default=sorted(df["season_name"].dropna().unique())
)

weather = st.sidebar.multiselect(
    "Weather", sorted(df["weather"].dropna().unique()),
    default=sorted(df["weather"].dropna().unique())
)

day_types = st.sidebar.multiselect(
    "Day Type", sorted(df["day_type"].dropna().unique()),
    default=sorted(df["day_type"].dropna().unique())
)

months = st.sidebar.multiselect(
    "Month", sorted(df["month"].unique()),
    default=sorted(df["month"].unique())
)

hours = st.sidebar.slider("Hour Range", 0, 23, (0, 23))

# Apply filters
if len(dates) == 2:
    start_date, end_date = dates
else:
    start_date = end_date = dates[0] if dates else min_date

data = filter_data(
    df,
    (start_date, end_date),
    years, months, seasons, weather, day_types, hours
)

st.caption(f"Showing {len(data):,} of {len(df):,} records.")

if data.empty:
    st.warning("No data available. Please change your filters.")
    st.stop()

# KPIs
kpis = calculate_kpis(data)

c1, c2, c3, c4, c5 = st.columns(5)

c1.metric("Total Rentals", f"{kpis['total_rentals']:,}", border=True)
c2.metric("Average Rentals", f"{kpis['average_rentals']:,.1f}", border=True)
c3.metric("Registered Users", f"{kpis['registered_share']:.1f}%", border=True)
c4.metric("Casual Users", f"{kpis['casual_share']:.1f}%", border=True)
c5.metric("Peak Hour", f"{kpis['peak_hour']}:00", border=True)

# Dashboard Pages (Tabs)
tab1, tab2, tab3, tab4 = st.tabs([
    "Rental Trends",
    "User Behavior",
    "Weather & Seasons",
    "Hourly Patterns"
])

with tab1:
    st.header("Rental Trends Over Time")
    st.plotly_chart(plot_daily(data), width="stretch")

    c1, c2 = st.columns(2)
    with c1:
        st.plotly_chart(plot_hourly(data), width="stretch")
    with c2:
        st.plotly_chart(plot_day_type(data), width="stretch")

with tab2:
    st.header("User Behavior")
    st.plotly_chart(plot_users(data), width="stretch")

with tab3:
    st.header("Weather and Seasonal Analysis")

    c1, c2 = st.columns(2)
    with c1:
        st.plotly_chart(plot_season(data), width="stretch")
    with c2:
        st.plotly_chart(plot_weather(data), width="stretch")

    st.plotly_chart(plot_temperature(data), width="stretch")

    st.subheader("Correlation Analysis")
    st.plotly_chart(plot_correlation(data), width="stretch")

with tab4:
    st.header("Hourly Rental Patterns")
    st.plotly_chart(plot_heatmap(data), width="stretch")

# Insights
st.divider()
st.header("Key Insights")

for insight in build_dynamic_insights(data):
    st.markdown(f"- {insight}")

st.divider()
st.caption("Bike Sharing Dataset | Capital Bikeshare | 2011–2012")
