import requests
import pandas as pd

def fetch_openaq(limit=1000):
    url = f"https://api.openaq.org/v2/measurements?limit={limit}"
    r = requests.get(url)
    data = r.json()["results"]
    df = pd.json_normalize(data)
    df.to_csv("data/openaq.csv", index=False, sep=";")
    return df
