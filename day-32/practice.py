# TODO 1: Import smtplib and save your test email + app password in variables
# TODO 2: Open a connection to your provider's SMTP server (Gmail: smtp.gmail.com) and secure it
# TODO 3: Log in, then send yourself an email to your second test account
# TODO 4: Add a Subject line and a body to the message
# TODO 5: Switch to a "with" block so the connection closes itself
# TODO 6: Import datetime as dt and save the current date and time in a variable
# TODO 7: Pull out the year (and month or day) and check its type
# TODO 8: Print which day of the week it is as a number
# TODO 9: Create your own datetime object for your birthday
# TODO 10: Check today's weekday, and only go on if it matches today's number (Wednesday is 2) while testing
# TODO 11: Read quotes.txt into a list and pick one random quote
# TODO 12: Email that quote to yourself with a Subject line

import smtplib

MY_EMAIL = "YOUR_EMAIL@gmail.com"
MY_PASSWORD = "YOUR_APP_PASSWORD"

# date_of_birth = dt.datetime(year=2001 , month=5 , day=12, hour=6)
# print(date_of_birth)

import datetime as dt
import random

now = dt.datetime.now()
# year = now.year
# month = now.month
day_of_week = now.weekday()
# print(day_of_week)

if day_of_week == 2:
    with open("quotes.txt") as quote_file:
        all_quotes = quote_file.readlines()
        random_quote = random.choice(all_quotes)

    with smtplib.SMTP("smtp.gmail.com", port=587) as connection:
        connection.starttls()
        connection.login(user=MY_EMAIL, password=MY_PASSWORD)
        connection.sendmail(from_addr=MY_EMAIL, to_addrs="YOUR_EMAIL@gmail.com", msg=f"Subject:Quote of the Day\n\n{random_quote}")