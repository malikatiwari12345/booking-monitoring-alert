"""
====================================================
Booking Monitoring Alert - Utility Functions
====================================================

This module contains reusable utility functions for:

- Sending HTML Email
- Saving Today's Booking Data
- Loading Previous Booking Data
- Generating CSV Reports

Author : Malika Tiwari
Project : Booking Monitoring Alert
Version : 4.0
====================================================
"""

import os
import csv
import smtplib

from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.mime.base import MIMEBase
from email import encoders

from config import (
    SMTP_SERVER,
    SMTP_PORT,
    EMAIL_USER,
    EMAIL_PASSWORD,
    EMAIL_TO
)

# ============================================
# Create Required Folders
# ============================================

os.makedirs("data", exist_ok=True)
os.makedirs("reports", exist_ok=True)

DATA_FILE = "data/last_success.csv"

# ============================================
# Send Email
# ============================================

def send_email(subject, body):

    server = None

    try:

        msg = MIMEMultipart()

        msg["Subject"] = subject
        msg["From"] = EMAIL_USER
        msg["To"] = EMAIL_TO

        # ----------------------------------------
        # HTML Email
        # ----------------------------------------

        msg.attach(
            MIMEText(body, "html")
        )

        # ----------------------------------------
        # CSV Attachment
        # ----------------------------------------

        report_file = "reports/booking_report.csv"

        if os.path.exists(report_file):

            with open(report_file, "rb") as attachment:

                part = MIMEBase(
                    "application",
                    "octet-stream"
                )

                part.set_payload(
                    attachment.read()
                )

                encoders.encode_base64(part)

                part.add_header(
                    "Content-Disposition",
                    f'attachment; filename="{os.path.basename(report_file)}"'
                )

                msg.attach(part)

        # ----------------------------------------
        # Booking Trend Graph
        # ----------------------------------------

        graph_file = "reports/booking_trend.png"

        if os.path.exists(graph_file):

            with open(graph_file, "rb") as attachment:

                part = MIMEBase(
                    "application",
                    "octet-stream"
                )

                part.set_payload(
                    attachment.read()
                )

                encoders.encode_base64(part)

                part.add_header(
                    "Content-Disposition",
                    f'attachment; filename="{os.path.basename(graph_file)}"'
                )

                msg.attach(part)

        # ----------------------------------------
        # Log File
        # ----------------------------------------

        log_file = "booking.log"

        if os.path.exists(log_file):

            with open(log_file, "rb") as attachment:

                part = MIMEBase(
                    "application",
                    "octet-stream"
                )

                part.set_payload(
                    attachment.read()
                )

                encoders.encode_base64(part)

                part.add_header(
                    "Content-Disposition",
                    f'attachment; filename="{os.path.basename(log_file)}"'
                )

                msg.attach(part)

        # ----------------------------------------
        # SMTP Connection
        # ----------------------------------------

        server = smtplib.SMTP(
            SMTP_SERVER,
            SMTP_PORT
        )

        server.starttls()

        server.login(
            EMAIL_USER,
            EMAIL_PASSWORD
        )

        server.sendmail(
            EMAIL_USER,
            EMAIL_TO,
            msg.as_string()
        )

        print("✅ Email Sent Successfully")

    except Exception as error:

        print(f"❌ Email Error : {error}")

    finally:

        if server:

            server.quit()

            # ============================================
# Save Today's Success
# ============================================

def save_today_data(today_data):

    with open(DATA_FILE, "w", newline="") as file:

        writer = csv.writer(file)

        writer.writerow(
            [
                "Hour",
                "Success"
            ]
        )

        for hour in sorted(today_data.keys()):

            writer.writerow(
                [
                    hour,
                    today_data[hour]
                ]
            )

# ============================================
# Load Yesterday Success
# ============================================

def load_yesterday_data():

    yesterday = {}

    if not os.path.exists(DATA_FILE):

        return yesterday

    with open(DATA_FILE, "r") as file:

        reader = csv.reader(file)

        next(reader, None)

        for row in reader:

            try:

                hour = int(row[0])

                success = int(row[1])

                yesterday[hour] = success

            except Exception:

                pass

    return yesterday

# ============================================
# Save CSV Report
# ============================================

def save_csv_report(report):

    report_file = "reports/booking_report.csv"

    with open(
        report_file,
        "w",
        newline=""
    ) as file:

        writer = csv.writer(file)

        writer.writerow(
            [
                "Hour",
                "Yesterday",
                "Today",
                "Difference",
                "Failed",
                "Status"
            ]
        )

        writer.writerows(report)

    print("✅ CSV Report Generated Successfully")