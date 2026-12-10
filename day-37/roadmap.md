# Day 37 Roadmap: Habit Tracker

Follow the stages in order. Finish and test one stage before you start the next, and only build what that stage asks for.

Before you write a change or check a result, say what you think will happen, then run it.

This program talks to the Pixela API to track a habit on a graph. You create a Pixela user, create a graph, add a pixel for a day, then update or delete that pixel. Each action uses its own endpoint and its own data, and later requests prove who you are with the `X-USER-TOKEN` header.

The files in `habit-tracker/` (`main.py`) are in this folder.

## The big picture

```mermaid
flowchart TD
    start([Start]) --> createUser["POST user_params as json= to the Pixela users endpoint"]
    createUser --> createGraph["POST graph_config as json= with the X-USER-TOKEN header"]
    createGraph --> makeDate["today = datetime.now, then today.strftime percent-Y percent-m percent-d"]
    makeDate --> postPixel["POST pixel_data with date and quantity, both strings"]
    postPixel --> updatePixel["PUT new_pixel_data with only a new quantity"]
    updatePixel --> deletePixel["DELETE the same pixel endpoint with only the headers"]
    deletePixel --> finish["Print response.text to read Pixela's message"]
```

**One stage at a time:** write a stage, run it, and make sure it works before you touch the next one. If something breaks, it is almost always in the stage you just wrote.

## Stage 1: Create the user (TODOs 1–4)

Save the Pixela users endpoint, `https://pixe.la/v1/users`. Make a `user_params` dictionary with the 4 keys the docs list: `token`, `username`, `agreeTermsOfService`, and `notMinor`. Send it with `requests.post(url=pixela_endpoint, json=user_params)`. `json=` sends the dictionary as JSON in the request body. `params=` would put it in the URL instead, which is not what this endpoint wants.

Print `response.text` to read Pixela's message. `print(response)` only shows something like `<Response [200]>`.

Pixela usernames must be lowercase letters, numbers, or hyphens, and they must start with a letter. Then move your username and token into constants at the top. Once the user exists, comment out this POST so running the file again does not try to create the user a second time.

Test it: Predict, then run it. Does `response.text` say the user was created? If it complains about the username, check the lowercase and "starts with a letter" rules.

## Stage 2: Create the graph (TODOs 5–8)

Build `graph_endpoint` with an f-string: the users endpoint, then your username, then `/graphs`. The username goes in as `{USERNAME}`, with braces, so the value is inserted rather than the word USERNAME.

Make `graph_config` with `id`, `name`, `unit`, `type`, and `color`. Copy the color name from the Pixela docs. `type` is `int` or `float`, and later quantities have to match that type.

Pixela wants the token in a header, not in the URL. Make a `headers` dictionary whose key is `X-USER-TOKEN`, then `requests.post(url=graph_endpoint, json=graph_config, headers=headers)`. Headers are safer than query parameters because query strings are more often saved in logs and browser history.

Add a `GRAPH_ID` constant, then comment out the create-graph POST once the graph exists.

Test it: Predict, then print `response.text`. Does it say the graph was created? Open your Pixela graph page and check that the graph is there.

## Stage 3: Post a pixel (TODOs 9–11)

Build `pixel_creation_endpoint` with an f-string: the users endpoint, username, `graphs`, and the graph id. This is a different address from the users endpoint and from the graph-creation endpoint. Match the endpoint and the data to the action: posting a pixel uses `pixel_creation_endpoint` with `pixel_data`, not `pixela_endpoint` or `graph_endpoint`, and not `user_params`.

Make `pixel_data` with `date` and `quantity`. The docs want both as strings. The date format is `yyyyMMdd`, with no dashes, for example `"20261208"`. For now you can type the date yourself. If `quantity` is a number instead of a string, or the date has dashes, Pixela rejects it.

POST with `json=pixel_data` and the same `headers`, then print `response.text`.

Test it: Predict, then run it. Does the message say the pixel was added, and does a square show up on the graph?

## Stage 4: Automate the date (TODOs 11–13)

Import the `datetime` class from the `datetime` module. Save today's date with `datetime.now()`. Format it for Pixela with `strftime`: `%Y` is the 4-digit year, `%m` is the month, `%d` is the day. `"%Y%m%d"` gives `20261209` with no dashes. Other useful codes: `%a` is the short weekday name, `%B` is the full month name.

Set `pixel_data["date"]` to that formatted string. To use a different day, build a custom date with `datetime(year=2026, month=12, day=8)` and format that the same way. `datetime.now()` is today; `datetime(year=..., month=..., day=...)` is the day you choose.

Put the `strftime(...)` call inside `{}` when it is part of an f-string URL. Without the braces, the words `today.strftime` are literal text in the URL. Do not put quote marks around the date inside the f-string either, or the quotes become part of the URL.

Test it: Predict, then print `today.strftime("%Y%m%d")`. Is it 8 digits, with no dashes and no quote marks?

## Stage 5: Update a pixel (TODOs 14–15)

Build `update_endpoint`: the pixel-creation endpoint, then a slash, then the date you want to change, formatted with `strftime`. The date is inside the URL, so the expression has to be in `{}`.

Make `new_pixel_data` with only a new `"quantity"`, as a string. Send it with `requests.put`, not `post`, and pass the same `headers`. Print `response.text`.

Test it: Predict, then run it. Does the message say the pixel was updated, and did that day's square change?

## Stage 6: Delete a pixel (TODO 16)

Build `delete_endpoint`. It is the same address as the update endpoint: the pixel endpoint plus the date. Send `requests.delete` with only the headers, no `json=`. Print `response.text`.

Test it: Predict, then run it. Does the message say the pixel was deleted, and is that day's square gone?

## Stage 7: Optional input for the quantity

Instead of a hard-coded quantity, you can ask with `input()`. `input()` always returns a string, which is what Pixela wants for `quantity`. If you need to check it is a number, convert it, then turn it back into a string before you put it in the dictionary. Match `int` or `float` to the graph's `type`.

Test it: Predict, then run it and type a quantity. Does the pixel use the number you typed?

## Concepts used

- `requests.post`, `requests.put`, and `requests.delete`; POST creates, PUT updates, DELETE removes
- `json=` sends a dictionary as the JSON body; `params=` puts it in the URL
- `headers={"X-USER-TOKEN": TOKEN}` authenticates later Pixela requests; headers are safer than query parameters
- `print(response)` shows only `<Response [200]>`; `response.text` shows Pixela's message
- Build endpoints with f-strings, and put every expression, including `strftime(...)`, inside `{}`
- Quote marks typed inside an f-string URL become literal characters in the URL
- Match the endpoint and the data to the action: users, graphs, and pixels are different endpoints
- `strftime` codes: `%Y`, `%m`, `%d`, plus `%a` and `%B`
- `datetime.now()` is today; `datetime(year=..., month=..., day=...)` is a chosen day
- Pixela `date` and `quantity` are strings; the graph `type` is `int` or `float`
- Pixela usernames: lowercase letters, numbers, or hyphens, starting with a letter
- Optional `input()` for the quantity, which already returns a string
