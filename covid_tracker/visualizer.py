import matplotlib.pyplot as plt
import os

def plot_top_countries(data, charts_folder, config_loader):
    """Generate a bar chart of top N countries by cases."""
    top_n = config_loader.get("settings", "top_n_countries", 5)
    top_countries = sorted(data, key=lambda x: x["cases"], reverse=True)[:top_n]

    countries = [c['country'] for c in top_countries]
    cases = [c['cases'] for c in top_countries]

    plt.figure(figsize=config_loader.get("visualization", "figsize", [12,6]))
    plt.bar(countries, cases, color=config_loader.get("visualization", "bar_color", "red"))
    plt.title(f"Top {top_n} Countries by COVID Cases")
    plt.ylabel("Cases")
    plt.xticks(rotation=config_loader.get("visualization", "rotation", 45))
    os.makedirs(charts_folder, exist_ok=True)
    plt.savefig(os.path.join(charts_folder, config_loader.get("paths", "top_countries_chart", "top_countries.png")))
    plt.close()

def plot_historical(country_name, historical_data, charts_folder, config_loader):
    """Generate a line plot of historical cases for a country."""
    timeline = historical_data.get("timeline", {})
    cases = timeline.get("cases", {})
    if not cases:
        return

    dates = list(cases.keys())
    values = list(cases.values())

    plt.figure(figsize=config_loader.get("visualization", "figsize", [12,6]))
    plt.plot(dates, values, marker='o', color=config_loader.get("visualization", "line_color", "blue"))
    plt.title(f"{country_name} COVID Cases - Last {len(dates)} Days")
    plt.xticks(rotation=config_loader.get("visualization", "rotation", 45))
    plt.ylabel("Cases")
    plt.tight_layout()
    os.makedirs(charts_folder, exist_ok=True)
    filename = config_loader.get("paths", "historical_chart_template", "{country}_trend.png").format(country=country_name)
    plt.savefig(os.path.join(charts_folder, filename))
    plt.close()
