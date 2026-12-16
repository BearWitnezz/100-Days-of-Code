# Day 40 Roadmap: Flight Deal Finder (Part 2)

Follow the stages in order. Finish and test one stage before you start the next, and only build what that stage asks for.

Before you write a change or check a result, say what you think will happen, then run it.

This day finishes the Flight Deal Finder from Day 39. It first searches for direct flights only, and only looks for flights with stops when no direct flight is found. It counts the stops on the cheapest flight, reads a list of customer emails from a "users" sheet that is filled in by a Google Form, and emails every customer when a deal turns up. It also sends the SMS alert from Day 39. Secrets stay out of the code by being read from a `.env` file.

The files in `day-40/` (`main.py`, `data_manager.py`, `flight_search.py`, `flight_data.py`, `notification_manager.py`) are in this folder. `.env` and `flight_cache.sqlite` are not included.

## Setup: the .env file

Create a `.env` file in the same folder as `main.py`, with one `NAME=value` per line: no `export`, no quotes, and no spaces around `=`. It needs these names:

- `SHEETY_USERNAME`
- `SHEETY_PASSWORD`
- `SHEETY_PRICES_ENDPOINT`
- `SHEETY_USERS_ENDPOINT`
- `SERPAPI_API_KEY`
- `TWILIO_SID`
- `TWILIO_AUTH_TOKEN`
- `TWILIO_VIRTUAL_NUMBER`
- `TWILIO_VERIFIED_NUMBER`
- `SMTP_ADDRESS`
- `MY_EMAIL`
- `MY_EMAIL_PASSWORD`

`MY_EMAIL_PASSWORD` is an app password, not your normal email password, the same as on Day 32.

A Twilio trial account only sends preset template names such as `"sms_internal_alerts"`, and rejects custom text with error 572006. That is why `send_sms` keeps that preset body, and why the email is where the real deal details show up.

Install what the project needs with `python -m pip install requests python-dotenv requests-cache twilio`.

## The big picture

```mermaid
flowchart TD
    begin([Start]) --> sheet["GET the prices sheet and the users sheet from Sheety, build customer_email_list"]
    sheet --> loopRows["For each destination row in sheet_data"]
    loopRows --> direct["Search SerpAPI for direct flights only, stops = 1"]
    direct --> findDirect["find_cheapest_flight, count stops"]
    findDirect --> hasDirect{"Price is N/A?"}
    hasDirect -->|yes| indirect["Search again with is_direct = False, stops = 0, find cheapest again"]
    hasDirect -->|no| showPrice["Print city and cheapest price"]
    indirect --> showPrice
    showPrice --> hasPrice{"Price is not N/A?"}
    hasPrice -->|no| nextRow{"More destinations?"}
    hasPrice -->|yes| cheaper{"Cheaper than the row's lowestPrice?"}
    cheaper -->|no| nextRow
    cheaper -->|yes| update["PUT the new price to the sheet"]
    update --> stopsCheck{"stops is 0?"}
    stopsCheck -->|yes| directMsg["Build the direct-flight message"]
    stopsCheck -->|no| stopsMsg["Build the message that says how many stops"]
    directMsg --> alerts["Email every customer with send_emails, send the SMS, print the message"]
    stopsMsg --> alerts
    alerts --> nextRow
    nextRow -->|yes| loopRows
    nextRow -->|no| finish([Done])
```

**One stage at a time:** write a stage, run it, and make sure it works before you touch the next one. If something breaks, it is almost always in the stage you just wrote.

## Stage 1: Search for direct flights first

In `flight_search.py`, give `check_flights` a 5th parameter, `is_direct`, that defaults to `True`. Before the query dictionary, use an if/else to pick the `"stops"` setting: in SerpAPI, `"1"` means nonstop only and `"0"` means any number of stops. Add `"stops"` to the query.

In `main.py`, print `Getting direct flights for [city]...` before each search. The default is direct, so the existing call does not need to change.

Test it: Run `main.py`. Do the results only show flights with one leg, and does a city with no direct flights come back as `N/A`?

## Stage 2: Fall back to indirect flights

In `main.py`, after `find_cheapest_flight`, check whether `cheapest_flight.price == "N/A"`. If it is, print a message saying there is no direct flight, search again with `is_direct=False`, and pass that new result through `find_cheapest_flight` again. The fallback needs both `check_flights` and `find_cheapest_flight`, because a new search gives you raw data, not a `FlightData`.

Test it: Does a city with no direct flights now show a price from a flight with stops, while cities with direct flights keep their direct price?

## Stage 3: Count the stops

