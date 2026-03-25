import requests

def get_place_image(place_name):

    try:

        url = f"https://en.wikipedia.org/api/rest_v1/page/summary/{place_name}"

        response = requests.get(url)

        data = response.json()

        if "thumbnail" in data:
            return data["thumbnail"]["source"]

    except:
        pass

    return "https://via.placeholder.com/400x300?text=No+Image"