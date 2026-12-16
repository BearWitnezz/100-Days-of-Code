#This file will need to use the DataManager,FlightSearch, FlightData, NotificationManager classes to achieve the program requirements.

# TODO 1: Print sheet_data again, but formatted so each city sits on its own lines.
#   Nudge: the lesson gives you the import line, from pprint import pprint.
# TODO 2: In your Sheety project's Authentication tab, turn on Basic auth and pick a username and password.
#   Nudge: save the settings, then run main.py again without changing any code.
# TODO 3: In the same folder as main.py, create a file named .env and put your Sheety username and password in it, one per line.
#   Nudge: the format is NAME=value, with no export, no quotes, and no spaces around the =.
# TODO 4: Install requests-cache, then at the very top of main.py turn on a cache named "flight_cache" that expires after 3600 seconds.
#   Nudge: install with python -m pip install requests-cache, then fill in requests_cache.install_cache(...) using the expire_after setting.
# TODO 5: Tell the cache to never save responses from Sheety (api.sheety.co), while everything else still expires after 3600 seconds.
#   Nudge: install_cache() also takes urls_expire_after={...}, and requests_cache has a special value called DO_NOT_CACHE.
# TODO 6: In main.py, make a variable for tomorrow's date and one for the date 6 months from today.
#   Nudge: import datetime and timedelta, then add a timedelta(days=...) to datetime.now().
# TODO 7: Add your SerpAPI key to your .env file.
#   Nudge: same NAME=value format as your Sheety lines, and name it SERPAPI_API_KEY.
# TODO 8: Search for flights from LHR to CDG between tomorrow and six months from today, and pretty print the result.
#   Nudge: call check_flights on your flight_search object with the two codes and two dates.
# TODO 9: Pass the check_flights result into find_cheapest_flight and print something like "Paris: GBP 155".
#   Nudge: save check_flights' result in a variable first, and don't forget to import find_cheapest_flight from flight_data.
# TODO 10: If the cheapest price is lower than Paris's "lowestPrice" in your sheet, print "Lower price flight found to Paris!"
#   Nudge: Paris is the first row of sheet_data.
# TODO 8: When a cheaper flight is found, call update_lowest_price to save the new price to Paris's row.
#   Nudge: you already have the row's id in sheet_data[0], and the new price lives on cheapest_flight.
# TODO 9: Repeat the search, compare and update for every destination row in sheet_data, not just Paris.
#   Nudge: a for loop over sheet_data gives you one row at a time, so anything that says sheet_data[0] or "CDG" should come from that row instead.
# TODO 10: Only compare when cheapest_flight.price is not "N/A". If the price is lower than
#   the sheet's lowestPrice, update the sheet and send an SMS with the deal details.
#   Nudge: wrap your current if in an outer check, and build the message from cheapest_flight's attributes.

# ==================== Imports ====================

from data_manager import DataManager
from pprint import pprint
import requests_cache
from requests_cache import DO_NOT_CACHE
from datetime import datetime, timedelta
from flight_search import FlightSearch
from flight_data import find_cheapest_flight
from notification_manager import NotificationManager

# ==================== Set Up the Cache ====================

requests_cache.install_cache(cache_name="flight_cache", expire_after=3600, urls_expire_after={"api.sheety.co": DO_NOT_CACHE})

# ==================== Get the Sheet Data ====================

data_manager = DataManager()
sheet_data = data_manager.get_destination_data()
# pprint(sheet_data)

# ==================== Notification Manager ====================

notification_manager = NotificationManager()

# ==================== Set the Dates ====================

tomorrow = datetime.now() + timedelta(days=1)
six_months_from_today = datetime.now() + timedelta(days=180)
# print(six_months_from_today)

# ==================== Search for Flights ====================

flight_search = FlightSearch()
for destination in sheet_data:
    flights = flight_search.check_flights(origin_city_code="LHR", destination_city_code=destination["iataCode"], from_time=tomorrow, to_time=six_months_from_today)
# pprint(flights)

# ==================== Find the Cheapest Flight ====================

    cheapest_flight = find_cheapest_flight(flights, six_months_from_today.strftime("%Y-%m-%d"))
    print(f"{destination['city']}: GBP {cheapest_flight.price}")

# ==================== Compare with the Sheet ====================
    if cheapest_flight.price != "N/A":
        if cheapest_flight.price < destination["lowestPrice"]:
            print(f"Lower price flight found to {destination['city']}!")
            data_manager.update_lowest_price(destination["id"], cheapest_flight.price)
            message = (f"Low price alert! Only GBP {cheapest_flight.price} to fly from "
                       f"{cheapest_flight.origin_airport} to {cheapest_flight.destination_airport}, "
                       f"from {cheapest_flight.out_date} to {cheapest_flight.return_date}.")
            notification_manager.send_sms(message)
            print(message)            