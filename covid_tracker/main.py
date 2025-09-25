import os
import logging

from api_client import fetch_covid_data, fetch_historical_data
from config_loader import ConfigLoader, setup_logging
from data_parser import parse_covid_data
from file_writer import write_csv,write_excel, write_json
from aggregator import calculate_growth_rate, aggregate_by_continent
from reporter import top_countries_by_cases

def main():
    config_loader = ConfigLoader()
    config = config_loader.config

    # Setup logging
    setup_logging(config)
    logging.info("Starting COVID-19 Data Pipeline")

    base_url =config_loader.get("api", key= "base_url")
    current_endpoint = config_loader.get("api", key= "current_data_endpoint")
    raw_data = fetch_covid_data(f"{base_url}/{current_endpoint}")

    if not raw_data:
        logging.error("No data fetched. Exiting pipeline")
        return
    
    #save raw data
    data_folder = config_loader.get("paths", "data_folder")
    raw_folder = config_loader.get("paths", "raw_folder")
    raw_folder_path = os.path.join(data_folder, raw_folder)
    os.makedirs(raw_folder_path, exist_ok=True)
    raw_file_path = os.path.join(raw_folder_path, f"covid_snapshot.json")
    write_json(raw_data, raw_file_path)
    logging.info(f"Raw data snapshot saved: {raw_file_path}")

    # Parse data
    parsed_data = parse_covid_data(raw_data)
    logging.info(f"Parsed {len(parsed_data)} country records")

    # Calculate growth rate if enabled
    if config_loader.get("settings", "growth_rate"):
        parsed_data = calculate_growth_rate(parsed_data)
        logging.info("Growth rate calculated for all countries")

    # Aggregate by continent if enabled
    if config_loader.get("settings", "continents", True):
        continent_data = aggregate_by_continent(parsed_data)
        logging.info(f"Aggregated data by continent: {continent_data.keys()}")

    # Save processed data
    processed_folder = os.path.join(config_loader.get("paths", "data_folder"), config_loader.get("paths", "processed_folder"))
    os.makedirs(processed_folder, exist_ok=True)
    write_csv(parsed_data, os.path.join(processed_folder, config_loader.get("paths", "csv_file")))
    write_json(parsed_data, os.path.join(processed_folder, config_loader.get("paths", "json_file")))
    write_excel(parsed_data, os.path.join(processed_folder, config_loader.get("paths", "excel_file")))
    logging.info("Processed data saved in CSV, JSON, Excel formats")

    # Reporting: top N countries
    top_n = config_loader.get("settings", "top_n_countries", 5)
    top_countries = top_countries_by_cases(parsed_data, top_n=top_n)
    print(f"Top {top_n} countries by cases:")
    for country in top_countries:
        print(f"{country['country']}: {country['cases']} cases")
    logging.info(f"Top {top_n} countries report generated")


if __name__ == "__main__":
    main()