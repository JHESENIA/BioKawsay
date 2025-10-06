# backend/ingest/satellite.py
import xarray as xr

def read_pm25_gwr(path: str):
    """
    Lee un archivo NetCDF con PM2.5 estimado por GWR.
    Espera la variable 'GWRPM25'.
    """
    ds = xr.open_dataset(path)

    var = "GWRPM25"
    if var not in ds:
        raise KeyError(f"Variable esperada {var} no encontrada. Variables disponibles: {list(ds.data_vars)}")

    da = ds[var]

    # Opcional: reducir dimensiones (ejemplo: tomar promedio global)
    da_mean = da.mean(dim=list(da.dims), skipna=True)

    return {
        "dataset": ds,
        "pm25_field": da,
        "global_mean": float(da_mean.values)
    }
