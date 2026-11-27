
import pandas as pd
import plotly.express as px

def plot_daily(data):
    daily = data.groupby("date", as_index=False)["cnt"].sum()

    return px.line(
        daily, x="date", y="cnt",
        title="Daily Bike Rentals",
        labels={"date": "Date", "cnt": "Rentals"}
    )


def plot_hourly(data):
    hourly = data.groupby("hour", as_index=False)["cnt"].mean()

    return px.bar(
        hourly, x="hour", y="cnt",
        title="Average Rentals by Hour",
        labels={"hour": "Hour", "cnt": "Average Rentals"}
    )


def plot_day_type(data):
    hourly = data.groupby(
        ["hour", "day_type"], as_index=False
    )["cnt"].mean()

    return px.line(
        hourly, x="hour", y="cnt",
        color="day_type", markers=True,
        title="Working Days vs Weekends"
    )


def plot_heatmap(data):
    order = ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"]

    heatmap = data.pivot_table(
        index="weekday_name",
        columns="hour",
        values="cnt",
        aggfunc="mean"
    ).reindex(order)

    return px.imshow(
        heatmap,
        title="Average Rentals by Weekday and Hour",
        aspect="auto",
        color_continuous_scale="YlGnBu"
    )


def plot_season(data):
    season = data.groupby("season_name", as_index=False)["cnt"].mean()

    return px.bar(
        season, x="season_name", y="cnt",
        title="Average Rentals by Season"
    )


def plot_weather(data):
    weather = data.groupby("weather", as_index=False)["cnt"].mean()

    return px.bar(
        weather, x="weather", y="cnt",
        title="Average Rentals by Weather"
    )


def plot_temperature(data):
    return px.scatter(
        data, x="temperature_c", y="cnt",
        opacity=0.35,
        trendline="ols",
        title="Temperature vs Bike Rentals"
    )


def plot_correlation(data):
    correlation = data.select_dtypes(include="number").corr()["cnt"]
    correlation = correlation.drop("cnt", errors="ignore").dropna()

    corr_df = correlation.rename("correlation").reset_index()
    corr_df.columns = ["feature", "correlation"]

    return px.bar(
        corr_df, x="correlation", y="feature",
        orientation="h",
        title="Correlation with Total Rentals"
    )


def plot_users(data):
    users = pd.DataFrame({
        "User Type": ["Casual", "Registered"],
        "Rentals": [data["casual"].sum(), data["registered"].sum()]
    })

    return px.pie(
        users, names="User Type", values="Rentals",
        title="Casual vs Registered Users",
        hole=0.45
    )
