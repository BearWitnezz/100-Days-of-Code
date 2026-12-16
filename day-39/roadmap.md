# Day 39 Roadmap: Flight Deal Finder (Part 1)

Follow the stages in order. Finish and test one stage before you start the next, and only build what that stage asks for.

Before you write a change or check a result, say what you think will happen, then run it.

This program reads a list of destinations and their lowest prices from a Google Sheet through Sheety. For each destination it searches Google Flights through SerpAPI, finds the cheapest flight, and compares it with the price saved in the sheet. If a cheaper flight turns up, it updates that row in the sheet and sends a text through Twilio. Secrets stay out of the code by being read from a `.env` file.

The files in `flight-deals/` (`main.py`, `data_manager.py`, `flight_search.py`, `flight_data.py`, `notification_manager.py`) are in this folder. `.env` and `flight_cache.sqlite` are not included.

## The big picture

```mermaid
flowchart TD
    begin([Start]) --> sheet["GET the prices sheet from Sheety with Basic auth, keep data prices"]
    sheet --> loopRows["For each destination row in sheet_data"]
    loopRows --> search["Search SerpAPI for flights from LHR to destination iataCode, tomorrow to 6 months out"]
    search --> cheapest["find_cheapest_flight: join best_flights and other_flights, skip flights with no price, keep the cheapest"]
    cheapest --> hasPrice{"Price is not N/A?"}
    hasPrice -->|no| nextRow{"More destinations?"}
    hasPrice -->|yes| cheaper{"Cheaper than the row's lowestPrice?"}
    cheaper -->|no| nextRow
    cheaper -->|yes| update["PUT the new price to the sheet at endpoint / row id"]
    update --> notify["Build the deal message and send it with NotificationManager"]
    notify --> nextRow
    nextRow -->|yes| loopRows
    nextRow -->|no| finish([Done])
```

**One stage at a time:** write a stage, run it, and make sure it works before you touch the next one. If something breaks, it is almost always in the stage you just wrote.

## Stage 1: Read the destinations from Sheety

In `data_manager.py`, create a `DataManager` class with `get_destination_data(self)`. It GETs your Sheety prices endpoint, the same `requests.get()` and `.json()` you used on Day 38, and returns the list inside `data["prices"]`. Returning the whole reply gives you a dictionary, not the rows.

In `main.py`, create a `DataManager`, save the result in `sheet_data`, and pretty print it with `pprint` so each city sits on its own lines.

Turn on Basic auth in your Sheety project's Authentication tab. Once it is on, a GET without your username and password comes back as an error dictionary with no `"prices"` key, which shows up as `KeyError: 'prices'`. Print `response.json()` to see what actually came back.

Test it: Run `main.py`. Does each row show its `city`, `iataCode`, `lowestPrice` and `id`?

## Stage 2: Keep the secrets in a .env file

Create a `.env` file in the same folder as `main.py`, with one `NAME=value` per line: no `export`, no quotes, and no spaces around `=`. Put `SHEETY_USERNAME` and `SHEETY_PASSWORD` there.

In `data_manager.py`, call `load_dotenv()` before reading anything, then read each value with `os.environ.get("NAME")`. If `import dotenv` fails even after installing it, the install went into a different Python. Install with `python -m pip install python-dotenv`.

Send the login with `auth=HTTPBasicAuth(SHEETY_USERNAME, SHEETY_PASSWORD)` on the GET.

Test it: Run `main.py`. Does the sheet still come back, and are the username and password gone from the code?

## Stage 3: Cache the flight searches

Install `requests-cache` with `python -m pip install requests-cache`. At the very top of `main.py`, turn on a cache named `"flight_cache"` that expires after 3600 seconds. It saves replies in `flight_cache.sqlite`, so repeating a search within an hour does not use up your free SerpAPI searches.

Tell the cache never to save Sheety responses with `urls_expire_after={"api.sheety.co": DO_NOT_CACHE}`, so your code always reads the latest sheet prices.

Test it: Run `main.py` twice. Does `flight_cache.sqlite` appear in the folder?

## Stage 4: Search for flights with SerpAPI

Add `SERPAPI_API_KEY` to `.env`. In `flight_search.py`, give `FlightSearch` an `__init__` that loads `.env` and stores the key in `self._api_key`.

Write `check_flights(self, origin_city_code, destination_city_code, from_time, to_time)`. Build the parameters dictionary (`engine`, `departure_id`, `arrival_id`, `outbound_date`, `return_date`, `type`, `adults`, `currency`, `api_key`), turn each date into `"YYYY-MM-DD"` with `strftime`, GET `https://serpapi.com/search` with `params=`, and return `response.json()`. If `response.status_code` is not 200, print `response.text` so you can see what went wrong.

In `main.py`, make `tomorrow` and `six_months_from_today` by adding a `timedelta` to `datetime.now()`. Search LHR to CDG and pretty print the result.

