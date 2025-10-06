# models/train_rf.py
import pandas as pd
from sklearn.ensemble import RandomForestRegressor
import joblib


# cargar CSV de ejemplo (preprocesado)
df = pd.read_csv('data/openaq_sample.csv')
# supongamos df con LAT, LON, TEMP, WIND, PM25
features = ['latitude','longitude','temp','wind']
X = df[features].fillna(0)
y = df['value']


model = RandomForestRegressor(n_estimators=100, random_state=42)
model.fit(X,y)
joblib.dump(model, 'models/rf_pm25.pkl')