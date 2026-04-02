from fastapi import FastAPI
from pydantic import BaseModel
from src.predict import predict_price

app = FastAPI()

class CarInput(BaseModel):
    Present_Price: float
    Kms_Driven: int
    Fuel_Type: str
    Seller_Type: str
    Transmission: str
    Owner: int
    Year: int
    Car_Name: str

@app.get("/")
def home():
    return {"message": "API is running 🚀"}

@app.post("/predict")
def predict(data: CarInput):
    input_data = data.dict()

    # same preprocessing
    input_data['Car_Age'] = 2024 - input_data['Year']
    input_data.pop('Year')
    input_data.pop('Car_Name')

    result = predict_price(input_data)

    return {"predicted_price": result}