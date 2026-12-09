import requests


OPEN_METEO_URL = "https://api.open-meteo.com/v1/forecast"


def fetch_hourly_forecast(latitude, longitude):
    """Download seven days of the hourly values used by the app."""
    params = {
        "latitude": latitude,
        "longitude": longitude,
        "hourly": "temperature_2m,precipitation_probability,wind_speed_10m,wind_gusts_10m",
        "temperature_unit": "fahrenheit",
        "wind_speed_unit": "mph",
        "timezone": "auto",
        "forecast_days": 7,
    }
    response = requests.get(OPEN_METEO_URL, params=params, timeout=15)
    response.raise_for_status()
    data = response.json()
    hourly = data.get("hourly")
    if not isinstance(hourly, dict):
        raise ValueError("Open-Meteo did not return hourly forecast data.")

    time_values = hourly.get("time")
    required_keys = (
        "temperature_2m",
        "precipitation_probability",
        "wind_speed_10m",
        "wind_gusts_10m",
    )
    if not isinstance(time_values, list):
        raise ValueError("Open-Meteo did not return forecast timestamps.")
    if any(not isinstance(hourly.get(key), list) for key in required_keys):
        raise ValueError("Open-Meteo did not return all required hourly values.")

    length = len(time_values)
    if any(len(hourly[key]) != length for key in required_keys):
        raise ValueError("Open-Meteo returned inconsistent hourly data lengths.")

    rows = []
    for index, timestamp in enumerate(time_values):
        rows.append({
            "time": timestamp,
            "temperature": hourly["temperature_2m"][index],
            "precipitation_probability": hourly["precipitation_probability"][index],
            "wind_speed": hourly["wind_speed_10m"][index],
            "wind_gust": hourly["wind_gusts_10m"][index],
        })
    return rows, data.get("timezone", "local jobsite time")
