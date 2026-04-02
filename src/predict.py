import joblib
import pandas as pd

model = joblib.load("models/car_price_pipeline.pkl")

def predict_price(data: dict):
    df = pd.DataFrame([data])
    prediction = model.predict(df)
    return float(prediction[0])