import ollama

def suggest_hotels(destination, budget):

    prompt = f"""
You are a travel assistant.

Suggest 5 hotels in {destination} based on a {budget} budget.

For each hotel include:
- Hotel name
- Price range
- Why it is good
- Nearby attractions

Format:

Hotel 1
Name:
Price:
Why stay:
Nearby attractions:

Hotel 2
Name:
Price:
Why stay:
Nearby attractions:
"""

    try:
        response = ollama.chat(
            model="phi",   # better model than tinyllama for text quality
            messages=[
                {"role": "user", "content": prompt}
            ]
        )

        if "message" in response:
            return response["message"]["content"]
        else:
            return "No hotel suggestions generated."

    except Exception as e:
        return f"Hotel suggestion error: {str(e)}"