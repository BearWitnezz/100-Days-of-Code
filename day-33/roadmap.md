# Day 33 Roadmap: Kanye Quotes and ISS Overhead Notifier

Follow the stages in order. Finish and test one stage before you start the next, and only build what that stage asks for.

Before you write a change or check a result, say what you think will happen, then run it.

This day has two small programs. The Kanye Quotes app fetches a quote from an API and shows it on a Tkinter canvas when you click the button. The ISS Overhead Notifier checks whether the International Space Station is within 5 degrees of you and whether it is dark outside, and prints "Look Up" when both are true. `practice.py` is the earlier requests, JSON, and sunrise-sunset practice that these projects build on.

`practice.py`, the files in `kanye-quotes-start/`, and `issoverhead-start/main.py` are in this folder.

## Project 1: Kanye Quotes

### The big picture

```mermaid
flowchart TD
    start([Start]) --> ui["Build the window, canvas, quote text, and Kanye button"]
    ui --> clickBtn["Click the Kanye button to run get_quote()"]
    clickBtn --> get["GET https://api.kanye.rest and save the response"]
    get --> raise["Call raise_for_status so a failed request does not continue"]
    raise --> parse["Turn the response into JSON and pull data['quote']"]
    parse --> show["Put the quote into quote_text with canvas.itemconfig"]
    show --> wait["Wait for the next click"]
    wait --> clickBtn
```

**One stage at a time:** write a stage, run it, and make sure it works before you touch the next one. If something breaks, it is almost always in the stage you just wrote.

### Stage 1: Import requests (TODO 1)

At the top of `kanye-quotes-start/main.py`, import `requests` next to the Tkinter import. The window, canvas, and button are already set up.

Test it: Predict, then run the file. Does it start without an `ImportError`?

### Stage 2: GET the quote endpoint (TODO 2)

Inside `get_quote()`, make a GET request to `https://api.kanye.rest` and save the result as `response`.

Test it: Predict, then print `response` after a click. Do you see `<Response [200]>` rather than the quote text itself?

### Stage 3: Raise on a failed request (TODO 3)

Call `response.raise_for_status()` so a 4xx or 5xx status raises an error instead of continuing.

Test it: Predict, then temporarily break the URL and click again. Does it raise an `HTTPError` before you try to read the data?

### Stage 4: Get the JSON data (TODO 4)

Turn the response into a Python dictionary with `response.json()` and save it as `data`.

Test it: Predict, then print `data`. Is it a dictionary with a `"quote"` key?

### Stage 5: Pull out the quote (TODO 5)

Get the quote string from the dictionary. Look at the key in your browser first; it is `data["quote"]`.

Test it: Predict, then print that string. Is it the quote only, not the whole dictionary?

### Stage 6: Show the quote on the canvas (TODO 6)

Put the quote into the existing `quote_text` item with `canvas.itemconfig(quote_text, text=quote)`, the same way the flashcard app updated canvas text.

Test it: Predict, then click the Kanye button. Does the canvas text change to the new quote, and does another click fetch a different one?

## Project 2: ISS Overhead Notifier

### The big picture

```mermaid
flowchart TD
    start([Start]) --> setup["Import requests, datetime, and time, and save your lat, long, and API parameters"]
    setup --> loop["Start a while True loop"]
    loop --> wait["Sleep 60 seconds"]
    wait --> iss["is_iss_overhead: GET the ISS position and check a +/- 5 degree range"]
    iss --> night["is_night: GET sunrise and sunset and compare hours"]
    night --> both{"Are both True?"}
    both -->|yes| look["Print Look Up"]
    both -->|no| loop
    look --> loop
```

### Stage 1: Imports and constants (TODO 1)

In `issoverhead-start/main.py`, import `requests` and `datetime`, and save your latitude and longitude as constants. You will also want a parameters dictionary for the sunrise-sunset API: `lat`, `lng`, `formatted` set to `0` (so the times come back as ISO timestamps you can split), and `tzid` set to your timezone so the hours match `datetime.now().hour`. The endpoint is `https://api.sunrise-sunset.org/json`, not `/v2`.

