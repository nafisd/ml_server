from fastapi import FastAPI
from database import supabase
from forecast_service import generate_production_forecast

app = FastAPI()

@app.get("/")
def health():
    return {"status": "ML Server Running"}

@app.post("/forecast/{batch_id}")
def forecast_batch(batch_id: str):
    response = supabase.table("egg_production") \
        .select("*") \
        .eq("batch_id", batch_id) \
        .execute()

    data = response.data

    if len(data) < 30:
        return {"error": "Not enough data"}

    forecast = generate_production_forecast(data)

    return {"forecast_next_7_days": forecast}