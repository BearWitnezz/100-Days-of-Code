# Day 36 Roadmap: Stock News Alert

Follow the stages in order. Finish and test one stage before you start the next, and only build what that stage asks for.

Before you write a change or check a result, say what you think will happen, then run it.

This program checks whether Tesla's closing price moved more than 5% between yesterday and the day before. If it did, it grabs the first 3 English news articles about Tesla Inc and sends each one as its own text with Twilio. On a trial account the text body has to be the template name `"sms_internal_alerts"`, so the formatted headline is printed in the terminal.

The files in `stock-news-normal-start/` (`main.py`) are in this folder.

## The big picture

```mermaid
flowchart TD
    start([Start]) --> stock["GET daily prices from Alpha Vantage with function=TIME_SERIES_DAILY and symbol=TSLA"]
    stock --> closes["List comprehension over Time Series (Daily) values: prices[0] is yesterday, prices[1] is the day before"]
    closes --> diff["abs difference, then percentage (not rounded yet)"]
    diff --> big{"percentage > 5?"}
    big -->|no| finish["Done, no news"]
    big -->|yes| news["GET NewsAPI with q=COMPANY_NAME and language=en"]
    news --> slice["three_articles = articles[:3]"]
    slice --> format["Format each article: stock, triangle, percentage, Headline, Brief"]
    format --> loop["For each formatted article, Twilio sends one message"]
    loop --> finish
```

**One stage at a time:** write a stage, run it, and make sure it works before you touch the next one. If something breaks, it is almost always in the stage you just wrote.

## Stage 1: Get the stock data (STEP 1)

Save the stock symbol and company name: `STOCK_NAME = "TSLA"` and `COMPANY_NAME = "Tesla Inc"`. The Alpha Vantage endpoint is `https://www.alphavantage.co/query`. Put the inputs in a params dictionary: `"function": "TIME_SERIES_DAILY"`, `"symbol": STOCK_NAME`, and `"apikey": STOCK_API`. GET it, call `raise_for_status()`, and save `stock_response.json()` as `stock_data`.

Alpha Vantage's free key is limited to 25 requests per day. When you hit that limit, the JSON comes back with an `"Information"` message instead of `"Time Series (Daily)"`, and looking up the time series raises `KeyError`. The docs also offer a `demo` key, but it only returns sample data for a fixed symbol, so it is not useful for checking Tesla.

Test it: Predict, then print `stock_data.keys()`. Do you see `"Time Series (Daily)"`, or an `"Information"` message about the daily limit?

## Stage 2: Yesterday and the day before (TODOs 1–2)

`"Time Series (Daily)"` is a dictionary keyed by date, newest first. Turn its values into a list with a list comprehension on the dictionary's `.items()`:

`prices = [value for (key, value) in stock_data["Time Series (Daily)"].items()]`

Then `yesterday_closing_price = prices[0]["4. close"]` and `day_before_closing_price = prices[1]["4. close"]`. Use two different names. If both closes are stored in `closing_price`, the second assignment overwrites the first. The prices come back as strings, so convert them with `float()` before you do math.

Test it: Predict, then print both closes. Are they two different prices, and is `prices[0]` the more recent day?

## Stage 3: Difference and percentage (TODOs 3–5)

`difference = float(yesterday_closing_price) - float(day_before_closing_price)`. A drop makes this negative, so use `total = abs(difference)` for the positive difference. Work out the percentage with `percentage = (total / float(yesterday_closing_price)) * 100`. Do not round it yet.

Also record the direction for the message later. If `difference > 0`, set `up_down = "🔺"`, otherwise `up_down = "🔻"`.

If `percentage > 5`, the stock moved enough to look up the news. Round only after this check, when you format the message (`round(percentage)` in the f-string). If you round first, a 5.4% move becomes 5 and fails `> 5`, so the news is skipped.

Rather than printing `"Get News"`, this is where Stage 4 goes.

Test it: Predict, then print `difference`, `total`, and `percentage`. Is `total` positive even when the price fell, and does the triangle match the direction?

## Stage 4: Get the first 3 news articles (TODOs 6–7)

The NewsAPI endpoint is `https://newsapi.org/v2/everything`. The params are `"apiKey": NEWS_API`, `"q": COMPANY_NAME`, and `"language": "en"`.

Set a flag before the check: `send_message = False`. Inside `if percentage > 5:`, fetch the news, save `articles = news_data["articles"]`, slice the first three with `three_articles = articles[:3]`, and set `send_message = True`.

Keep the later news loop inside that same `if`, or gate it with the flag. `three_articles` is only created inside `if percentage > 5`. If the loop sits outside and the move was 5% or less, using `three_articles` raises `NameError`.

Test it: Predict, then run it. If the percentage is 5 or less, does the program finish without a `NameError`? If it is over 5, do you have exactly 3 articles?

## Stage 5: Format the messages (TODO 8, optional formatting)

Build one formatted string per article with a list comprehension over the list `three_articles`:

```python
news = [f"{STOCK_NAME}: {up_down}{round(percentage)}%\nHeadline: {article['title']}\nBrief: {article['description']}" for article in three_articles]
```

Lists use `for article in three_articles`. Only dictionaries need `.items()`. If the f-string is missing the `{}` around `article['title']`, the text is printed literally instead of the headline. Inside a double-quoted f-string, use single quotes for the dictionary keys (`article['title']`). Reusing double quotes there is a `SyntaxError` on Python older than 3.12.

`\n` is a real line break when you `print()` one string. If you print the whole list, Python shows the list's representation, so you see the characters `\n` instead of new lines.

Test it: Predict, then `print()` each formatted article. Does each one show the stock, a triangle, the rounded percentage, then Headline and Brief on their own lines?

## Stage 6: Send one Twilio message per article (TODO 9)

Create the Twilio client once, outside the loop: `client = Client(account_sid, auth_token)`. Then loop over `news` and send one message per article with `client.messages.create(body=..., from_=..., to=...)`. The sender argument is `from_`, with an underscore, because `from` is a Python keyword.

A Twilio trial account cannot send a custom body. Error 572006 ("Invalid template name") means `body` has to be a predefined template, so use `body="sms_internal_alerts"`. Print each formatted article and `message.status`. `queued` is normal: Twilio accepted the message and is sending it.

Test it: Predict, then run it on a day the move is over 5%. Do you get three `queued` statuses, and do three texts arrive? The texts will be Twilio's template, and the headline and brief show in the terminal.

## Concepts used

- Alpha Vantage `TIME_SERIES_DAILY` with `function`, `symbol`, and `apikey`; free keys are limited to 25 requests a day, and hitting the limit returns an `"Information"` message that leads to `KeyError`
- A list comprehension on a dictionary's `.items()` to pull the daily price dictionaries, newest first
- `prices[0]["4. close"]` for yesterday and `prices[1]["4. close"]` for the day before; give them different variable names
- `float()` on string prices before math
- `abs()` for a positive difference
- Round the percentage only after the `> 5` check, when you format the message
- `🔺` when the difference is positive, `🔻` otherwise
- `articles[:3]` to keep the first 3 articles
- A list comprehension over a list (`for article in three_articles`), not `.items()`
- A flag (`send_message`) so code that uses a variable created inside an `if` does not raise `NameError`
- f-strings need `{}` around expressions; single quotes inside a double-quoted f-string for older Python
- `\n` shows literally when printing a list, but is a real newline when printing a string
- One Twilio `Client` created outside the loop, then one message per article; trial accounts use `body="sms_internal_alerts"`
