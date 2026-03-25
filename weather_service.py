import requests
from config import OPENWEATHER_KEY

def get_weather(city):

    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={OPENWEATHER_KEY}&units=metric"

    response = requests.get(url).json()

    if response.get("main"):
        return {
            "temp": response["main"]["temp"],
            "humidity": response["main"]["humidity"],
            "description": response["weather"][0]["description"]
        }

    return None