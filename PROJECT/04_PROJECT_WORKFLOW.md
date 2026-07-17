# Booking Monitoring Alert - Complete Workflow

---

# End-to-End Workflow

## Step 1

User starts the application.

Command:

python3 booking_alert.py

↓

## Step 2

booking_alert.py starts execution.

↓

## Step 3

config.py loads configuration values from the .env file.

Loaded values:

- Dashboard URL
- SMTP Server
- SMTP Port
- Email ID
- Password
- Alert Threshold
- Retry Count

↓

## Step 4

Database is initialized.

database.py

- Creates SQLite Database (if not exists)
- Creates booking_history table

↓

## Step 5

Application sends HTTP request to Booking Dashboard.

requests.get()

↓

## Step 6

Dashboard HTML is received.

↓

## Step 7

BeautifulSoup parses HTML.

Booking table is extracted.

↓

## Step 8

Booking data is converted into Python Dictionary.

Example:

{
  0: {"success":123,"failed":0},
  1: {"success":52,"failed":1}
}

↓

## Step 9

Current booking is compared with yesterday's booking.

↓

## Step 10

Booking history is stored in SQLite Database.

↓

## Step 11

CSV Report is generated.

reports/booking_report.csv

↓

## Step 12

Booking Trend Graph is generated.

reports/booking_trend.png

↓

## Step 13

HTML Email is created.

↓

## Step 14

If Alert Found

↓

Send Email

Else

No Email

↓

## Step 15

Logs are written.

booking.log

↓

## Step 16

Program exits successfully.

---

# Complete Flow Diagram

User

↓

booking_alert.py

↓

config.py

↓

Dashboard

↓

BeautifulSoup

↓

Booking Dictionary

↓

SQLite Database

↓

CSV Report

↓

Graph

↓

HTML Email

↓

SMTP

↓

User

---

# Output Files Generated

database/

booking.db

reports/

booking_report.csv

booking_trend.png

logs/

booking.log

---

# Interview Questions

Q1. What happens when you run booking_alert.py?

Q2. Explain the complete workflow.

Q3. Where is booking data stored?

Q4. At what stage is email sent?

Q5. When is graph generated?

---

# Quick Summary

The application follows a sequential workflow where configuration is loaded, dashboard data is fetched and parsed, booking comparison is performed, reports and graphs are generated, database is updated, and email alerts are sent if any abnormal booking activity is detected.