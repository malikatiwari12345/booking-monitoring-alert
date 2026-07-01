import logging
import requests

from bs4 import BeautifulSoup

from config import *
from utils import send_email

logging.basicConfig(
    filename="booking.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)
# ====================================
# Dashboard URL
# ====================================

url = URL

response = requests.get(url, timeout=60, verify=False)

if response.status_code != 200:
    print("Website Down")
    exit()

# ====================================
# Parse HTML
# ====================================

soup = BeautifulSoup(response.text, "lxml")

table = soup.find_all("table")[0]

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

        hour = values[0]

        success = int(values[1])

        failed = int(float(values[2]))

    except (ValueError, IndexError):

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

        subject = f"Booking Alert | Failed Booking = {failed}"

        body = f"""
Booking Failure Alert

Hour : {hour}

Successful Booking : {success}

Failed Booking : {failed}

Please check Booking Dashboard.
"""

        send_email(subject, body)

        print("📧 Alert Email Sent")

    else:

        print("✅ Booking is Healthy")

        logging.info(
    f"Healthy -> Hour={hour}"
)

print("\nFinished Successfully")