def budget_checker(city: str):
    budget_data = {
        "Ooty": 5000,
        "Coorg": 6000,
        "Munnar": 9000,
        "Jaipur": 20000,
        "Goa": 8000,
        "Chennai": 15000,
        "Mumbai": 20000,
        "Darjeeling": 15000
    }
    return budget_data.get(city, 0)