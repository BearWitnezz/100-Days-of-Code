# Day 38 Roadmap: Workout Tracker

Follow the stages in order. Finish and test one stage before you start the next, and only build what that stage asks for.

Before you write a change or check a result, say what you think will happen, then run it.

This program turns a plain-English description of a workout into rows in a Google Sheet. It POSTs your sentence to the Nutritionix natural-language exercise API, which returns each exercise with its duration and calories. Then it POSTs one row per exercise to Sheety. The API credentials stay out of the file by being read from environment variables.

The files in `workout-tracker/` (`main.py`) are in this folder.

## The big picture

```mermaid
flowchart TD
    start([Start]) --> ask["Ask what exercises you did, in plain English"]
    ask --> nutrition["POST the query, age, and gender to the Nutrition API with x-app-id and x-app-key headers"]
    nutrition --> stamp["today = datetime.now, then strftime date as day/month/year and time as hour:minute:second"]
    stamp --> loop["Loop through result exercises"]
    loop --> row["Build sheet_inputs with the singular workout key and the sheet's column names"]
    row --> sheety["POST sheet_inputs to Sheety with the separate Authorization headers"]
    sheety --> more{"More exercises?"}
    more -->|yes| loop
    more -->|no| finish["Print response.text and check the sheet"]
```

**One stage at a time:** write a stage, run it, and make sure it works before you touch the next one. If something breaks, it is almost always in the stage you just wrote.

## Stage 1: Ask the Nutrition API (TODOs 1–6)

Import `requests`. Save your app id and API key, and save the exercise endpoint from the guide: `https://app.100daysofpython.dev/v1/nutrition/natural/exercise`.

The Nutrition API authenticates with two headers, `x-app-id` and `x-app-key`. Put them in a dictionary and pass it as `headers=`.

The body is a dictionary with `query`, `age`, and `gender`. Use `input()` for the query so you can type the workout in plain English, and save your age and gender as constants `AGE` and `GENDER`. POST with `json=` and the headers, then look at the response.

Describe the workout in words, the way you would say it: "ran 6 miles and walked 20 minutes". A bare number, or wording that is too narrow, can make the API fall back to a generic "exercise" result.

Print `response.text` to read the message. `print(response)` only shows something like `<Response [200]>`.

Test it: Predict, then run it with a sentence that names an exercise and a duration. Does the response list that exercise, rather than a generic "exercise"?

## Stage 2: Read the exercises and stamp the date and time (TODOs 7–9)

Import `datetime`, and save your Sheety endpoint. `response.json()` turns the reply into a dictionary. The exercises are the list under `result["exercises"]`, so loop with `for exercise in result["exercises"]:`.

Get the date and time from one `datetime.now()` object, then format it twice with `strftime`. Match the format your sheet uses. If the sheet shows day/month/year, use `today.strftime("%d/%m/%Y")`. The Pixela format `"%Y%m%d"` is for Pixela, not for this sheet. The time is `today.strftime("%H:%M:%S")`.

Call `strftime` on a datetime object, such as `datetime.now()`. `datetime.time()` called on the class raises `TypeError`.

Test it: Predict, then print the date, the time, and the exercise names. Is the date in the same order as the sheet, and do you get one entry per exercise you described?

## Stage 3: Build the row and post it to Sheety (TODOs 10–11)

For each exercise, build `sheet_inputs`. Sheety wants the outer key to be the singular sheet name, `"workout"`, even though the sheet tab may be plural. Inside it, the keys must match the sheet's column headers exactly, in lowercase camelCase if that is how the sheet is set up: `date`, `time`, `exercise`, `duration`, `calories`.

The exercise name comes from `exercise["name"]`; `.title()` capitalizes it. The duration is `exercise["duration_min"]`, and the calories are `exercise["nf_calories"]`.

POST `sheet_inputs` to the Sheety endpoint inside the loop, so every exercise gets its own row. If the POST is outside the loop, only the last exercise is saved.

Test it: Predict, then describe two exercises in one sentence. Do two new rows appear in the sheet?

## Stage 4: Authenticate with Sheety (TODOs 12–14)

Save your Sheety token. Make a separate headers dictionary for Sheety, `headers_sheety`, with the key `"Authorization"` and the value in the format the docs show, `Bearer YOUR_TOKEN`. Pass `headers=headers_sheety` to the Sheety POST.

Keep the two header dictionaries apart. The Nutrition API headers (`x-app-id`, `x-app-key`) belong only on the Nutrition request. Sending them to Sheety does not authenticate you there.

Test it: Predict, then run it. Does Sheety accept the row, instead of replying that authorization is missing?

## Stage 5: Move the secrets into environment variables (TODOs 15–18)

Import `os`. In the terminal, set the four values. In bash (Git Bash, Mac, Linux), that is `export APP_ID="your value"`, and the same for `API_KEY`, `SHEETY_ENDPOINT`, and `TOKEN`, with no spaces around `=`. In Windows PowerShell the equivalent is `$env:APP_ID="your value"`.

Then replace each hard-coded string with `os.environ.get("NAME")`. The argument is the name of the environment variable, in quotes: `os.environ.get("APP_ID")`. Passing the value itself, or a name that was never exported, returns `None`.

Environment variables belong to the terminal that set them. The VS Code Run button, or a freshly opened terminal, starts without your exports, so the values come back as `None`. Run the file from the same terminal where you set them. If Python says it cannot find `main.py` (Errno 2), the terminal is in the wrong folder: `cd workout-tracker` first.

Test it: Predict, then run `python main.py` from that same terminal, inside `workout-tracker`. Does a new row still show up, and are the secrets gone from `main.py`?

## Concepts used

- Nutrition API POST with `x-app-id` and `x-app-key` headers, a plain-English `query`, and `AGE` / `GENDER`
- Describe the workout in words; a bare number or narrow wording can return a generic "exercise"
- `response.json()` and looping over `result["exercises"]`
- One `datetime.now()`, formatted with `strftime("%d/%m/%Y")` and `strftime("%H:%M:%S")` to match the sheet
- `sheet_inputs` with the singular `"workout"` key and column names that match the sheet
- `.title()` on the exercise name, `duration_min`, and `nf_calories`
- The Sheety POST goes inside the loop so every exercise is saved
- Sheety Bearer auth in a separate `headers_sheety`; do not send the Nutrition API keys to Sheety
- `export NAME="value"` in bash, and `os.environ.get("NAME")` with the variable's name
- Exports only exist in the terminal that set them; run from `workout-tracker`
