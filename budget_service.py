# services/budget_service.py

def check_trip_feasibility(user_budget, distance, days, people):

    """
    Estimate trip cost using distance, days, and number of people
    """

    # ----------------------------
    # Transport cost (Train approx ₹1.2 per km per person)
    # ----------------------------
    transport_cost = distance * 1.2 * people

    # ----------------------------
    # Hotel cost (per room per night)
    # assume 2 people per room
    # ----------------------------
    room_cost_per_night = 1500
    rooms = (people + 1) // 2

    hotel_cost = room_cost_per_night * days * rooms

    # ----------------------------
    # Food cost per person per day
    # ----------------------------
    food_per_person = 500

    food_cost = food_per_person * days * people

    # ----------------------------
    # Total cost
    # ----------------------------
    total_cost = transport_cost + hotel_cost + food_cost

    total_cost = round(total_cost)

    # ----------------------------
    # Budget check
    # ----------------------------
    if user_budget >= total_cost:

        return f"POSSIBLE (Estimated cost: ₹{total_cost})"

    else:

        return f"NOT POSSIBLE. Minimum budget required: ₹{total_cost}"
