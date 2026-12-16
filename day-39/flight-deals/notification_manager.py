# TODO 1: Import os, load_dotenv and Client from twilio.rest, then call load_dotenv()
#   and save TWILIO_SID, TWILIO_AUTH_TOKEN, TWILIO_VIRTUAL_NUMBER and TWILIO_VERIFIED_NUMBER
#   into variables with os.environ.get().
#   Nudge: look at the top of data_manager.py for how you loaded SHEETY_USERNAME.
# TODO 2: Add a method send_sms(self, message) that sends `message` as a text
#   from your Twilio virtual number to your verified number.
#   Nudge: it's the same Client and client.messages.create(...) you used in Day 35,
#   just using the TWILIO_... variables above.

# ==================== Imports ====================

import os
from dotenv import load_dotenv
from twilio.rest import Client

# ==================== Load Twilio Secrets ====================

load_dotenv()

TWILIO_SID = os.environ.get("TWILIO_SID")
TWILIO_AUTH_TOKEN = os.environ.get("TWILIO_AUTH_TOKEN")
TWILIO_VIRTUAL_NUMBER = os.environ.get("TWILIO_VIRTUAL_NUMBER")
TWILIO_VERIFIED_NUMBER =  os.environ.get("TWILIO_VERIFIED_NUMBER")

# ==================== NotificationManager Class ====================

class NotificationManager:
    #This class is responsible for sending notifications with the deal flight details.
    def send_sms(self, message):
        client = Client(TWILIO_SID, TWILIO_AUTH_TOKEN)
        sent_message = client.messages.create(
        body="sms_internal_alerts",
        from_=TWILIO_VIRTUAL_NUMBER,
        to=TWILIO_VERIFIED_NUMBER,
    )

        print(sent_message.status)