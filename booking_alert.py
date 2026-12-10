"""
====================================================
Booking Monitoring Alert - Main Application
====================================================

Author  : Malika Tiwari
Project : Booking Monitoring Alert
Version : 2.1
====================================================
"""

"""
====================================================
Booking Monitoring Alert
====================================================

Author  : Malika Tiwari
Version : 3.0
====================================================
"""

import time
import requests

from bs4 import BeautifulSoup

from config import (
    URL,
    RETRY_COUNT,
    REQUEST_TIMEOUT,
    BOOKING_DROP_THRESHOLD,
    FAILED_THRESHOLD,
    SERVER_NAME,
    TENANT_ID
)

from utils import (
    send_email,
    save_today_data,
    load_yesterday_data,
    save_csv_report
)

from logger import logger
from report import generate_report
from email_template import create_email_template
from graph import generate_booking_graph
from database import (
    create_database,
    save_booking_history
)



# =====================================================
# Fetch Dashboard
# =====================================================

def fetch_dashboard():

    for attempt in range(RETRY_COUNT):

        try:

            logger.info(
                f"Connecting Dashboard (Attempt {attempt+1})"
            )

            response = requests.get(
                URL,
                timeout=REQUEST_TIMEOUT,
                verify=False
            )

            print("Status Code:", response.status_code)
            print("Final URL:", response.url)

            if response.status_code == 200:

                logger.info("Dashboard Connected")

                return response.text

        except Exception as error:

             print("=" * 60)
             print("Dashboard Fetch Failed")
             print("Actual Error :", error)
             print("=" * 60)

             logger.error(error)

             time.sleep(5)

    return None


# =====================================================
# Parse Dashboard
# =====================================================

def parse_dashboard(html):

    soup = BeautifulSoup(
        html,
        "lxml"
    )

    tables = soup.find_all("table")

    if len(tables) == 0:

        logger.error("No Table Found")

        return None, None

    booking_table = tables[1]

    print("\n========== DASHBOARD RAW TABLE ==========")
    print(booking_table.get_text(" | ", strip=True))
    print("=========================================")

    rows = booking_table.find_all("tr")

    summary = {}

    booking_data = {}

    for row in rows:

        cols = row.find_all(
            ["td", "th"]
        )

        values = [
            col.get_text(strip=True)
            for col in cols
        ]

        if not values:
            continue

        if values[0] == "HOUR":
            continue

        if values[0] == "Total":

            summary = {

                "today_success": int(values[1]),

                "today_failed": int(values[2]),

                "yesterday_success": int(values[3]),

                "last_week_success": int(values[4])

            }

            continue

        if not values[0].isdigit():
            continue

        hour = int(values[0])

        if hour > 23:
            continue

        # Skip incomplete rows
        if (
            len(values) < 3
            or values[1] == ""
            or values[2] == ""
        ):
            continue

        booking_data[hour] = {

            "success": int(values[1]),

            "failed": int(float(values[2]))

        }

    # ==========================================
    # Print Parsed Data (Only Once)
    # ==========================================

    print("\n========== PARSED BOOKING DATA ==========")

    for hour in sorted(booking_data.keys()):

        print(
            f"Hour {hour:02} -> "
            f"Success={booking_data[hour]['success']} | "
            f"Failed={booking_data[hour]['failed']}"
        )

    print("=========================================\n")

    return summary, booking_data


# =====================================================
# Booking Monitoring
# =====================================================

def monitor_booking(summary, booking_data):

    yesterday = load_yesterday_data()

    report_status = "🟢 HEALTHY"

    report_reason = (
        "Today's booking is equal or better than yesterday."
    )

    alert_details = None

    csv_rows = []

    for hour in sorted(booking_data.keys()):

        success = booking_data[hour]["success"]

        failed = booking_data[hour]["failed"]

        yesterday_success = yesterday.get(
            hour,
            success
        )

        difference = yesterday_success - success

        status = "Healthy"

        if difference >= BOOKING_DROP_THRESHOLD:

            status = "Booking Drop"

            report_status = "🔴 ALERT"

            report_reason = (
                f"Booking dropped by "
                f"{difference} bookings "
                f"at Hour {hour}"
            )

            alert_details = {

                "hour": hour,

                "yesterday": yesterday_success,

                "today": success,

                "difference": difference,

                "failed": failed

            }

        elif failed >= FAILED_THRESHOLD:

            status = "High Failure"

            report_status = "🔴 ALERT"

            report_reason = (
                f"Failed booking reached "
                f"{failed} at Hour {hour}"
            )

            alert_details = {

                "hour": hour,

                "yesterday": yesterday_success,

                "today": success,

                "difference": difference,

                "failed": failed

            }

        csv_rows.append([
            hour,
            yesterday_success,
            success,
            difference,
            failed,
            status
        ])

        print(
            f"{hour:02} | "
            f"Yesterday={yesterday_success} | "
            f"Today={success} | "
            f"Failed={failed} | "
            f"{status}"
        )

    # =========================================
    # Run Only Once (After Loop)
    # =========================================

    save_csv_report(csv_rows)

    save_today_data(
        {
            hour: values["success"]
            for hour, values in booking_data.items()
        }
    )

    generate_booking_graph(booking_data)

    logger.info("CSV Report Generated")

    return (
        report_status,
        report_reason,
        alert_details
    )


# =====================================================
# Main
# =====================================================

def main():

    create_database()

    print("\n🚀 Booking Monitoring Started\n")

    logger.info(
        "Booking Monitoring Started"
    )

    html = fetch_dashboard()

    if html is None:

        print("❌ Dashboard Not Reachable")

        logger.error(
            "Dashboard Down"
        )

        return

    summary, booking_data = parse_dashboard(html)
    save_booking_history(booking_data)

    if not summary:

        print("❌ Summary Not Found")

        return

    if not booking_data:

        print("❌ Booking Data Not Found")

        return

    (
        report_status,
        report_reason,
        alert_details
    ) = monitor_booking(
        summary,
        booking_data
    )

    # Terminal Report
    generate_report(
        summary,
        report_status,
        report_reason
    )

    # HTML Email
    email_body = create_email_template(
        summary,
        report_status,
        report_reason,
        TENANT_ID,
        SERVER_NAME,
        alert_details
    )

    subject = (
        f"{report_status} | "
        f"Booking Monitoring Report | "
        f"{TENANT_ID}"
    )

# Send only when alert occurs
    if report_status == "🔴 ALERT":

        send_email(
            subject,
            email_body
        )

        logger.info(
            "Alert Email Sent"
        )

        print(
            "\n📧 Alert Email Sent Successfully\n"
        )

    else:

        print(
            "\n✅ System Healthy - No Email Sent\n"
        )

        logger.info(
            "Healthy Report"
        )

    print(
        "✅ Monitoring Completed Successfully"
    )

    logger.info(
        "Monitoring Completed"
    )


# =====================================================
# Run
# =====================================================

if __name__ == "__main__":
 
    main()
