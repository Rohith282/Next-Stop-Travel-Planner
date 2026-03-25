import requests
import os

GEOAPIFY_KEY = os.getenv("GEOAPIFY_KEY")

def get_restaurants(city):

    url = f"https://api.geoapify.com/v2/places?categories=catering.restaurant&filter=place:{city}&limit=5&apiKey={GEOAPIFY_KEY}"

    res = requests.get(url)
    data = res.json()

    restaurants = []

    for r in data.get("features", []):
        restaurants.append(r["properties"].get("name", "Restaurant"))

    return restaurants