import pandas as pd
df = pd.read_csv("weather_history.csv", parse_dates=["time"])

print("First 5 rows of the raw data:")
print(df.head())
print()

df["date"] = df["time"].dt.date

daily = df.groupby("date").agg(
    temp_max=("temp_C", "max"),
    temp_min=("temp_C", "min"),
    temp_mean=("temp_C", "mean"),
    precip_total=("precip_mm", "sum"),
    humidity_mean=("humidity", "mean"),
    wind_mean=("wind_speed", "mean"),
).reset_index()

print("Daily summary: ")
print(daily.head())
print("Shape before lag features:", daily.shape)
print()

daily["day_of_year"] = pd.to_datetime(daily["date"]).dt.dayofyear

daily["temp_max_lag1"] = daily["temp_max"].shift(1)
daily["temp_max_lag2"] = daily["temp_max"].shift(2)
daily["temp_max_lag3"] = daily["temp_max"].shift(3)
daily["temp_max_lag7"] = daily["temp_max"].shift(7)
daily["temp_max_lag14"] = daily["temp_max"].shift(14)

daily = daily.dropna().reset_index(drop=True)
print("Daily with lag features:")
print(daily.head())
print("Shape after lag features:", daily.shape)
print()

daily.to_csv("daily_weather.csv", index=False)
print("Saved daily_weather.csv with", len(daily), "rows")


