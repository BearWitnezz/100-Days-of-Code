#This file will need to use the DataManager,FlightSearch, FlightData, NotificationManager classes to achieve the program requirements.

# TODO 1: Search for direct flights first. If cheapest_flight.price is "N/A", print a message and search again with is_direct=False.
#   Nudge: print "Getting direct flights for [city]..." before the first search. The fallback needs both check_flights AND find_cheapest_flight again.
# TODO 2: .env, add your SMTP address, email, and app password
# TODO 3: main.py, one message for direct, another with stops, then call send_emails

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
customer_data = data_manager.get_customer_emails()
customer_email_list = []
for row in customer_data:
    customer_email_list.append(row["whatIsYourEmail?"])
# print(customer_email_list)

# ==================== Notification Manager ====================

notification_manager = NotificationManager()

# ==================== Set the Dates ====================

tomorrow = datetime.now() + timedelta(days=1)
six_months_from_today = datetime.now() + timedelta(days=180)
# print(six_months_from_today)

# ==================== Search for Flights ====================

flight_search = FlightSearch()
for destination in sheet_data:
    print(f"Getting direct flights for {destination['city']}...")
    flights = flight_search.check_flights(origin_city_code="LHR", destination_city_code=destination["iataCode"], from_time=tomorrow, to_time=six_months_from_today)
# pprint(flights)

# ==================== Find the Cheapest Flight ====================

    cheapest_flight = find_cheapest_flight(flights, six_months_from_today.strftime("%Y-%m-%d"))
    if cheapest_flight.price == "N/A":
        print(f"No direct flight to {destination['city']}. Looking for indirect flights...")
        flights = flight_search.check_flights(origin_city_code="LHR", destination_city_code=destination["iataCode"], from_time=tomorrow, to_time=six_months_from_today, is_direct=False)
        cheapest_flight = find_cheapest_flight(flights, six_months_from_today.strftime("%Y-%m-%d"))
    print(f"{destination['city']}: GBP {cheapest_flight.price}")

# ==================== Compare with the Sheet ====================
    if cheapest_flight.price != "N/A":
        if cheapest_flight.price < destination["lowestPrice"]:
            print(f"Lower price flight found to {destination['city']}!")
            data_manager.update_lowest_price(destination["id"], cheapest_flight.price)
            if cheapest_flight.stops == 0:
                message = (f"Low price alert! Only GBP {cheapest_flight.price} to fly from "
                        f"{cheapest_flight.origin_airport} to {cheapest_flight.destination_airport}, "
                        f"from {cheapest_flight.out_date} to {cheapest_flight.return_date}.")
            else:
                message = (f"Low price alert! Only GBP {cheapest_flight.price} to fly from "
                        f"{cheapest_flight.origin_airport} to {cheapest_flight.destination_airport}, "
                        f"from {cheapest_flight.out_date} to {cheapest_flight.return_date}, with {cheapest_flight.stops} stops.")  
            notification_manager.send_emails(customer_email_list, message)              
            notification_manager.send_sms(message)
            print(message)            