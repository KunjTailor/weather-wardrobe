import pandas as pd
import streamlit as st
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error
from recommend_outfit import recommend_outfit

@st.cache_data
def load_data():
    df= pd.read_csv("daily_weather.csv")
    return df

df = load_data()

st.title("Weather Outfit Assistant")
st.write("Using your own machine learning to predict tomorrow's max temperature and recommend an outfit!")
st.subheader("Daily Weather Data (first few rows)")
st.dataframe(df.head())

df_model = df.copy()
df_model["temp_max_next"] = df_model["temp_max"].shift(-1)
df_model = df_model.dropna().reset_index(drop=True)

features_cols = ["temp_max", 
                 "temp_min",
                 "temp_mean",
                 "precip_total",
                 "humidity_mean",
                 "wind_mean",
                 "temp_max_lag1",
                 "temp_max_lag2",
                 "temp_max_lag3",
                 "temp_max_lag7",
                 "temp_max_lag14",
                 "day_of_year",
                ]

X = df_model[features_cols]
y = df_model["temp_max_next"]

split_index = int(len(df_model)*0.8)
X_train = X.iloc[:split_index]
y_train = y.iloc[:split_index]
X_test = X.iloc[split_index:]
y_test = y.iloc[split_index:]

model = RandomForestRegressor(
    n_estimators=200,
    random_state=42
)

model.fit(X_train, y_train)

y_pred = model.predict(X_test)

mae = mean_absolute_error(y_test, y_pred)

st.subheader("Model Performance")
st.write(f"Mean Absolute Error on test set: {mae:.2f} °C")


last_row = df_model.iloc[[-1]]
X_last = last_row[features_cols]
pred_next_c = model.predict(X_last)[0]
pred_next_f = (pred_next_c * 9/5) + 32

st.subheader("Tomorrow's Predicted Max Temperature")
st.write(f"Predicted Max Temperature: {pred_next_c:.2f} °C / {pred_next_f:.2f} °F")

st.subheader("How do you usually feel about this temperature?")
profile = st.radio(
    "Choose one:",
    ["Too Cold", "Just Right", "Too Hot"],
    index = 1
)

if profile == "Too Cold":
    adjusted_temp_f = pred_next_f - 3
elif profile == "Too Hot":
    adjusted_temp_f = pred_next_f + 3
else:
    adjusted_temp_f = pred_next_f

advice = recommend_outfit(adjusted_temp_f)

st.subheader("Outfit Recommendation for Tomorrow")
st.write(advice)

st.caption("Note: prediction based on the last year of local weather data and a Random Forest Model.")