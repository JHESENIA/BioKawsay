import streamlit as st
import pandas as pd
import os
import numpy as np
import matplotlib.pyplot as plt

def main():
    st.title("📊 Dashboard — Resumen de Datos")
    st.markdown("Bienvenido al **Dashboard de BioCloud** 🌱")

    BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
    CSV_PATH = os.path.join(BASE_DIR, "data", "openaq.csv")

    if os.path.exists(CSV_PATH):
        df = pd.read_csv(CSV_PATH, engine="python")
        st.success(f"✅ Archivo cargado: {CSV_PATH}")
    else:
        st.warning("⚠️ No se encontró el archivo `openaq.csv`, se usarán datos simulados.")
        df = pd.DataFrame({
            "country": ["PER", "BRA", "USA", "CHN", "IND", "ESP", "FRA", "RUS"],
            "city": ["Lima", "São Paulo", "New York", "Beijing", "Delhi", "Madrid", "Paris", "Moscú"],
            "pm25": [35, 50, 42, 90, 85, 20, 25, 60],
            "date": pd.date_range("2024-01-01", periods=8)
        })

    st.subheader("🔍 Vista Previa de Datos")
    st.dataframe(df.head(20))

    st.subheader("📈 Estadísticas Rápidas")
    st.write(df.describe(include="all"))

    st.subheader("🌍 Contaminación promedio por país (PM2.5)")
    df_country = df.groupby("country")["pm25"].mean().reset_index()
    fig, ax = plt.subplots(figsize=(8, 4))
    ax.bar(df_country["country"], df_country["pm25"], color="orange")
    ax.set_ylabel("PM2.5 (µg/m³)")
    ax.set_xlabel("País")
    ax.set_title("Nivel promedio de contaminación por país")
    st.pyplot(fig)

    st.subheader("🏙 Contaminación por ciudad")
    fig2, ax2 = plt.subplots(figsize=(8, 4))
    ax2.scatter(df["city"], df["pm25"], color="red", s=100)
    ax2.set_ylabel("PM2.5 (µg/m³)")
    ax2.set_xlabel("Ciudad")
    ax2.set_title("Contaminación por ciudad")
    st.pyplot(fig2)
