def city_info(place: str):
    city_data={
        "Ooty":{
            "distance": 265,
            "travel_time":"6-7 hours",
            "crowd":"Moderate",
        },
        "Coorg":{
            "distance":250,
            "travel_time":"5-6 hours",
            "crowd":"Low",
        },
        "Munnar":{
            "distance": 200,
            "travel_time":"4-5 hours",
            "crowd":"Low",
        },
        "Jaipur":{
            "distance":2000,
            "travel_time":"12-13 hours",
            "crowd":"High",
        },
        "Goa":{
            "distance":1500,
            "travel_time":"10-11 hours",
            "crowd":"High",
        },
        "Chennai":{
            "distance":250,
            "travel_time":"5-6 hours",
            "crowd":"Low",
        },
        "Mumbai":{
            "distance":900,
            "travel_time":"15-17 hours",
            "crowd":"High",
        },
        "Darjeeling":{
            "distance": 2000,
            "travel_time":"30-32 hours",
            "crowd":"Moderate",
    }
}
    return city_data.get(place, {})

