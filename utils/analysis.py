import pandas as pd


def calculate_kpis(df):
    if df.empty:
        return {
            "total_rentals": 0,
            "average_rentals": 0,
            "registered_share": 0,
            "casual_share": 0,
            "peak_hour": None
        }

    total_rentals = df["cnt"].sum()
    average_rentals = df["cnt"].mean()

    total_users = df["casual"].sum() + df["registered"].sum()

    registered_share = (
        df["registered"].sum() / total_users * 100
        if total_users > 0 else 0
    )

    casual_share = (
        df["casual"].sum() / total_users * 100
        if total_users > 0 else 0
    )

    hourly_rentals = df.groupby("hour")["cnt"].mean()
    peak_hour = hourly_rentals.idxmax()

    return {
        "total_rentals": int(total_rentals),
        "average_rentals": round(average_rentals, 2),
        "registered_share": round(registered_share, 2),
        "casual_share": round(casual_share, 2),
        "peak_hour": int(peak_hour)
    }


def build_dynamic_insights(df):
    if df.empty:
        return ["No data available for the selected filters."]

    insights = []

    # Peak hour
    hourly_avg = df.groupby("hour")["cnt"].mean()
    peak_hour = hourly_avg.idxmax()

    insights.append(
        f"The busiest hour is {peak_hour}:00, "
        f"with an average of {hourly_avg.max():.1f} rentals."
    )

    # Best season
    seasonal_avg = df.groupby("season_name")["cnt"].mean()

    if not seasonal_avg.empty:
        best_season = seasonal_avg.idxmax()

        insights.append(
            f"{best_season} has the highest average rental count "
            f"({seasonal_avg.max():.1f} rentals per hour)."
        )

    # Working day vs weekend / holiday
    day_avg = df.groupby("day_type")["cnt"].mean()

    if len(day_avg) >= 2:
        busiest_day_type = day_avg.idxmax()

        insights.append(
            f"{busiest_day_type} has the higher average rentals "
            f"({day_avg.max():.1f} rentals per hour)."
        )

    # User type
    casual = df["casual"].sum()
    registered = df["registered"].sum()

    if casual + registered > 0:
        registered_percentage = registered / (casual + registered) * 100

        insights.append(
            f"Registered users account for "
            f"{registered_percentage:.1f}% of all rentals."
        )

    return insights


def get_correlation_data(df):
    features = [
        "hour",
        "temperature_c",
        "feels_like_c",
        "humidity_pct",
        "wind_speed_kmh"
    ]

    correlation = df[features + ["cnt"]].corr()

    return (
        correlation["cnt"]
        .drop("cnt")
        .sort_values(ascending=False)
    )
