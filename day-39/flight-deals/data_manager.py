# TODO 1: Inside the DataManager class, write a method that GETs your Sheety "prices" endpoint and prints response.json().
#   Nudge: it's the same requests.get() + .json() you used on Day 38, just a GET instead of a POST.
# TODO 2: Make get_destination_data hand back just the list inside "prices", and store it in a variable called sheet_data in main.py.
# TODO 3: In data_manager.py, load the .env file and read SHEETY_USERNAME and SHEETY_PASSWORD into two variables.
#   Nudge: import load_dotenv from dotenv and call it before you read anything, then use os.environ.get() just like Day 38.
#   Nudge: a method sends something back to whoever called it with return.
# TODO 4: Send your username and password along with the GET so Sheety unlocks the sheet.
#   Nudge: import HTTPBasicAuth from requests.auth, then pass auth=HTTPBasicAuth(username, password) into requests.get().
# TODO 5: Add a method update_lowest_price(self, row_id, new_price) that sends the new price to that row in your sheet.
#   Nudge: Sheety updates a row with requests.put to your endpoint + "/" + the row's id, using the same auth as your GET.

# ==================== Imports ====================

import os
import requests
from dotenv import load_dotenv
from requests.auth import HTTPBasicAuth

# ==================== Load the Secrets ====================

load_dotenv()

SHEETY_USERNAME = os.environ.get("SHEETY_USERNAME")
SHEETY_PASSWORD = os.environ.get("SHEETY_PASSWORD")

SHEETY_PRICES_ENDPOINT = "https://api.sheety.co/YOUR_SHEETY_ID/flightDeals/prices"

# ==================== DataManager Class ====================

class DataManager:
    #This class is responsible for talking to the Google Sheet.
    def get_destination_data(self):
        response = requests.get(url=SHEETY_PRICES_ENDPOINT, auth=HTTPBasicAuth(SHEETY_USERNAME, SHEETY_PASSWORD))
        data = response.json()
        return data["prices"]

# ==================== Update the Lowest Price ====================

    def update_lowest_price(self, row_id, new_price):
        url = SHEETY_PRICES_ENDPOINT + "/" + str(row_id)
        new_data = {
            "price": {
                "lowestPrice": new_price
            }
        }        
        response = requests.put(url=url, json=new_data, auth=HTTPBasicAuth(SHEETY_USERNAME, SHEETY_PASSWORD))
        print(response.text)