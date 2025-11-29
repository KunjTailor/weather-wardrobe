import requests
import pandas as pd
from datetime import date, timedelta

LAT = 40.0
LON = -75.7

today = date.today()
start_date = today - timedelta(days=365)

url = "https://archive-api.open-meteo.com/v1/archive"
params = {
    "latitude": LAT,
    "longitude": LON,
    "start_date": start_date.isoformat(),
    "end_date": today.isoformat(),
    "hourly": [
        "temperature_2m",
        "relativehumidity_2m",
        "precipitation",
        "windspeed_10m",
    ],
    "timezone": "auto",
}
response = requests.get(url, params=params)
response.raise_for_status()
data = response.json()

df = pd.DataFrame({
    "time": data["hourly"]["time"],
    "temp_C": data["hourly"]["temperature_2m"],
    "humidity": data["hourly"]["relativehumidity_2m"],
    "precip_mm": data["hourly"]["precipitation"],
    "wind_speed": data["hourly"]["windspeed_10m"],  
})

df["time"] = pd.to_datetime(df["time"])

df.to_csv("weather_history.csv", index=False)

print("Saved weather_history.csv with", len(df), "rows")
print(df.head())

print("Time range:", df["time"].min(), "to", df["time"].max())
