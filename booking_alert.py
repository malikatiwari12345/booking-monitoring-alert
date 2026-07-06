import logging
import requests
import time

from bs4 import BeautifulSoup

from config import *
from utils import send_email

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

table = tables[0]

rows = table.find_all("tr")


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

    logging.info(
    f"Hour={hour} Success={success} Failed={failed}"
    )

    if failed >= FAILED_THRESHOLD:

        print("❌ Booking Failure High")

        logging.warning(
    f"ALERT -> Hour={hour} Failed={failed}"
    )

        subject = f"🚨 Booking Alert | Failed={failed} | Server={SERVER_NAME}"

        body = f"""
🚨 Booking Failure Alert

Server Name : {SERVER_NAME}

Hour : {hour}

Successful Booking : {success}

Failed Booking : {failed}

Threshold : {FAILED_THRESHOLD}

Status : ACTION REQUIRED

Please check Booking Dashboard immediately.
"""

        send_email(subject, body)

        print("📧 Alert Email Sent")

    else:

        print("✅ Booking is Healthy")

        logging.info(
    f"Healthy -> Hour={hour}"
)

print("\nFinished Successfully")