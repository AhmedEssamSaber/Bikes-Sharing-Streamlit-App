
from pathlib import Path
import pandas as pd
import streamlit as st



SEASON_MAP = {
    1: "Spring",
    2: "Summer",
    3: "Fall",
    4: "Winter"
}

WEATHER_MAP = {
    1: "Clear / partly cloudy",
    2: "Mist / cloudy",
    3: "Light rain / snow",
    4: "Heavy rain / snow"
}

WEEKDAY_MAP = {
    0: "Sun",
    1: "Mon",
    2: "Tue",
    3: "Wed",
    4: "Thu",
    5: "Fri",
    6: "Sat"
}

MONTH_MAP = {
    1: "Jan",
    2: "Feb",
    3: "Mar",
    4: "Apr",
    5: "May",
    6: "Jun",
    7: "Jul",
    8: "Aug",
    9: "Sep",
    10: "Oct",
    11: "Nov",
    12: "Dec"
}



@st.cache_data
def load_data(file_path):

    file_path = Path(file_path)

    if not file_path.exists():
        raise FileNotFoundError(f"Dataset not found: {file_path}")

    df = pd.read_csv(file_path)

    required_columns = [
        "instant", "dteday", "season", "yr",
        "mnth", "hr", "holiday", "weekday",
        "workingday", "weathersit", "temp",
        "atemp", "hum", "windspeed",
        "casual", "registered", "cnt"
    ]

    missing_columns = [
        col for col in required_columns
        if col not in df.columns
    ]

    if missing_columns:
        raise ValueError(f"Missing columns: {missing_columns}")


    df["date"] = pd.to_datetime(
        df["dteday"],
        errors="coerce"
    )

    if df["date"].isna().any():
        raise ValueError("Invalid dates found in dteday.")

    df["year"] = df["yr"].map({
        0: 2011,
        1: 2012
    })

    df["month"] = df["mnth"]
    df["hour"] = df["hr"]


    df["season_name"] = df["season"].map(SEASON_MAP)

    df["weather"] = df["weathersit"].map(WEATHER_MAP)

    df["weekday_name"] = df["weekday"].map(WEEKDAY_MAP)

    df["month_name"] = df["mnth"].map(MONTH_MAP)

    df["day_type"] = df["workingday"].map({
        1: "Working day",
        0: "Weekend / holiday"
    })


    df["temperature_c"] = df["temp"] * 41

    df["feels_like_c"] = df["atemp"] * 50

    df["humidity_pct"] = df["hum"] * 100

    df["wind_speed_kmh"] = df["windspeed"] * 67

    return df


def filter_data(
    df,
    date_selection,
    years,
    months,
    seasons,
    weather,
    day_types,
    hours
):

    if isinstance(date_selection, (tuple, list)):
        start_date, end_date = date_selection
    else:
        start_date = end_date = date_selection

    mask = (
        df["date"].dt.date.between(start_date, end_date)
        & df["year"].isin(years)
        & df["month"].isin(months)
        & df["season_name"].isin(seasons)
        & df["weather"].isin(weather)
        & df["day_type"].isin(day_types)
        & df["hour"].between(hours[0], hours[1])
    )

    return df.loc[mask].copy()
