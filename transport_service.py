# services/transport_service.py

def suggest_transport(distance, budget):

    """
    Suggest transport based on distance and budget
    """

    # Short distance
    if distance < 300:
        return "Train"

    # Medium distance
    elif distance < 800:

        if budget >= 8000:
            return "Flight"
        else:
            return "Train"

    # Long distance
    else:

        if budget >= 10000:
            return "Flight"
        else:
            return "Train"