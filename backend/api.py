# backend/api.py
from fastapi import FastAPI
from pydantic import BaseModel
import pandas as pd
import os
import numpy as np
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
import datetime

app = FastAPI(title="BioCloud API", version="5.1")

DATA_DIR = "data"
GLOBAL_CSV = os.path.join(DATA_DIR, "openaq.csv")

# --- Cargar datos ---
df = pd.read_csv(GLOBAL_CSV, sep=None, engine="python")
df = df.dropna(subset=["Value"])

# Normalizar columnas clave
if "Country Code" in df.columns:
    df["country"] = df["Country Code"]
elif "country" in df.columns:
    df["country"] = df["country"]
else:
    df["country"] = "UNK"

df["dayofyear"] = pd.to_datetime(df["Last Updated"], errors="coerce").dt.dayofyear
df = df.dropna(subset=["dayofyear"])

# Codificar países
countries = {c: i for i, c in enumerate(df["country"].unique())}
df["country_code"] = df["country"].map(countries)

# Features y target
X = df[["dayofyear", "country_code"]]
y = df["Value"]

# Entrenar modelo
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
model = RandomForestRegressor(n_estimators=200, random_state=42)
model.fit(X_train, y_train)

# --- API Models ---
class PredictRequest(BaseModel):
    country: str | None = None

# --- Rutas ---
@app.get("/")
def root():
    return {"msg": "🌱 BioCloud API v5.1 con ML activo 🚀"}

@app.get("/data/openaq")
def get_data():
    return df.head(500).to_dict(orient="records")

@app.post("/predict")
def predict(req: PredictRequest):
    if req.country and req.country in countries:
        country_code = countries[req.country]
    else:
        country_code = np.random.choice(list(countries.values()))

    today = datetime.datetime.now().timetuple().tm_yday
    X_new = np.array([[today, country_code]])
    pred = model.predict(X_new)[0]

    return {
        "country": req.country,
        "predicted_value": round(float(pred), 2),
        "unit": "µg/m³",
        "model": "RandomForestRegressor"
    }
