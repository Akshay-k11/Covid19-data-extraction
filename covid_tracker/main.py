import os
import logging

from api_client import fetch_covid_data, fetch_historical_data
from config_loader import ConfigLoader, setup_logging
from data_parser import parse_covid_data
from file_writer import write_csv,write_excel, write_json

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

    parsed_covid_data = parse_covid_data(raw_data=raw_data)
    





if __name__ == "__main__":
    main()