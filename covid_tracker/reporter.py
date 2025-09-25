def top_countries_by_cases(data, top_n=5):
    """Return top N countries by total cases."""
    return sorted(data, key=lambda x: x["cases"], reverse=True)[:top_n]
