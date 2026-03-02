import pandas as pd
from statsmodels.tsa.arima.model import ARIMA

def generate_production_forecast(data):
    df = pd.DataFrame(data)
    df = df.sort_values("date")

    model = ARIMA(df["total_eggs"], order=(5,1,2))
    model_fit = model.fit()

    forecast = model_fit.forecast(steps=7)

    return forecast.tolist()