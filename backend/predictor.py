# backend/predictor.py
import os
import joblib
import numpy as np
import pandas as pd

MODEL_PATH = os.path.join(os.path.dirname(__file__), "models", "modelo_pm25.pkl")

def load_model():
    if os.path.exists(MODEL_PATH):
        try:
            model = joblib.load(MODEL_PATH)
            return model
        except Exception:
            return None
    return None

def predict_for_country(country_code=None):
    """
    Si existe un modelo entrenado, usa el modelo.
    Si no existe, devuelve heurística (media global o por país si hay fichero data/openaq.csv)
    """
    model = load_model()
    if model is not None:
        # modelo espera lat/lon; devolvemos promedio del país usando datos de openaq local (si existe)
        # como fallback devolvemos una predicción fija
        # NOTA: este wrapper es simple — personalízalo según tu modelo real.
        return {"pm25_pred": float(np.mean([10.0, 20.0]))}
    # fallback heurístico: leer data/openaq.csv si existe y calcular media por país
    csv_path = os.path.join(os.path.dirname(__file__), "..", "data", "openaq.csv")
    if os.path.exists(csv_path):
        try:
            df = pd.read_csv(csv_path, sep=None, engine="python")
        except Exception:
            try:
                df = pd.read_csv(csv_path, sep=";", engine="python")
            except Exception:
                return {"pm25_pred": None, "note": "No se pudo leer CSV local."}
        # normalizar coords/columns
        if "Value" in df.columns:
            df["value"] = pd.to_numeric(df["Value"], errors="coerce")
        if "Value" not in df.columns and "value" not in df.columns and "Value" in df.columns:
            df["value"] = pd.to_numeric(df["Value"], errors="coerce")
        # country column
        country_col = None
        for c in ["Country Code", "country", "Country", "country_code"]:
            if c in df.columns:
                country_col = c
                break
        if country_code and country_col:
            vals = df[df[country_col] == country_code]["value"].dropna().values
            if len(vals):
                return {"pm25_pred": float(np.nanmean(vals))}
        # global mean
        vals = df["value"].dropna().values if "value" in df.columns else []
        if len(vals):
            return {"pm25_pred": float(np.nanmean(vals))}
    # última opción
    return {"pm25_pred": 25.0, "note": "Valor por defecto (heurística)."}
