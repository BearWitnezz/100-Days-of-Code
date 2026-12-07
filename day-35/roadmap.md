# Day 35 Roadmap: Rain Alert

Follow the stages in order. Finish and test one stage before you start the next, and only build what that stage asks for.

Before you write a change or check a result, say what you think will happen, then run it.

This program checks the next 12 hours of weather and texts you if rain is coming. It calls the OpenWeatherMap 5-day / 3-hour forecast API, looks at each slice's weather condition id, and uses Twilio to send an SMS when any id is under 700. The later stages cover running it on a schedule and keeping API keys out of the file with environment variables.

The files in `rain_alert/` (`main.py`) are in this folder.

## The big picture

```mermaid
flowchart TD
    start([Start]) --> fetch["GET 4 forecast slices from OpenWeatherMap with lat, lon, appid, and cnt=4"]
    fetch --> loop["Loop through weather_data['list']"]
    loop --> check{"condition id under 700?"}
    check -->|yes| flag["will_rain = True"]
    check -->|no| nextSlice["Move on to the next slice"]
    flag --> nextSlice
    nextSlice --> more{"More slices?"}
    more -->|yes| loop
    more -->|no| rain{"will_rain?"}
    rain -->|no| finish["Done, no alert"]
    rain -->|yes| sms["Twilio Client sends a message and you print message.status"]
    sms --> finish
```

**One stage at a time:** write a stage, run it, and make sure it works before you touch the next one. If something breaks, it is almost always in the stage you just wrote.

## Stage 1: Authenticate and request the forecast (TODOs 1–4)

Sign up at openweathermap.org and save your API key as a string. An API key is how the provider tracks usage and decides whether to let the request through. Find the 5-day / 3-hour forecast endpoint in the docs and save everything before the `?`: `https://api.openweathermap.org/data/2.5/forecast`. A URL needs its scheme — if you leave off `https://`, `requests` raises `MissingSchema` before the call ever leaves your machine.

Make a `weather_params` dictionary with `"lat"`, `"lon"`, and `"appid"`. The longitude key is `"lon"`, not `"long"`; copy the names from the docs. GET the endpoint with `params=weather_params` and print the status code.

Test it: Predict, then run `main.py`. Do you get `200`? A `401` means the key or `appid` spelling is wrong (unauthorized). A `400` means the request itself is malformed, which is what you get if you send `"long"` instead of `"lon"`.

## Stage 2: Read the JSON and limit it to 12 hours (TODOs 5–7)

Print `response.json()` and find where the weather description lives. The payload has a `"list"` of forecast slices. Each slice has a `"weather"` list (there can be more than one condition; the first item is the main one), and the description and condition id live in that first dictionary.

Add `"cnt": 4` to `weather_params` so you only get the next 12 hours (four 3-hour slices). Call `raise_for_status()` after the GET, then save the JSON as `weather_data`.

Test it: Predict, then run it again. Do you now get four slices instead of the full 40, and can you point to `weather_data["list"][0]["weather"][0]["id"]`?

## Stage 3: Decide if it will rain (TODOs 8–9)

Loop through `weather_data["list"]` and grab each slice's condition id with `hour_data["weather"][0]["id"]` — not `hour_data["weather"]["id"]`, because `"weather"` is a list. Codes under 700 are precipitation: 2xx thunderstorm, 3xx drizzle, 5xx rain, 6xx snow. 7xx is atmosphere (mist or fog), 800 is clear, and 80x is clouds.

Use a `will_rain` flag that starts as `False` before the loop. Set it to `True` when a code is under 700, then after the loop, if `will_rain` is True, print `"Bring an umbrella"` once. If you print inside the loop, two rainy slices would print the message twice.

Test it: Predict, then try a rainy city's latitude and longitude if your home forecast is dry. Does the message print exactly once when at least one slice is wet, and not at all when every slice is 700 or above?

## Stage 4: Send an SMS with Twilio (TODOs 10–13)

