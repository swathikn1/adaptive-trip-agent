def weather_checker(place: str):
    weather_data={
        "Ooty":"Cool(12-17°C), misty and pleasant",
        "Coorg":"Cool(15-20°C), humid and green",
        "Munnar":"Cool(10-15°C), misty and green",
        "Jaipur":"Hot(25-35°C), sunny and humid",
        "Goa":"Hot (25-30°C), sunny and humid",
        "Chennai":"Hot (25-30°C), sunny and humid",
        "Mumbai":"Hot (25-30°C), sunny and humid",
        "Darjeeling":"Cool(10-15°C), misty and green"
    }
    return weather_data.get(place, "Weather data not available")