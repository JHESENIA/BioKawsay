import os
import streamlit as st
import pandas as pd
import geopandas as gpd
import folium
from streamlit_folium import st_folium
import numpy as np
import matplotlib.pyplot as plt
import os
from pathlib import Path
import base64
import streamlit as st
from pages import Dashboard, Mapa_Global, Predicciones

# ================================
# CONFIGURACIÓN DE LA APP
# ================================
st.set_page_config(page_title="🌱 BioCloud 5.4", layout="wide")

# ================================
# CARGAR CSS
# ================================
current_dir = Path(__file__).parent
css_file = current_dir / "assets" / "styles.css"
if css_file.exists():
    with open(css_file, "r", encoding="utf-8") as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

# ================================
# CARGAR LOGO
# ================================
ANCHO_IMG = "100%"
ALTO_IMG = "500px"
logo_path = current_dir / "assets" / "logo_BioKawsay.png"

def img_to_base64(img_path):
    with open(img_path, "rb") as f:
        return base64.b64encode(f.read()).decode()

if logo_path.exists():
    logo_base64 = img_to_base64(logo_path)
    st.markdown(f"""
    <div style="text-align:center; width:100%; margin-top:20px; margin-bottom:20px;">
        <h1 style="font-size:48px; margin:0; line-height:1.2;">
            🌱 BioCloud — Plataforma de Calidad del Aire
        </h1>
        <img src="data:image/png;base64,{logo_base64}" style="display:block; width:{ANCHO_IMG}; height:{ALTO_IMG}; margin:20px auto;">
        <p style="font-size:24px; color: gray; margin:0;">
            Visualizador Global y Local de Calidad del Aire | Optimizado con buscador y leyenda
        </p>
    </div>
    """, unsafe_allow_html=True)
else:
    st.warning(f"⚠️ No se encontró el logo: {logo_path}")

# ================================
# NAVEGACIÓN ENTRE PÁGINAS
# ================================
if "page" not in st.session_state:
    st.session_state.page = "main"

def show_main():
    st.title("🌱 BioCloud — Página Principal")
    st.markdown("Bienvenido a la plataforma de calidad del aire.")

    col1, col2, col3 = st.columns(3)
    with col1:
        if st.button("📊 Dashboard"):
            st.session_state.page = "dashboard"
    with col2:
        if st.button("🌍 Mapa Global"):
            st.session_state.page = "mapa"
    with col3:
        if st.button("🔮 Predicciones"):
            st.session_state.page = "predicciones"

# Mostrar la página según el estado
if st.session_state.page == "main":
    show_main()
elif st.session_state.page == "dashboard":
    Dashboard.main()
elif st.session_state.page == "mapa":
    Mapa_Global.main()
elif st.session_state.page == "predicciones":
    Predicciones.main()



# ================================
# CARGA DE DATOS (simulados)
# ================================
df_country = pd.DataFrame({
    "ADM0_A3": ["PER", "BRA", "USA", "CHN", "IND", "ESP", "FRA", "RUS"],
    "Nombre": ["Perú", "Brasil", "Estados Unidos", "China", "India", "España", "Francia", "Rusia"],
    "Contaminacion": [35, 50, 42, 90, 85, 20, 25, 60]
})

df_points = pd.DataFrame({
    "Ciudad": ["Lima", "São Paulo", "New York", "Beijing", "Delhi", "Madrid", "Paris", "Moscú"],
    "Latitud": [-12.0464, -23.5505, 40.7128, 39.9042, 28.7041, 40.4168, 48.8566, 55.7558],
    "Longitud": [-77.0428, -46.6333, -74.0060, 116.4074, 77.1025, -3.7038, 2.3522, 37.6173],
    "Contaminacion": [40, 55, 38, 95, 88, 22, 28, 62],
    "Pais": ["PER", "BRA", "USA", "CHN", "IND", "ESP", "FRA", "RUS"]
})

# ================================

# BUSCADOR EN SIDEBAR
# ================================
st.sidebar.header("🔎 Buscador avanzado")

opciones = sorted(list(df_country["Nombre"].unique()) + list(df_points["Ciudad"].unique()))
seleccion = st.sidebar.selectbox("Selecciona país o ciudad:", ["Todos"] + opciones)

# Crear mapa según selección
if seleccion != "Todos":
    if seleccion in df_country["Nombre"].values:
        df_country = df_country[df_country["Nombre"] == seleccion]
        df_points = df_points[df_points["Pais"].isin(df_country["ADM0_A3"])]
        centro = df_points[["Latitud", "Longitud"]].mean().values.tolist()
        m = folium.Map(location=centro, zoom_start=4, tiles="cartodbpositron")
    elif seleccion in df_points["Ciudad"].values:
        df_points = df_points[df_points["Ciudad"] == seleccion]
        df_country = df_country[df_country["ADM0_A3"].isin(df_points["Pais"])].copy()
        centro = df_points[["Latitud", "Longitud"]].values[0].tolist()
        m = folium.Map(location=centro, zoom_start=7, tiles="cartodbpositron")
else:
    m = folium.Map(location=[20, 0], zoom_start=2, tiles="cartodbpositron")

