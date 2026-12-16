# TODO 1: NotificationManager __init__, load those 3 onto self (same as DataManager)
# TODO 2: send_emails(email_list, message), log in once, loop the list, send to each

# ==================== Imports ====================

import os
from dotenv import load_dotenv
from twilio.rest import Client
import smtplib

# ==================== Load Twilio Secrets ====================

load_dotenv()

TWILIO_SID = os.environ.get("TWILIO_SID")
TWILIO_AUTH_TOKEN = os.environ.get("TWILIO_AUTH_TOKEN")
TWILIO_VIRTUAL_NUMBER = os.environ.get("TWILIO_VIRTUAL_NUMBER")
TWILIO_VERIFIED_NUMBER =  os.environ.get("TWILIO_VERIFIED_NUMBER")

# ==================== NotificationManager Class ====================

class NotificationManager:
    #This class is responsible for sending notifications with the deal flight details.
    def __init__(self):
        self._smtp_address = os.environ.get("SMTP_ADDRESS")
        self._my_email = os.environ.get("MY_EMAIL")
        self._my_email_password = os.environ.get("MY_EMAIL_PASSWORD")

    def send_sms(self, message):
        client = Client(TWILIO_SID, TWILIO_AUTH_TOKEN)
        sent_message = client.messages.create(
        body="sms_internal_alerts",
        from_=TWILIO_VIRTUAL_NUMBER,
        to=TWILIO_VERIFIED_NUMBER,
    )

        print(sent_message.status)

    def send_emails(self, email_list, email_body):
        with smtplib.SMTP(self._smtp_address, port=587) as connection:
            connection.starttls()
            connection.login(user=self._my_email, password=self._my_email_password)
            for email in email_list:
                connection.sendmail(from_addr=self._my_email, to_addrs=email, msg=f"Subject:Low price alert!\n\n{email_body}")