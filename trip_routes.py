from flask import Blueprint, request, render_template, session
from datetime import datetime

from services.itinerary_service import generate_itinerary
from services.places_service import get_places
from services.distance_service import get_distance
from services.transport_service import suggest_transport
from services.budget_service import check_trip_feasibility
from services.ollama_service import generate_ai_itinerary
from services.hotel_ai_service import suggest_hotels
from services.weather_service import get_weather

from database.mongodb import trips_collection


trip_bp = Blueprint("trip_bp", __name__)


# SAVE TRIP FUNCTION
def save_trip(destination, itinerary):

    if "user" in session:

        trips_collection.insert_one({
            "user": session["user"],
            "destination": destination,
            "itinerary": itinerary
        })


# PLAN TRIP ROUTE
@trip_bp.route("/plan_trip", methods=["POST"])
def plan_trip():

    data = request.get_json()

    start_place = data.get("start_place")
    destination = data.get("destination")
    budget = int(data.get("budget", 0))
    people = int(data.get("people", 1))
    interests = data.get("interests")

    start_date = data.get("start_date")
    end_date = data.get("end_date")

    # WEATHER
    weather = get_weather(destination)

    # CALCULATE DAYS
    days = 1
    if start_date and end_date:
        d1 = datetime.strptime(start_date, "%Y-%m-%d")
        d2 = datetime.strptime(end_date, "%Y-%m-%d")
        days = (d2 - d1).days + 1

    # GET TOURIST PLACES
    places = get_places(destination)

    # DISTANCE
    distance = get_distance(start_place, destination)

    # TRANSPORT
    transport = suggest_transport(distance, people)

    # BASIC ITINERARY
    itinerary, trip_type = generate_itinerary(places, days, budget)

    # AI ITINERARY
    ai_itinerary = generate_ai_itinerary(
        destination,
        start_place,
        days,
        budget,
        people,
        places
    )

    # BUDGET CHECK
    budget_result = check_trip_feasibility(budget, distance, days, people)

    # AI HOTEL SUGGESTIONS
    hotels = suggest_hotels(destination, budget)

    # SAVE TRIP HISTORY
    save_trip(destination, ai_itinerary)

    # SHOW RESULT PAGE
    return render_template(
        "result.html",
        start_place=start_place,
        destination=destination,
        distance=distance,
        transport=transport,
        days=days,
        places=places,
        itinerary=itinerary,
        ai_itinerary=ai_itinerary,
        hotels=hotels,
        trip_type=trip_type,
        budget_result=budget_result,
        weather=weather
    )