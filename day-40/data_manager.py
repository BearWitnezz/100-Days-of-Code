# TODO 1: Add SHEETY_USERS_ENDPOINT to your .env.
#   Nudge: same URL as your prices one, but ending in /users instead of /prices.
# TODO 2: Give DataManager an __init__ that loads all 4 Sheety values (username, password, both endpoints) onto self, then make your 2 methods use the self versions.
#   Nudge: same pattern as self._api_key in FlightSearch.
# TODO 3: Add get_customer_emails(self) that GETs your users endpoint and returns the list of rows.
#   Nudge: it's your get_destination_data, but with "users" where "prices" was.
# TODO 4: In main.py, call get_customer_emails and build a plain list of just the email addresses.
#   Nudge: loop over the rows, and use .append() with the column name from the start of this step.

# ==================== Imports ====================

import os
import requests
from dotenv import load_dotenv
from requests.auth import HTTPBasicAuth

# ==================== Load the Secrets ====================

load_dotenv()

# ==================== DataManager Class ====================

class DataManager:
    #This class is responsible for talking to the Google Sheet.
    def __init__(self):
        self._user = os.environ.get("SHEETY_USERNAME")
        self._password = os.environ.get("SHEETY_PASSWORD")
        self._prices_endpoint = os.environ.get("SHEETY_PRICES_ENDPOINT")
        self._users_endpoint = os.environ.get("SHEETY_USERS_ENDPOINT")

    def get_destination_data(self):
        response = requests.get(url=self._prices_endpoint, auth=HTTPBasicAuth(self._user, self._password))
        data = response.json()
        return data["prices"]

# ==================== Update the Lowest Price ====================

    def update_lowest_price(self, row_id, new_price):
        url = self._prices_endpoint + "/" + str(row_id)
        new_data = {
            "price": {
                "lowestPrice": new_price
            }
        }        
        response = requests.put(url=url, json=new_data, auth=HTTPBasicAuth(self._user, self._password))
        print(response.text)

# ==================== Get Customer Emails ====================

    def get_customer_emails(self):
            response = requests.get(url=self._users_endpoint, auth=HTTPBasicAuth(self._user, self._password))
            data = response.json()
            return data["users"]    