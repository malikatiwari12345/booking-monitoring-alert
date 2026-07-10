import logging 
import requests
import time
import os

from bs4 import BeautifulSoup

os.makedirs("logs", exist_ok=True)

from config import *
from utils import (
    send_email,
    save_today_data,
    load_yesterday_data,
    save_csv_report
)
today_data = {}
yesterday_data = load_yesterday_data()

logging.basicConfig(
    filename="logs/booking.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)
# ====================================
# Dashboard URL
# ====================================

url = URL
response = None

for attempt in range(RETRY_COUNT):
    try:
        response = requests.get(
    url,
    timeout=REQUEST_TIMEOUT,
    verify=False
)

    except requests.exceptions.RequestException as e:
        print(f"Attempt {attempt+1} Failed: {e}")
        logging.error(f"Attempt {attempt+1} Failed: {e}")

        if attempt < RETRY_COUNT - 1:
            print("Retrying in 5 seconds...")
            time.sleep(5)
        else:
            print(f"❌ All {RETRY_COUNT} attempts failed.")
            exit()

if response.status_code != 200:
    print(f"❌ Website Down - Status Code: {response.status_code}")
    logging.error(f"Website Down - Status Code: {response.status_code}")
    exit()

# ====================================
# Parse HTML
# ====================================

soup = BeautifulSoup(response.text, "lxml")

tables = soup.find_all("table")

if not tables:
    print("❌ No table found.")
    logging.error("No table found in HTML.")
    exit()

table = soup.find_all("table")[0]

rows = table.find_all("tr")

today_data = {}

report_data = []

yesterday_data = load_yesterday_data()

print("=" * 70)
print("Booking Monitoring")

logging.info("Booking Monitoring Started")
print("=" * 70)

# ====================================
# Read Data
# ====================================

for row in rows:

    cols = row.find_all(["td", "th"])
    values = [col.get_text(strip=True) for col in cols]

    if not values:
        continue

    if values[0] == "HOUR":
        continue

    if values[0] == "Total":
        continue

    if not values[0].isdigit():
        continue

    try:
        hour = int(values[0])
        success = int(values[1])
        failed = int(float(values[2]))
    except (ValueError, IndexError):
        continue

    if hour < 0 or hour > 23:
        continue

    print("\n" + "-" * 35)
    print("Hour    :", hour)
    print("Success :", success)
    print("Failed  :", failed)

    today_data[hour] = success

# Compare with yesterday

    if hour in yesterday_data:
        yesterday_success = yesterday_data[hour]
        difference = yesterday_success - success
    else:
        yesterday_success = "N/A"
        difference = "N/A"

    print("Yesterday :", yesterday_success)
    print("Today     :", success)
    print("Difference:", difference)

    status = "Alert" if failed >= FAILED_THRESHOLD else "Healthy"

    report_data.append([
        hour,
        yesterday_success,
        success,
        difference,
        failed,
        status
    ])

if difference != "N/A" and difference >= BOOKING_DROP_THRESHOLD:
    
    print("📉 Booking Drop Detected")
    
    subject = f"📉 Booking Drop Alert | Hour {hour}"

    body = f"""
📉 Booking Drop Alert

Server Name : {SERVER_NAME}

Hour : {hour}

Yesterday Success : {yesterday_success}

Today Success : {success}

Booking Dropped By : {difference}

Threshold : {BOOKING_DROP_THRESHOLD}

Please check Booking Dashboard.
"""

try:
        send_email(subject, body)
        print("📧 Booking Drop Email Sent")

except Exception as e:
        print("❌ Booking Drop Email Error:", e)
        
save_today_data(today_data)
save_csv_report(report_data)

print("\nFinished Successfully")