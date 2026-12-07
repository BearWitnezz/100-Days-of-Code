# TODO 1: Sign up at openweathermap.org and save your API key as a string variable
# TODO 2: Find the 5 day / 3 hour forecast endpoint in their docs and save it (everything before the ?)
# TODO 3: Make a weather_params dictionary with lat, lon, and appid (check the exact key spellings in the docs)
# TODO 4: GET the endpoint with your params and print the status code
# TODO 5: Print response.json() and find where the weather description lives
# TODO 6: Add "cnt": 4 to weather_params so you only get the next 12 hours
# TODO 7: Save response.json() as weather_data
# TODO 8: Loop through the forecasts and grab each one's weather condition id (remember weather is a list)
# TODO 9: If any id is under 700, print "Bring an umbrella" just once (hint: a will_rain flag that starts as False)
# TODO 10: Install twilio (VS Code has no red light bulb, so run pip install twilio in the terminal)
# TODO 11: Import Client from twilio.rest, then save your account_sid and auth_token as variables
# TODO 12: In your will_rain block, swap the print for a Twilio client and a message (body, from_, to)
# TODO 13: Print message.status, then test with a rainy city's lat/lon

import requests
from twilio.rest import Client

MY_LAT = 34.167839
MY_LONG = -118.597427

api_key = "YOUR_API_KEY"
owm_endpoint = "https://api.openweathermap.org/data/2.5/forecast"
account_sid = "YOUR_ACCOUNT_SID"
auth_token = "YOUR_AUTH_TOKEN"

weather_params = {
    "lat": MY_LAT,
    "lon": MY_LONG,
    "appid": api_key,
    "cnt": 4,
}

response = requests.get(url=owm_endpoint, params=weather_params)
response.raise_for_status()
weather_data = response.json()

will_rain = False
for hour_data in weather_data["list"]:
    condition_code = hour_data["weather"][0]["id"]
    if condition_code < 700:
        will_rain = True
if will_rain:
    client = Client(account_sid, auth_token)
    message = client.messages.create(
        body="It's going to rain today. Remember to bring an ☔️",
        from_="YOUR_TWILIO_NUMBER",
        to="YOUR_PHONE_NUMBER",
    )

    print(message.status)
