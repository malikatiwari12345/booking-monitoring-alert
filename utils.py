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
Version : 4.1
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
    stage = "Email preparation"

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

        stage = "SMTP connection"

        server = smtplib.SMTP(
            SMTP_SERVER,
            SMTP_PORT,
            timeout=30
        )

        # ----------------------------------------
        # STARTTLS
        # ----------------------------------------

        stage = "STARTTLS"

        server.starttls()

        # ----------------------------------------
        # SMTP Authentication
        # ----------------------------------------

        stage = "SMTP authentication"

        server.login(
            EMAIL_USER,
            EMAIL_PASSWORD
        )

        # ----------------------------------------
        # Send Email
        # ----------------------------------------

        stage = "Sending email"

        server.sendmail(
            EMAIL_USER,
            EMAIL_TO,
            msg.as_string()
        )

        print("✅ Email Sent Successfully")

    except Exception as error:

        print(
            f"❌ Email Error during {stage}: "
            f"{type(error).__name__}: {error}"
        )

    finally:

        if server is not None:

            try:

                server.quit()

            except (smtplib.SMTPException, OSError):

                try:
                    server.close()

                except Exception:
                    pass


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

        for hour, success in today_data.items():

            writer.writerow(
                [
                    hour,
                    success
                ]
            )


# ============================================
# Load Previous Booking Data
# ============================================

def load_previous_data():

    previous_data = {}

    if not os.path.exists(DATA_FILE):
        return previous_data

    try:

        with open(DATA_FILE, "r", newline="") as file:

            reader = csv.DictReader(file)

            for row in reader:

                hour = row.get("Hour")
                success = row.get("Success")

                if hour is not None and success is not None:

                    previous_data[hour] = int(success)

    except (OSError, ValueError, csv.Error) as error:

        print(f"❌ Previous Data Error: {error}")

    return previous_data


# ============================================
# Generate CSV Report
# ============================================

def generate_csv_report(today_data):

    report_file = "reports/booking_report.csv"

    try:

        with open(report_file, "w", newline="") as file:

            writer = csv.writer(file)

            writer.writerow(
                [
                    "Hour",
                    "Success"
                ]
            )

            for hour, success in today_data.items():

                writer.writerow(
                    [
                        hour,
                        success
                    ]
                )

        print("✅ CSV Report Generated Successfully")

    except OSError as error:

        print(f"❌ CSV Report Error: {error}")
