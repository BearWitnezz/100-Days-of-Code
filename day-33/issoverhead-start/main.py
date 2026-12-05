# TODO 1: Set up your imports and constants (your lat and long)
# TODO 2: Write is_iss_overhead() that returns True if the ISS is within 5 degrees of you
#         (nudge: the ISS numbers come back as strings)
# TODO 3: Write is_night() that returns True if it's dark where you are
#         (nudge: compare hours as integers)
# TODO 4: If both are True, print "Look Up"
# TODO 5 (bonus): Run the check every 60 seconds

import requests
from datetime import datetime
import time

MY_LAT = 0.0  # your latitude
MY_LONG = 0.0  # your longitude
PARAMETERS = {
        "lat": MY_LAT,
        "lng": MY_LONG,
        "formatted": 0,
        "tzid": "America/Los_Angeles",
    }

def is_iss_overhead():
    response = requests.get(url="http://api.open-notify.org/iss-now.json")
    response.raise_for_status()
    data = response.json()

    iss_latitude = float(data["iss_position"]["latitude"])
    iss_longitude = float(data["iss_position"]["longitude"])

    return MY_LAT - 5 <= iss_latitude <= MY_LAT + 5 and MY_LONG - 5 <= iss_longitude <= MY_LONG + 5

def is_night():
    response = requests.get("https://api.sunrise-sunset.org/json", params=PARAMETERS)
    response.raise_for_status()
    data = response.json()
    sunrise = int(data["results"]["sunrise"].split("T")[1].split(":")[0])
    sunset = int(data["results"]["sunset"].split("T")[1].split(":")[0])

    time_now = datetime.now().hour
    
    return time_now >= sunset or time_now <= sunrise


while True:
    time.sleep(60)
    if is_iss_overhead() and is_night():
        print("Look Up")



