import smtplib
from email.mime.text import MIMEText
from config import *

import os
import csv

DATA_FILE = "data/last_success.txt"


def send_email(subject, body):

    msg = MIMEText(body)

    msg["Subject"] = subject
    msg["From"] = EMAIL_USER
    msg["To"] = EMAIL_TO

    server = smtplib.SMTP(SMTP_SERVER, SMTP_PORT)
    server.starttls()

    server.login(EMAIL_USER, EMAIL_PASSWORD)

    server.sendmail(
        EMAIL_USER,
        EMAIL_TO,
        msg.as_string()
    )

    server.quit()


def save_today_data(data):

    os.makedirs("data", exist_ok=True)

    with open(DATA_FILE, "w") as file:

        for hour, success in data.items():

            file.write(f"{hour},{success}\n")


def load_yesterday_data():

    if not os.path.exists(DATA_FILE):

        return {}

    yesterday = {}

    with open(DATA_FILE, "r") as file:

        for line in file:

            hour, success = line.strip().split(",")

            yesterday[int(hour)] = int(success)

    return yesterday


def save_csv_report(data):

    os.makedirs("reports", exist_ok=True)

    with open("reports/booking_report.csv", "w", newline="") as file:

        writer = csv.writer(file)

        writer.writerow([
            "Hour",
            "Yesterday",
            "Today",
            "Difference",
            "Failed",
            "Status"
        ])

        writer.writerows(data)