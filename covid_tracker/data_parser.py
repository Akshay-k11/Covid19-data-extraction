def parse_covid_data(raw_data):
    """Extract relevant fields from raw JSON API data."""
    parsed = []
    for country in raw_data:
        parsed.append({
            "country": country.get("country"),
            "continent": country.get("continent", "Unknown"),
            "cases": country.get("cases"),
            "todayCases": country.get("todayCases"),
            "deaths": country.get("deaths"),
            "recovered": country.get("recovered")
        })
    return parsed
