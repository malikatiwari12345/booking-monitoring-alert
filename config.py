from dotenv import load_dotenv
import os

# Load .env file
load_dotenv()

# Dashboard URL
URL = "https://stats.yatra.com/cgi-bin/stats/nimble2/mybooking_air_newsite_nimble_dom.pl?tenantId=ALL"

# Booking Alert Threshold
FAILED_THRESHOLD = int(os.getenv("FAILED_THRESHOLD", "3"))
BOOKING_DROP_THRESHOLD = int(os.getenv("BOOKING_DROP_THRESHOLD", "20"))

# Email Configuration
SMTP_SERVER = os.getenv("SMTP_SERVER")
SMTP_PORT = int(os.getenv("SMTP_PORT", "587"))

EMAIL_USER = os.getenv("EMAIL_USER")
EMAIL_PASSWORD = os.getenv("EMAIL_PASSWORD")
EMAIL_TO = os.getenv("EMAIL_TO")    

RETRY_COUNT = 3
REQUEST_TIMEOUT = 60
SERVER_NAME = os.getenv("HOSTNAME", "Booking-Server")