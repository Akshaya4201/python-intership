# Weather Report from a Public API

## Objective
Fetch weather information for any city using the free Open-Meteo public API.

## Features
- Accepts a city name from the user.
- Finds city coordinates using Open-Meteo Geocoding API.
- Fetches today's weather forecast.
- Displays maximum and minimum temperature.
- Displays chance of rain and wind speed.
- Handles unknown cities, internet errors and timeouts.

## Requirements
Install the requests library:

```bash
pip install requests
```

## How to Run

```bash
python weather_report.py
```

## Sample Output

```text
Enter city name: Hyderabad

===== WEATHER REPORT =====
City: Hyderabad
Country: India
Maximum Temperature: 30.0 °C
Minimum Temperature: 20.0 °C
Chance of Rain: 10 %
Wind Speed: 15.0 km/h
==========================
```

*Note: Sample values are illustrative. Actual weather values will vary.*

## API Used
- https://geocoding-api.open-meteo.com/
- https://api.open-meteo.com/

## Error Handling
The program handles unknown cities, connection errors, request timeouts and invalid API responses.