In `flight_data.py`, give `FlightData` a 6th input, `stops`, and save it on `self`. The `"N/A"` `FlightData` returned when there are no flights needs a `stops` value too.

In `find_cheapest_flight`, work out the number of stops with `len(cheapest_flight["flights"]) - 1`: two legs means one stop. Pass it into the `FlightData` you return.

Test it: Print `cheapest_flight.stops` for each city. Is it `0` for direct flights, and `1` or more for the cities that fell back to indirect flights?

## Stage 4: Collect customer emails with a Google Form

Make a Google Form that asks for a first name, last name and email, and link its responses to your Google Sheet as a second tab named `users`. In Sheety, add that tab so it has its own endpoint ending in `/users`.

Add `SHEETY_USERS_ENDPOINT` to `.env`. It is the same URL as your prices endpoint, but ending in `/users` instead of `/prices`.

Test it: Open the users endpoint in your browser with your Sheety login. Does it show a `users` list with the form answers, and a key for the email column?

## Stage 5: Read the customer emails

In `data_manager.py`, add `get_customer_emails(self)`. It is your `get_destination_data`, but it GETs `self._users_endpoint` and returns the list inside `data["users"]`.

In `main.py`, call `get_customer_emails`, then build a plain list, `customer_email_list`: loop over the rows and `.append()` each row's email, using the email column's key from the sheet.

Test it: Print `customer_email_list`. Is it a list of email addresses only, with no names or row ids?

## Stage 6: Load the Sheety settings in __init__

In `data_manager.py`, give `DataManager` an `__init__` that loads all 4 Sheety values, `SHEETY_USERNAME`, `SHEETY_PASSWORD`, `SHEETY_PRICES_ENDPOINT` and `SHEETY_USERS_ENDPOINT`, onto `self` with `os.environ.get`, the same pattern as `self._api_key` in `FlightSearch`. Make both methods use the `self` versions, and remove any old module-level Sheety constants that nothing uses any more.

Test it: Run `main.py`. Do the prices and the customer emails still load?

## Stage 7: Send emails with smtplib

Add `SMTP_ADDRESS`, `MY_EMAIL` and `MY_EMAIL_PASSWORD` to `.env`.

In `notification_manager.py`, import `smtplib`. In `NotificationManager`'s `__init__`, load those 3 values onto `self`, the same way `DataManager` does.

Add `send_emails(self, email_list, email_body)`. Open `smtplib.SMTP(self._smtp_address, port=587)` in a `with` block, call `starttls()` and `login()` once, then loop over `email_list` and `sendmail` to each `email`, the loop variable, not the whole list. Put `Subject:Low price alert!\n\n` in front of `email_body`. Use `"GBP"` instead of the `"£"` symbol, or the email can fail with an encoding error.

Test it: Call it once with your own email in a list. Does the email arrive with the subject and message?

## Stage 8: Build a different message for direct flights and flights with stops

In `main.py`, inside the "lower price found" part of the loop, use an if/else on `cheapest_flight.stops`. If it is `0`, build the direct-flight message you already had. Otherwise, build the same message plus `, with {cheapest_flight.stops} stops.` at the end.

Test it: Print `message` for a direct deal and for a deal with stops. Does only the stops deal mention stops?

## Stage 9: Email and text every deal

Still inside the "lower price found" part, call `notification_manager.send_emails(customer_email_list, message)`, then keep `notification_manager.send_sms(message)` and `print(message)`.

If the login fails with `SMTPServerDisconnected`, the code reached the login but the server rejected the account details. Check that `MY_EMAIL` is an account that still exists and that `MY_EMAIL_PASSWORD` is a current app password.

Test it: Raise one city's `lowestPrice` in the sheet, run `main.py`, and check your inbox. Does every customer in the users sheet get an email with the deal, with stops mentioned only for indirect flights?

## Concepts used

- Default parameter values, like `is_direct=True`
- SerpAPI's `"stops"` setting: `"1"` for nonstop only, `"0"` for any stops
- Searching again when the first result is `"N/A"`
- Counting stops with `len(flight["flights"]) - 1`
- A Google Form linked to a Google Sheet, read through a second Sheety endpoint
- `__init__` loading secrets onto `self` with `os.environ.get()`
- Sheety GET of the users endpoint, and returning `data["users"]`
- Building a plain list from rows with `.append()` and the column key
- `smtplib.SMTP` with `starttls()`, `login()`, and `sendmail()` in a `for` loop
- Email subjects with `"Subject:...\n\n"`, and `"GBP"` instead of `"£"`
- if/else on `cheapest_flight.stops` to choose the message
- Twilio trial template limits
