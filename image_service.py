import requests
from config import PEXELS_API_KEY

def get_place_image(place_name):
    url = "https://api.pexels.com/v1/search"

    headers = {
        "Authorization": PEXELS_API_KEY
    }

    params = {
        "query": place_name,
        "per_page": 1
    }

    try:
        response = requests.get(url, headers=headers, params=params)
        data = response.json()

        if data.get("photos"):
            return data["photos"][0]["src"]["medium"]

        return "https://via.placeholder.com/400x300?text=No+Image"

    except:
        return "https://via.placeholder.com/400x300?text=No+Image"