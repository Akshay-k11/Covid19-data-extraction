from collections import defaultdict

def calculate_growth_rate(data):
    for country in data:
        previous = max(country["cases"] - country["todayCases"], 1)
        country["growth_rate"] = round((country["todayCases"] / previous) * 100, 2)
    return data

def aggregate_by_continent(data):
    continent_data = defaultdict(lambda: {"cases": 0, "deaths": 0, "recovered": 0})

    for country in data:
        continent = country.get("continent", "Unknown")
        continent_data[continent]["cases"] += country["cases"]
        continent_data[continent]["deaths"] += country["deaths"]
        continent_data[continent]["recovered"] += country["recovered"]

    return continent_data