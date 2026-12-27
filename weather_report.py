
import requests

def get_weather(city):
    try:
        geo_url = "https://geocoding-api.open-meteo.com/v1/search"

        geo_response = requests.get(
            geo_url,
            params={"name": city, "count": 1},
            timeout=10
        )
        geo_response.raise_for_status()

        places = geo_response.json().get("results", [])

        if not places:
            print("City not found!")
            return

        place = places[0]
        latitude = place["latitude"]
        longitude = place["longitude"]

        weather_url = "https://api.open-meteo.com/v1/forecast"

        response = requests.get(
            weather_url,
            params={
                "latitude": latitude,
                "longitude": longitude,
                "daily": "temperature_2m_max,temperature_2m_min,precipitation_probability_max,wind_speed_10m_max",
                "timezone": "auto"
            },
            timeout=10
        )
        response.raise_for_status()

        data = response.json()["daily"]

        print("\n===== WEATHER REPORT =====")
        print("City:", place["name"])
        print("Country:", place.get("country", "Unknown"))
        print("Maximum Temperature:", data["temperature_2m_max"][0], "°C")
        print("Minimum Temperature:", data["temperature_2m_min"][0], "°C")
        print("Chance of Rain:", data["precipitation_probability_max"][0], "%")
        print("Wind Speed:", data["wind_speed_10m_max"][0], "km/h")
        print("==========================")

    except requests.exceptions.Timeout:
        print("Request timed out. Try again.")
    except requests.exceptions.ConnectionError:
        print("No internet connection.")
    except requests.exceptions.RequestException as error:
        print("API Error:", error)
    except (KeyError, IndexError, TypeError):
        print("Unable to process weather data.")

city = input("Enter city name: ")
get_weather(city)
