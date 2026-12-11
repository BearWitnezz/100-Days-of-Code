# TODO 1: Import requests
# TODO 2: Make two constants, APP_ID and API_KEY, with the values from the site
# TODO 3: Find the exercise endpoint URL in the guide and save it as a constant
# TODO 4: Make a headers dict with your APP_ID and API_KEY (the guide shows the exact header names)
# TODO 5: Make a dict with the body fields the guide asks for, using input() for the exercise text
# TODO 6: POST to the endpoint and print the response
# TODO 7: Import datetime, and save your Sheety endpoint as a constant
# TODO 8: Use strftime to get today's date and the current time as strings
# TODO 9: Loop through the exercises in the Nutrition API response
# TODO 10: For each one, build a dict for the sheet (look at what the docs say the outer key must be called)
# TODO 11: POST it to Sheety and print the response text
# TODO 12: Save your token as a constant
# TODO 13: Make a new headers dict for Sheety with the "Authorization" key (the docs show the exact value format)
# TODO 14: Pass those headers to your Sheety post
# TODO 15: import os
# TODO 16: In the terminal, set APP_ID, API_KEY, SHEETY_ENDPOINT and TOKEN (Bash: export APP_ID="your value")
# TODO 17: Replace each hard-coded string in main.py with os.environ.get("...")
# TODO 18: Run it from that same terminal and check a new row still shows up

import requests
from datetime import datetime
import os

APP_ID = os.environ.get("APP_ID")
# print(APP_ID)
API_KEY = os.environ.get("API_KEY")
EXERCISE_ENDPOINT = "https://app.100daysofpython.dev/v1/nutrition/natural/exercise"
SHEETY_ENDPOINT = os.environ.get("SHEETY_ENDPOINT")
AGE = 25
GENDER = "male"
TOKEN = os.environ.get("TOKEN")

headers_sheety = {
    "Authorization": TOKEN
}

headers_app = {
    "x-app-id": APP_ID,
    "x-app-key": API_KEY,
}

request_data = {
    "query": input("What exercises did you do? Ex: ran 6 miles and walked 20 minutes. "),
    "age": AGE,
    "gender": GENDER
}

response = requests.post(url=EXERCISE_ENDPOINT, json=request_data, headers=headers_app)
# print(response.text)

today = datetime.now()
today_date = today.strftime("%d/%m/%Y")
today_time = today.strftime("%H:%M:%S")
# print(today_date)
# print(today_time)

result = response.json()
# print(result)
for exercise in result["exercises"]:
    sheet_inputs = {
        "workout": {
            "date": today_date,
            "time": today_time,
            "exercise": exercise["name"].title(),
            "duration": exercise["duration_min"],
            "calories": exercise["nf_calories"],
        }
    }
    response = requests.post(url=SHEETY_ENDPOINT, json=sheet_inputs, headers=headers_sheety)
print(response.text)
