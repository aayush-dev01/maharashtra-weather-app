import requests
from config import OPENWEATHER_API_KEY, API_TIMEOUT


def fetch_weather(city):
    url = "https://api.openweathermap.org/data/2.5/weather"

    params = {
        "q": f"{city},IN",
        "appid": OPENWEATHER_API_KEY,
        "units": "metric"
    }

    try:
        response = requests.get(url, params=params, timeout=API_TIMEOUT)

        if response.status_code != 200:
            print("Weather API error:", response.text)
            return None

        data = response.json()

        return {
            "temp": data["main"]["temp"],
            "feels": data["main"]["feels_like"],
            "desc": data["weather"][0]["description"].title()
        }

    except Exception as e:
        print("Request failed:", e)
        return None
