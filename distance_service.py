import requests
import os
from dotenv import load_dotenv

load_dotenv()

GEOAPIFY_KEY = os.getenv("GEOAPIFY_KEY")


def get_distance(start, destination):

    if not GEOAPIFY_KEY:
        return 0

    try:
        # convert city → coordinates
        start_url = f"https://api.geoapify.com/v1/geocode/search?text={start}&apiKey={GEOAPIFY_KEY}"
        dest_url = f"https://api.geoapify.com/v1/geocode/search?text={destination}&apiKey={GEOAPIFY_KEY}"

        start_res = requests.get(start_url).json()
        dest_res = requests.get(dest_url).json()

        start_coord = start_res["features"][0]["geometry"]["coordinates"]
        dest_coord = dest_res["features"][0]["geometry"]["coordinates"]

        # routing API
        route_url = f"https://api.geoapify.com/v1/routing?waypoints={start_coord[1]},{start_coord[0]}|{dest_coord[1]},{dest_coord[0]}&mode=drive&apiKey={GEOAPIFY_KEY}"

        route_res = requests.get(route_url).json()

        distance_m = route_res["features"][0]["properties"]["distance"]

        return round(distance_m / 1000, 2)

    except:
        return 0