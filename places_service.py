import requests
from config import GEOAPIFY_KEY
from services.wiki_image_service import get_place_image


# ----------------------------
# Get coordinates of destination
# ----------------------------
def get_coordinates(destination):

    url = "https://api.geoapify.com/v1/geocode/search"

    params = {
        "text": destination,
        "limit": 1,
        "apiKey": GEOAPIFY_KEY
    }

    response = requests.get(url, params=params)
    data = response.json()

    if data.get("features"):

        coords = data["features"][0]["geometry"]["coordinates"]

        lon = coords[0]
        lat = coords[1]

        print("Coordinates:", lat, lon)

        return lat, lon

    return None, None


# ----------------------------
# Get tourist places
# ----------------------------
def get_places(destination):

    lat, lon = get_coordinates(destination)

    if not lat:
        print("No coordinates found")
        return []

    url = "https://api.geoapify.com/v2/places"

    params = {
        "categories": "tourism.sights,tourism.attraction,leisure.park",
        "filter": f"circle:{lon},{lat},50000",
        "limit": 10,
        "apiKey": GEOAPIFY_KEY
    }

    print("Places URL:", url)

    response = requests.get(url, params=params)
    data = response.json()

    places = []

    for feature in data.get("features", []):

        props = feature["properties"]

        name = props.get("name")

        if not name:
            continue

        image = get_place_image(name)

        place = {
            "name": name,
            "address": props.get("formatted"),
            "lat": props.get("lat"),
            "lon": props.get("lon"),
            "image": image
        }

        places.append(place)

    print("Places Found:", len(places))

    return places