import streamlit as st
import pandas as pd
import geopandas as gpd
import folium
from streamlit_folium import st_folium
import os

def main():
    st.title("🌍 Mapa Global — Reseña")
    st.markdown("Este mapa muestra la distribución global de la contaminación (PM2.5).")

    # Datos simulados
    df_country = pd.DataFrame({
        "country": ["PER", "BRA", "USA", "CHN", "IND", "ESP", "FRA", "RUS"],
        "pm25": [35, 50, 42, 90, 85, 20, 25, 60]
    })

    m = folium.Map(location=[20,0], zoom_start=2, tiles="cartodbpositron")
    for i, row in df_country.iterrows():
        folium.CircleMarker(
            location=[np.random.randint(-60,60), np.random.randint(-180,180)],
            radius=10,
            color="red",
            fill=True,
            fill_opacity=0.7,
            tooltip=f"{row['country']}: {row['pm25']} µg/m³"
        ).add_to(m)

    st_data = st_folium(m, width=1200, height=650)
