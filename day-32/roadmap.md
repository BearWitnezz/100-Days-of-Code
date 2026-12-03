# Day 32 Roadmap: Birthday Wisher

Follow the stages in order. Finish and test one stage before you start the next, and only build what that stage asks for.

Before you write a change or check a result, say what you think will happen, then run it.

This program checks whether today is someone's birthday, picks a random letter template, puts their name in it, and emails it to them. Only the month and day matter, not the year. `practice.py` is the earlier SMTP, datetime, and Monday-quote practice that this project builds on.

`main.py`, `birthdays.csv`, `quotes.txt`, and the letters in `letter_templates/` are in this folder.

## The big picture

```mermaid
flowchart TD
    start([Start]) --> setup["Import smtplib, datetime, random, and pandas, and save your email and app password"]
    setup --> today["Make a today tuple from now's month and day"]
    today --> load["Read birthdays.csv into a dictionary keyed by (month, day)"]
    load --> check{"Is today's tuple in the dictionary?"}
    check -->|no| stop([Stop])
    check -->|yes| letter["Pick a random letter file and read it"]
    letter --> swap["Replace [NAME] with the birthday person's name"]
    swap --> send["Email the letter to their address with a Subject line"]
    send --> done([Done])
```

**One stage at a time:** write a stage, run it, and make sure it works before you touch the next one. If something breaks, it is almost always in the stage you just wrote.

## Stage 1: Imports (TODO 1)

Import the four modules this project needs: `smtplib`, `datetime` as `dt`, `random`, and `pandas`.

Test it: Predict, then run the file. Does it start without an `ImportError`?

## Stage 2: Email and app password (TODO 2)

Save your test email and app password in variables at the top of the file. An app password is not your normal login password.

Test it: Predict, then print the email variable only (never the password). Does it show the address you meant to use?

## Stage 3: A birthday row for today (TODO 3)

Put your own name, a test email, and today's month and day in one row of `birthdays.csv`, so you can test without waiting a year.

Test it: Predict, then open `birthdays.csv`. Is there a row whose month and day match today?

## Stage 4: Today's month and day as a tuple (TODO 4)

Get the current date and time, then pull out the month and the day and store them together as a tuple. The year is not part of this comparison.

Test it: Predict, then print that tuple. Does it show today's month and day, in that order?

## Stage 5: A dictionary of birthdays (TODO 5)

Read `birthdays.csv` and turn it into a dictionary whose keys are `(month, day)` tuples and whose values are that person's row.

Test it: Predict, then print the dictionary. Is today's tuple one of the keys, and does that entry include a name and an email?

## Stage 6: A random letter (TODO 6)

If today's tuple is in the dictionary, pick a random letter file from `letter_templates` (`letter_1.txt` through `letter_3.txt`) and read the whole letter into a string.

Test it: Predict, then print the letter you loaded. Does it still contain the `[NAME]` placeholder, and if you run the program a few times, do you sometimes get a different letter?

## Stage 7: Swap in their name (TODO 7)

Replace `[NAME]` in the letter with the birthday person's actual name from the dictionary.

Test it: Predict, then print the letter again. Is `[NAME]` gone, and does their real name appear instead?

## Stage 8: Send the birthday email (TODO 8)

Still inside the same `if`, open an SMTP connection, secure it, log in, and send the letter to that person's email address with a Subject line.

Test it: Predict, then run it and check the test inbox (and spam). Did a "Happy Birthday!" email arrive, and is the name in the body correct?

## Concepts used

- `smtplib` and SMTP: opening a connection, `starttls()`, `login()`, and `sendmail()`
- A `with` block so the connection closes itself
- The `Subject:...` plus a blank line in the message string
- `datetime`: `now()`, `.month`, `.day`, and `.weekday()`
- Tuples as dictionary keys, and the `in` check
- Reading a CSV with pandas and turning rows into a lookup
- `random` to pick a letter (or, in `practice.py`, a quote)
- `with open(...)` and `.read()` / `.readlines()`
- `.replace()` to fill in `[NAME]`

`practice.py` uses the same email tools, then `weekday()` and `quotes.txt`, to send a quote when the day of the week matches.