Test it: Does the result have `best_flights` and `other_flights`, each flight with a `price` and a `flights` list of legs?

## Stage 5: Structure the flight and find the cheapest one

In `flight_data.py`, give `FlightData` an `__init__` that saves `price`, `origin_airport`, `destination_airport`, `out_date` and `return_date` on `self`.

Write `find_cheapest_flight(data, return_date)`:
- Join `data.get("best_flights", [])` and `data.get("other_flights", [])` into `all_flights`. If it is empty, return a `FlightData` filled with `"N/A"`.
- Start `cheapest_flight = None` and `lowest_price = None`. Loop through the flights, read `flight["price"]` inside `try`, skip it on `KeyError`, and in `else` save the flight when `lowest_price == None or price < lowest_price`. Save the whole flight, not just its price.
- From the cheapest flight, read the origin from `["flights"][0]["departure_airport"]["id"]`, the destination from `["flights"][-1]["arrival_airport"]["id"]`, and the outbound date from the first leg's time with `.split(" ")[0]`. Lists go by position, dictionaries go by key.

In `main.py`, pass the search result in and print something like `Paris: GBP 162`. Read the price with `cheapest_flight.price`, the attribute on the object. `lowest_price` is only a local variable inside the function.

Test it: Does it print one price for Paris, and does "No price for this flight, skipping." only appear for flights that really have no price?

## Stage 6: Compare with the sheet and update it

In `main.py`, if `cheapest_flight.price` is lower than `sheet_data[0]["lowestPrice"]`, print `Lower price flight found to Paris!`. Compare the prices, not the whole objects.

In `data_manager.py`, add `update_lowest_price(self, row_id, new_price)`. Build the row's URL as the endpoint + `"/"` + `str(row_id)`, the body as `{"price": {"lowestPrice": new_price}}`, and send it with `requests.put` and the same Basic auth as the GET.

Call it with `sheet_data[0]["id"]` and `cheapest_flight.price`. The row's number is `"id"`; `"lowestPrice"` is the saved price, not the row.

Test it: Set Paris's lowestPrice in the sheet higher than the found price, then run it. Does the sheet change to the cheaper price?

## Stage 7: Check every destination

Wrap the search, cheapest-flight, compare and update code in `for destination in sheet_data:`. Replace `"CDG"` with `destination["iataCode"]`, `"Paris"` in the prints with `destination['city']`, and `sheet_data[0]` with `destination`, so each city uses its own code, name, saved price and row id. Keep the sheet to about 3 cities to stay within the free search limit.

Test it: Does each city print its own name and price, and does a "Lower price" message name the city that was actually cheaper?

## Stage 8: Send a notification with Twilio

Add `TWILIO_SID`, `TWILIO_AUTH_TOKEN`, `TWILIO_VIRTUAL_NUMBER` and `TWILIO_VERIFIED_NUMBER` to `.env`.

In `notification_manager.py`, load them with `load_dotenv()` and `os.environ.get()`. Add a `NotificationManager` class with `send_sms(self, message)` that creates a `Client` and calls `client.messages.create(body=message, from_=..., to=...)`. Save Twilio's reply under its own name, like `sent_message`, so it does not overwrite `message`, and use `body=message` without quotes so the real text is sent.

A Twilio trial account only sends preset template names such as `"sms_internal_alerts"`, and rejects custom text with error 572006. Printing `message` in the terminal still shows the full deal.

In `main.py`, create a `NotificationManager`. Only compare when `cheapest_flight.price != "N/A"`, because comparing the text `"N/A"` with a number raises `TypeError`. When the price is lower, update the sheet, build a message with the price, departure and arrival airports, and outbound and return dates from `cheapest_flight`'s attributes, then send it.

Test it: Raise one city's lowestPrice in the sheet and run `main.py`. Does that city get updated, and does the deal message show its price, airports and dates?

## Concepts used

- Sheety GET with `HTTPBasicAuth`, and returning `data["prices"]`
- `.env` files and `load_dotenv()` with `os.environ.get()`
- `requests_cache` with `expire_after` and `DO_NOT_CACHE` for Sheety
- SerpAPI Google Flights search with `params=` and `strftime("%Y-%m-%d")` dates
- `datetime.now() + timedelta(days=...)`
- A class that stores flight details as attributes, read with a dot
- `try` / `except KeyError` / `else` to skip flights with no price
- Tracking the cheapest item in a loop with `None` as the starting point
- List positions `[0]` and `[-1]` versus dictionary keys, and `.split(" ")[0]`
- Sheety PUT to `endpoint + "/" + row id` with the singular `"price"` key
- Looping over sheet rows and reading each row's `iataCode`, `city`, `lowestPrice` and `id`
- Guarding against `"N/A"` before comparing text with a number
- Twilio `Client` and `messages.create`, and trial template limits
