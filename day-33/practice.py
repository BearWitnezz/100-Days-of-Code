# # TODO 1: Install and import the requests package
# # TODO 2: Make a GET request to the ISS location endpoint and save the response
# # TODO 3: Print the response and see what comes back
# # TODO 4: Print just the status code, then break the URL on purpose and see what changes
# # TODO 5: Let requests raise the error for you if the request fails
# # TODO 6: Get the JSON data out of the response and print it
# # TODO 7: Drill into the data to grab the longitude and latitude
# # TODO 8: Put them together in a tuple and print it

# import requests

# response = requests.get(url="http://api.open-notify.org/iss-now.json")
# response.raise_for_status()

# data = response.json()

# longitude = data["iss_position"]["longitude"]
# latitude = data["iss_position"]["latitude"]

# iss_position = (longitude, latitude)
# print(iss_position)

# TODO 9: Look up your own lat and long on latlong.net and save them as constants
# TODO 10: Make a parameters dictionary using the key names from the sunrise-sunset docs
# TODO 11: GET the sunrise-sunset endpoint with your parameters, and raise an error if it fails
# TODO 12: Turn off the formatting with one more parameter
# TODO 13: Pull out sunrise and sunset from the JSON data
# TODO 14: Use split to get just the hour from each one
# TODO 15: Print sunrise hour, sunset hour, and the current hour from datetime

import requests
from datetime import datetime

MY_LAT = 0.0  # your latitude
MY_LONG = 0.0  # your longitude
FORMATTED = 0

parameters = {
    "lat": MY_LAT, 
    "lng": MY_LONG,
    "formatted": FORMATTED
}

response = requests.get("https://api.sunrise-sunset.org/json", params=parameters)
response.raise_for_status()
data = response.json()
sunrise = data["results"]["sunrise"].split("T")[1].split(":")[0]
sunset = data["results"]["sunset"].split("T")[1].split(":")[0]
print(sunrise)
print(sunset)

time_now = datetime.now()
print(time_now.hour)