# ================================
# CREAR MAPA CON DATOS SIMULADOS
# ================================
if seleccion != "Todos":
    if seleccion in df_country["Nombre"].values:
        df_country_filtro = df_country[df_country["Nombre"] == seleccion]
        df_points_filtro = df_points[df_points["Pais"].isin(df_country_filtro["ADM0_A3"])]
        centro = df_points_filtro[["Latitud", "Longitud"]].mean().values.tolist()
        m = folium.Map(location=centro, zoom_start=4, tiles="cartodbpositron")
    elif seleccion in df_points["Ciudad"].values:
        df_points_filtro = df_points[df_points["Ciudad"] == seleccion]
        df_country_filtro = df_country[df_country["ADM0_A3"].isin(df_points_filtro["Pais"])].copy()
        centro = df_points_filtro[["Latitud", "Longitud"]].values[0].tolist()
        m = folium.Map(location=centro, zoom_start=7, tiles="cartodbpositron")
else:
    df_points_filtro = df_points.copy()
    df_country_filtro = df_country.copy()
    m = folium.Map(location=[20, 0], zoom_start=2, tiles="cartodbpositron")

# ================================
# MARCADORES DE CIUDADES
# ================================
for _, row in df_points_filtro.iterrows():
    folium.CircleMarker(
        location=[row["Latitud"], row["Longitud"]],
        radius=6,
        color="red",
        fill=True,
        fill_color="red",
        fill_opacity=0.7,
        tooltip=f"{row['Ciudad']} ({row['Contaminacion']} µg/m³)"
    ).add_to(m)

# ================================
# LEYENDA PERSONALIZADA
# ================================
legend_html = """
<div style="
position: fixed; 
bottom: 50px; left: 50px; width: 220px; 
z-index:9999; font-size:14px;
background-color:white;
color: black;
border:2px solid grey;
padding: 10px;">
<b>🌍 Leyenda PM2.5</b><br>
<span style="color:#ffffb2;">■</span> Bajo (0-20)<br>
<span style="color:#fecc5c;">■</span> Moderado (21-40)<br>
<span style="color:#fd8d3c;">■</span> Alto (41-60)<br>
<span style="color:#f03b20;">■</span> Muy Alto (61-80)<br>
<span style="color:#bd0026;">■</span> Crítico (>80)<br>
</div>
"""
m.get_root().html.add_child(folium.Element(legend_html))

# ================================
# MOSTRAR EN STREAMLIT
# ================================
st_folium(m, width=1200, height=650)


# ================================
# TABLA DE RESULTADOS FILTRADOS
# ================================
st.write("### 📊 Datos filtrados")
if not df_points.empty:
    st.dataframe(df_points[["Ciudad", "Pais", "Contaminacion"]])
else:
    st.info("No se encontraron resultados para tu búsqueda.")

# ================================
# PREDICCIÓN SIMPLE (curva con polinomio)
# ================================
import numpy as np
import matplotlib.pyplot as plt

st.write("### 🔮 Predicción simulada de contaminación futura")

if not df_country.empty:
    # Simular historial (2015-2024)
    años_hist = np.arange(2015, 2025)
    valores_hist = df_country["Contaminacion"].mean() + np.random.randn(10) * 5  # fluctuaciones

    # Ajustar un polinomio de grado 2 (curva)
    coef = np.polyfit(años_hist, valores_hist, 2)
    polinomio = np.poly1d(coef)

    # Predicción 2025-2030
    años_futuro = np.arange(2025, 2031)
    predicciones = polinomio(años_futuro)

    # Graficar
    fig, ax = plt.subplots(figsize=(8, 4))
    ax.plot(años_hist, valores_hist, "bo-", label="Histórico")
    ax.plot(años_futuro, predicciones, "r--", label="Predicción")
    ax.set_title("Tendencia de contaminación (PM2.5)")
    ax.set_xlabel("Año")
    ax.set_ylabel("Nivel de contaminación (µg/m³)")
    ax.legend()
    st.pyplot(fig)
else:
    st.info("⚠️ No hay suficientes datos para generar predicciones.")

# ================================
# PREDICCIÓN POR CIUDAD O PAÍS
# ================================
st.sidebar.subheader("📈 Predicción personalizada")
opcion_pred = st.sidebar.selectbox("Selecciona ciudad o país para predecir:", ["Promedio Global"] + list(df_points["Ciudad"].unique()) + list(df_country["Nombre"].unique()))

st.write("### 🔮 Predicción personalizada")

if opcion_pred == "Promedio Global":
    base_valor = df_country["Contaminacion"].mean()
elif opcion_pred in df_points["Ciudad"].values:
    base_valor = df_points.loc[df_points["Ciudad"] == opcion_pred, "Contaminacion"].values[0]
elif opcion_pred in df_country["Nombre"].values:
    base_valor = df_country.loc[df_country["Nombre"] == opcion_pred, "Contaminacion"].values[0]
else:
    base_valor = df_country["Contaminacion"].mean()

# Simular historial (2015-2024) con ruido
años_hist2 = np.arange(2015, 2025)
valores_hist2 = base_valor + np.random.randn(10) * 5

# Ajustar polinomio grado 2
coef2 = np.polyfit(años_hist2, valores_hist2, 2)
polinomio2 = np.poly1d(coef2)

# Predicciones 2025-2030
años_futuro2 = np.arange(2025, 2031)
predicciones2 = polinomio2(años_futuro2)

# Graficar
fig2, ax2 = plt.subplots(figsize=(8, 4))
ax2.plot(años_hist2, valores_hist2, "bo-", label="Histórico")
ax2.plot(años_futuro2, predicciones2, "r--", label="Predicción")
ax2.set_title(f"Tendencia de contaminación - {opcion_pred}")
ax2.set_xlabel("Año")
ax2.set_ylabel("Nivel de contaminación (µg/m³)")
ax2.legend()
st.pyplot(fig2)
