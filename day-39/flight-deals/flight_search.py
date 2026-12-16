# TODO 1: Give the FlightSearch class an __init__ that loads your .env and stores your SerpAPI key in self._api_key.
#   Nudge: same load_dotenv() as data_manager.py, then read SERPAPI_API_KEY with os.environ.
# TODO 2: Write check_flights(self, origin_city_code, destination_city_code, from_time, to_time) that GETs https://serpapi.com/search with the lesson's parameters and returns the JSON.
#   Nudge: build the parameters as a dictionary and pass it with params=, and turn each date into a "YYYY-MM-DD" string with strftime.
# TODO 3: Before returning, print an error message if the request didn't succeed.
#   Nudge: a successful request has response.status_code == 200, and response.text shows what went wrong.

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

    def check_flights(self, origin_city_code, destination_city_code, from_time, to_time):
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
        }
        response = requests.get(url="https://serpapi.com/search", params=query)
        if response.status_code != 200:
            print(response.text)
        data = response.json()
        return data
