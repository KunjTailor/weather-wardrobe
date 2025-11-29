import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error
from recommend_outfit import recommend_outfit

df = pd.read_csv("daily_weather.csv")

print(df.head())
print()

df["temp_max_next"] = df["temp_max"].shift(-1)

df = df.dropna().reset_index(drop=True)

print("With target (temp_max_next):")
print(df.head())
print()


features_cols = ["temp_max", "temp_min", "temp_mean", "precip_total"]

X = df[features_cols]
y = df["temp_max_next"]

print("Features sample (x): ")
print(X.head())
print("\nTarget sample (y): ")
print(y.head())
print()

split_index = int(len(df) * 0.8)

X_train = X.iloc[:split_index]
y_train = y.iloc[:split_index]

X_test = X.iloc[split_index:]
y_test = y.iloc[split_index:]

print(f"Training on {len(X_train)} days, testing on {len(X_test)} days. ")
print()

model = RandomForestRegressor(
    n_estimators=200,
    random_state = 42
)

model.fit(X_train, y_train)

print("Model training complete. ")
print()

y_pred = model.predict(X_test)

mae = mean_absolute_error(y_test, y_pred)
print(f"Mean Absolute Error on test set: {mae:.2f} °C")

last_row = df.iloc[-1:]
X_last = last_row[features_cols]

pred_next = model.predict(X_last)[0]

print()
print("Based on the most recent day in daily_weather.csv: ")
print("Precicted max temperature for the NEXT day: {:.2f} °C".format(pred_next))

pred_next_f = (pred_next * 9/5) + 32
print("Predicted max temperature for the NEXT day: {:.2f} °F".format(pred_next_f))

advice = recommend_outfit(pred_next_f)

print()
print("Outfit recommendation for tiomorrow based on predict high:")
print(advice)