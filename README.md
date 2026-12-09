# jobsite_weather_desktop

SiteCast is a construction weather planning desktop application built with Python and Tkinter.

## Requirements

- Python 3.10 or newer
- Internet access for Open-Meteo forecast data and map tiles

## Install

From the project folder:

```bash
python -m pip install -r requirements.txt
```

## Launch

```bash
python app.py
```

If `python` is not available on macOS or another system, use:

```bash
python3 app.py
```

The app opens over Provo, Utah. Click the map to select a jobsite. The app downloads a seven-day hourly forecast and displays Go, Caution, and No-go planning ratings for crane lifts, concrete pours, and roofing.

The ratings default to working hours of 7 AM to 5 PM. Use the crew working-hours fields and Apply Working Hours button to recalculate all seven calendar days without downloading the forecast again. Concrete curing is displayed separately, with unavailable coverage for the final forecast day.

The ratings are planning guidance, not safety authorization.

## Validation

Run the core rating tests:

```bash
python -m unittest test_ratings.py
```
