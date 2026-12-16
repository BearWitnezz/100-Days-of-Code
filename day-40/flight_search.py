# TODO 1: Give check_flights a 5th parameter, is_direct, that defaults to True.
#   Nudge: a default goes right in the def line, like is_direct=True.
# TODO 2: Add a "stops" setting to your query dict that depends on is_direct.
#   Nudge: in SerpAPI, "1" means nonstop only and "0" means any number of stops. An if/else before the dict can pick which one.

# ==================== Imports ====================

import os
from dotenv import load_dotenv
import requests

# ==================== FlightSearch Class ====================

class FlightSearch:
    #This class is responsible for talking to the Flight Search API.
    def __init__(self):
        load_dotenv()
        self._api_key = os.environ.get("SERPAPI_API_KEY")

# ==================== Check for Flights ====================

    def check_flights(self, origin_city_code, destination_city_code, from_time, to_time, is_direct=True):
        if is_direct:
            stops = "1"
        else:
            stops = "0"
        query = {
            "engine": "google_flights",
            "departure_id": origin_city_code,
            "arrival_id": destination_city_code,
            "outbound_date": from_time.strftime("%Y-%m-%d"),
            "return_date": to_time.strftime("%Y-%m-%d"),
            "type": "1",
            "adults": "1",
            "currency": "GBP",
            "api_key": self._api_key,
            "stops": stops,
        }
        response = requests.get(url="https://serpapi.com/search", params=query)
        if response.status_code != 200:
            print(response.text)
        data = response.json()
        return data
