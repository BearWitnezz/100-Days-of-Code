# TODO 1: Save the Pixela users endpoint in a variable
# TODO 2: Make a user_params dict with the 4 required keys (token, username, agreeTermsOfService, notMinor)
# TODO 3: POST it using json= and print response.text
# TODO 4: Move your username and token into constants at the top
# TODO 5: Build graph_endpoint with an f-string (pixela endpoint / username / graphs)
# TODO 6: Make graph_config with id, name, unit, type, color (copy the color name from the docs)
# TODO 7: Make a headers dict with the key Pixela expects, then POST with json= and headers=
# TODO 8: Add a GRAPH_ID constant and comment out your create-graph POST
# TODO 9: Build pixel_creation_endpoint with an f-string (endpoint / username / graphs / graph id)
# TODO 10: Make pixel_data with date and quantity (the docs want both as strings)
# TODO 11: POST with json= and the same headers, then print response.text
# TODO 11: Import the datetime class from the datetime module
# TODO 12: Save today's date in a variable called today
# TODO 13: Set pixel_data's "date" to today formatted with strftime (year, month, day, no dashes)
# TODO 14: Build update_endpoint (your pixel endpoint / the date you want to change, formatted with strftime)
# TODO 15: Make new_pixel_data with only a new "quantity", then send it with requests.put and print response.text
# TODO 16: Build delete_endpoint (same address as update), then send requests.delete with only the headers

import requests
from datetime import datetime

USERNAME = "bearwitnezz"
TOKEN = "YOUR_PIXELA_TOKEN"
GRAPH_ID = "graph1"

pixela_endpoint = "https://pixe.la/v1/users"

user_params = {
    "token": "YOUR_PIXELA_TOKEN",
    "username": "bearwitnezz",
    "agreeTermsofService": "yes",
    "notMinor": "yes",
}

# response = requests.post(url=pixela_endpoint, json=user_params)
# print(response.text)

graph_endpoint = f"{pixela_endpoint}/{USERNAME}/graphs"

graph_config = {
    "id": "graph1",
    "name": "Walking Graph",
    "unit": "Km",
    "type": "float",
    "color": "momiji"
}

headers = {
    "X-USER-TOKEN": TOKEN
}

# response = requests.post(url=graph_endpoint, json=graph_config, headers=headers)
# print(response.text)

pixel_creation_endpoint = f"{pixela_endpoint}/{USERNAME}/graphs/{GRAPH_ID}"

today = datetime.now()
# print(today.strftime("%Y%m%d"))

pixel_data = {
    "date": today.strftime("%Y%m%d"),
    "quantity": "5",
}

# response = requests.post(url=pixel_creation_endpoint, json=pixel_data, headers=headers)
# print(response.text)

update_endpoint = f"{pixela_endpoint}/{USERNAME}/graphs/{GRAPH_ID}/{today.strftime('%Y%m%d')}"

new_pixel_data = {
    "quantity": "4"
}

# response = requests.put(url=update_endpoint, json=new_pixel_data, headers=headers)
# print(response.text)

delete_endpoint = f"{pixela_endpoint}/{USERNAME}/graphs/{GRAPH_ID}/{today.strftime('%Y%m%d')}"

# response = requests.delete(url=delete_endpoint, headers=headers)
# print(response.text)

delete_user_endpoint = f"{pixela_endpoint}/{USERNAME}"

response = requests.delete(url=delete_user_endpoint, headers=headers)
print(response.text)