# services/itinerary_service.py

def generate_itinerary(places, days, budget):

    """
    Smart itinerary based on
    - budget
    - number of days
    - available places
    """

    itinerary = {}

    # ------------------------
    # Decide trip type
    # ------------------------
    if budget < 5000:
        places_per_day = 1
        trip_type = "Budget Trip"

    elif budget < 12000:
        places_per_day = 2
        trip_type = "Standard Trip"

    else:
        places_per_day = 3
        trip_type = "Luxury Trip"


    # ------------------------
    # Limit places based on trip
    # ------------------------
    max_places = days * places_per_day
    selected_places = places[:max_places]


    index = 0

    for day in range(1, days + 1):

        day_places = []

        for _ in range(places_per_day):

            if index < len(selected_places):

                place = selected_places[index]["name"]
                day_places.append(place)

                index += 1

        itinerary[f"Day {day}"] = day_places


    return itinerary, trip_type
