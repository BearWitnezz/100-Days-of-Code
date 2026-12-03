# TODO 1: Import the modules you'll need (smtplib, datetime as dt, random, pandas)
# TODO 2: Save your test email and app password in variables
# TODO 3: Put your own name, test email, and today's month/day in one row of birthdays.csv
# TODO 4: Get today's month and day as a tuple
# TODO 5: Read birthdays.csv and turn it into a dictionary with (month, day) as each key
# TODO 6: If today's tuple is in the dictionary, pick a random letter file and read it
# TODO 7: Swap [NAME] in the letter for the birthday person's name
# TODO 8: Email that letter to their address with a Subject line

import smtplib
import datetime as dt
import random
import pandas

MY_EMAIL = "YOUR_EMAIL@gmail.com"
MY_PASSWORD = "YOUR_APP_PASSWORD"

now = dt.datetime.now()
today = (now.month, now.day)

data = pandas.read_csv("birthdays.csv")
birthdays_dict = {(data_row.month, data_row.day): data_row for (index, data_row) in data.iterrows()}

if today in birthdays_dict:
    birthday_person = birthdays_dict[today]
    birthday_person_email = birthday_person["email"]
    file_path = f"./letter_templates/letter_{random.randint(1,3)}.txt"
    with open(file_path) as letter_file:
        contents = letter_file.read()
        contents = contents.replace("[NAME]", birthday_person["name"])
    with smtplib.SMTP("smtp.gmail.com", port=587) as connection:
        connection.starttls()
        connection.login(user=MY_EMAIL, password=MY_PASSWORD)
        connection.sendmail(from_addr=MY_EMAIL, to_addrs=birthday_person_email, msg=f"Subject:Happy Birthday!\n\n{contents}")