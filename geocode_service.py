import requests
GEOAPIFY_KEY = "759398e5432040d48b3cef46c7d29f5c"

def get_coordinates(place):

    url = f"https://nominatim.openstreetmap.org/search?q={place}&format=json&limit=1"

    headers = {
        "User-Agent": "AI Travel Planner"
    }

    try:
        res = requests.get(url, headers=headers).json()

        if not res:
            print("No coordinates found")
            return None

        lat = float(res[0]["lat"])
        lon = float(res[0]["lon"])

        print("Coordinates:", lat, lon)

        return lat, lon

    except Exception as e:
        print("Geocode error:", e)
        return None