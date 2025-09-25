import requests
import logging

def fetch_covid_data(url):
    try:
        response = requests.get(url=url)
        response.raise_for_status()
        return response.json()
    except requests.RequestException as e:
        logging.error(f"API request error: {e}")
        return []
    
def fetch_historical_data(base_url, country= "all", lastdays= 30):
    try:
        url= f"{base_url}/historical/{country}?lastdays= {lastdays}"
        response = requests.get(url)
        response.raise_for_status()
        return response.json()
    except requests.RequestException as e:
        logging.error(f"response error {e}")
        return []
    
    
    