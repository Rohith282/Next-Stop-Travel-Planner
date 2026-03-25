import ollama

def generate_ai_itinerary(destination, origin, days, budget, people, places):

    place_names = [p["name"] for p in places[:10]]

    prompt = f"""
You are an expert AI travel planner.

Trip Details:
Origin city: {origin}
Destination: {destination}
Trip duration: {days} days
Budget: ₹{budget}
Number of people: {people}

Tourist places available:
{place_names}

Create a {days}-day itinerary with morning and evening plans.
Also suggest transport and give a final trip summary.
"""

    response = ollama.chat(
        model="phi",
        messages=[{"role": "user", "content": prompt}]
    )

    return response["message"]["content"]