import streamlit as st
import numpy as np
import matplotlib.pyplot as plt

def main():
    st.title("🔮 Predicciones de Contaminación")
    st.markdown("Visualización de predicciones simuladas de PM2.5 para los próximos años.")

    años_hist = np.arange(2015, 2025)
    valores_hist = np.random.randint(20, 90, size=10)
    coef = np.polyfit(años_hist, valores_hist, 2)
    polinomio = np.poly1d(coef)

    años_futuro = np.arange(2025, 2031)
    predicciones = polinomio(años_futuro)

    fig, ax = plt.subplots(figsize=(8,4))
    ax.plot(años_hist, valores_hist, "bo-", label="Histórico")
    ax.plot(años_futuro, predicciones, "r--", label="Predicción")
    ax.set_xlabel("Año")
    ax.set_ylabel("Nivel de contaminación (µg/m³)")
    ax.set_title("Tendencia de contaminación (PM2.5)")
    ax.legend()
    st.pyplot(fig)
