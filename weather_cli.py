import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error
from recommend_outfit import recommend_outfit


def load_data():
    df = pd.read_csv("daily_weather.csv")
    return df

def main():
    df = load_data()

    print("=== Weather Outfit Assistant (Terminal Version) ===\n")
    print("Using your own machine learning model to predict tomorrow's max temperature and recommend an outfit.\n")

    print("Daily Weather Data (first few rows):")
    print(df.head())
    print()

   
    df_model = df.copy()
    df_model["temp_max_next"] = df_model["temp_max"].shift(-1)
    df_model = df_model.dropna().reset_index(drop=True)

    feature_cols = [
        "temp_max",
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

    X = df_model[feature_cols]
    y = df_model["temp_max_next"]

    split_index = int(len(df_model) * 0.8)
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

    print(f"Model performance:")
    print(f"- Mean Absolute Error on test set: {mae:.2f} °C (~{mae * 9/5:.2f} °F)")
    print()

    # --- PREDICT TOMORROW ---
    last_row = df_model.iloc[[-1]]
    X_last = last_row[feature_cols]

    pred_next_c = model.predict(X_last)[0]
    pred_next_f = (pred_next_c * 9/5) + 32

    print("Tomorrow's Predicted Max Temperature:")
    print(f"- {pred_next_c:.2f} °C / {pred_next_f:.2f} °F")
    print()

    # --- SIMPLE "PROFILE" INPUT (REPLACES st.radio) ---
    print("How do you usually feel about this kind of temperature?")
    print("1 = Too Cold, 2 = Just Right, 3 = Too Hot")
    choice = input("Enter 1, 2, or 3: ").strip()

    if choice == "1":
        profile = "Too Cold"
        adjusted_temp_f = pred_next_f - 3
    elif choice == "3":
        profile = "Too Hot"
        adjusted_temp_f = pred_next_f + 3
    else:
        profile = "Just Right"
        adjusted_temp_f = pred_next_f

    # --- OUTFIT RECOMMENDATION ---
    advice = recommend_outfit(adjusted_temp_f)

    print("\nOutfit Recommendation for Tomorrow (for someone who feels:", profile + "):")
    print("-", advice)
    print("\nNote: prediction based on the last year of local weather data and a Random Forest model.")

if __name__ == "__main__":
    main()