Install the Twilio library. VS Code has no red light bulb for this, so use the terminal. On Windows, `pip` by itself is often not found; run `python -m pip install twilio` so you install into the same Python that runs your file.

Import `Client` from `twilio.rest`, and save your `account_sid` and `auth_token`. In the `will_rain` block, swap the print for a Twilio client and a message:

`client = Client(account_sid, auth_token)`, then `client.messages.create(body=..., from_=..., to=...)`. The sender argument is `from_`, with an underscore, because `from` is a Python keyword. `to` should be a number you verified with Twilio. Print `message.status` instead of the SID. If the status is `queued`, that is normal — Twilio accepted the message and is sending it.

One heads-up the course video does not cover: trial accounts can no longer send a custom body. Error `572006` means "Invalid template name." For a trial account, set `body` to a predefined template name such as `"sms_internal_alerts"`. A paid account is needed for your own wording, like the umbrella line.

Test it: Predict, then run it against a rainy location if you need `will_rain` to be True. Does `queued` print, and does a text show up on your phone?

## Stage 5: Schedule it on PythonAnywhere (follow along)

You do not have to deploy this yourself to finish the day, but the idea is: upload `main.py` straight into your PythonAnywhere user folder, open a Bash console there, and run `python3 main.py`. If it works locally and you get a `ConnectionError` to Twilio on a free PythonAnywhere account, that account goes through a proxy. Import `os` and `TwilioHttpClient`, create a proxy client, and pass it into `Client` as `http_client=`. Only add that fix if you actually get the error.

Then point a scheduled task at `python3 main.py`. The task clock is in UTC, not your local time. For 7:00 AM Pacific in winter (UTC-8), schedule 15:00 UTC. A free PythonAnywhere account only gets one task.

Test it: Predict, then run `python3 main.py` in the PythonAnywhere console first. Do you get `queued` (or the proxy error, which you then fix) before you rely on the scheduler?

## Stage 6: Hide the keys with environment variables

API keys and auth tokens should not live in the same file you might upload to GitHub. Import `os`, and replace the key strings with `os.environ.get("OWM_API_KEY")` and `os.environ.get("AUTH_TOKEN")`.

Set those variables in the same environment that runs the script. On Mac, Linux, and PythonAnywhere, that is `export OWM_API_KEY="your key"` (no spaces around `=`). The VS Code terminal on Windows is PowerShell, which uses `$env:OWM_API_KEY="your key"` instead. PowerShell forgets `$env:` values when you close the terminal, so you would set them again next time. For a PythonAnywhere scheduled task, you can `export` the variables in the task command, then run `python3 main.py`.

Test it: Predict, then run `main.py` from the same terminal where you set the variables. Does it still print `queued`, and are the real keys gone from the file?

## Concepts used

- API keys as authentication; `appid` is how OpenWeatherMap expects the key
- 401 Unauthorized (bad or missing key) vs 400 Bad Request (malformed params, like `"long"` instead of `"lon"`)
- `requests.exceptions.MissingSchema` when the URL has no `https://`
- The 5-day / 3-hour forecast endpoint, a `params` dictionary, and `"cnt": 4` for the next 12 hours
- `raise_for_status()` and `response.json()`
- `"weather"` is a list, so the condition id is `hour_data["weather"][0]["id"]`
- Condition codes under 700 mean precipitation
- A `will_rain` flag so the alert runs once after the loop
- `from twilio.rest import Client`, `Client(account_sid, auth_token)`, and `messages.create(body=..., from_=..., to=...)`
- `message.status` of `queued` is normal; Twilio trial error 572006 needs a template name such as `"sms_internal_alerts"`
- PythonAnywhere scheduled tasks use UTC; free accounts may need a `TwilioHttpClient` proxy (`http_client=`)
- `os.environ.get(...)` for secrets; Windows PowerShell uses `$env:NAME="value"`, not `export`