Test it: Predict, then print your constants and the parameters dictionary. Do the key names match the API docs (`lat` and `lng`)?

### Stage 2: Is the ISS overhead? (TODO 2)

Write `is_iss_overhead()` so it returns `True` when the ISS is within 5 degrees of you in both latitude and longitude. GET `http://api.open-notify.org/iss-now.json`, call `raise_for_status()`, and pull the position out of the JSON. The ISS numbers come back as strings, so convert them with `float()` before you compare. A range check uses both ends, joined with `and` (for example `iss_latitude >= MY_LAT - 5 and iss_latitude <= MY_LAT + 5`, and the same for longitude). Equality at the exact edges (`== MY_LAT - 5` or `== MY_LAT + 5`) is only true at those two values, not anywhere in between.

Test it: Predict, then temporarily set the ISS coordinates to your own and print the function's result. Is it `True`? Then try numbers far away. Is it `False`?

### Stage 3: Is it night? (TODO 3)

Write `is_night()` so it returns `True` when it is dark where you are. GET the sunrise-sunset endpoint with your parameters, call `raise_for_status()`, and pull sunrise and sunset from `data["results"]["sunrise"]` and `data["results"]["sunset"]` (they are nested under `"results"`, so `data["sunrise"]` raises a `KeyError`). Chain splits to get the hour and turn it into an int: `int(data["results"]["sunrise"].split("T")[1].split(":")[0])`. Compare hours as integers: it is night if the current hour is after sunset or before sunrise (`time_now > sunset or time_now < sunrise`). If both the current hour and sunset are 16, a strict `>` is `False`; use `>=` if you want the sunset hour itself to count as dark.

Test it: Predict, then print sunrise, sunset, and `datetime.now().hour`. Do the hours look like your local clock, and does the function's result match whether it is actually dark?

### Stage 4: Print "Look Up" when both are true (TODO 4)

If `is_iss_overhead()` and `is_night()` are both `True`, print `"Look Up"`.

Test it: Predict, then run it once with your test coordinates from Stage 2. If it is also night (or you temporarily loosen the night check), does `"Look Up"` print? If either side is `False`, does it stay quiet?

### Stage 5 (bonus): Check every 60 seconds (TODO 5)

Import `time` and wrap the check in `while True:` so it keeps watching. Put `time.sleep(60)` inside the loop but lined up with the `if`, not inside it. If `sleep` only runs when the `if` is `True`, the loop spins with no pause whenever the ISS is not overhead. The ISS position and the current hour also have to be fetched each pass: put the `requests.get` calls (and `datetime.now().hour`) at the top of `is_iss_overhead()` and `is_night()`, not once before the loop. Otherwise every later check reuses the same stale numbers.

Test it: Predict, then run the program for a couple of minutes. Does it wait about a minute between checks, and if you print the ISS position inside the function, does that position change?

## Concepts used

- `requests.get` and API endpoints (the URL where the data lives)
- A `params` dictionary for GET inputs (`lat`, `lng`, `formatted=0`, `tzid`)
- HTTP status codes (1xx hold on, 2xx success, 3xx redirect, 4xx you screwed up, 5xx the server screwed up) and `response.status_code`
- `response.raise_for_status()` before you parse the body
- `response.json()` and drilling into nested keys
- `float()` and `int()` because API numbers often come back as strings
- A between-range check with `and` (or the equivalent chained comparison)
- Chained `.split()` on an ISO timestamp, then `int()` for the hour
- `datetime.now().hour` compared with sunrise and sunset hours
- `while True` plus `time.sleep(60)` placed so the wait happens every pass
- Fetching fresh data inside the loop (or inside the functions the loop calls)
- `canvas.itemconfig` to update the quote text in the Kanye app

`practice.py` uses the same ISS and sunrise-sunset requests, then `split` and `datetime.now().hour`, before those pieces get wrapped into the notifier functions.
