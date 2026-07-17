# File Explanation

---

# 1. booking_alert.py

## Purpose

This is the main entry point of the application.

It controls the complete booking monitoring workflow.

## Responsibilities

- Start the application
- Fetch dashboard
- Parse booking data
- Compare bookings
- Save booking history
- Generate reports
- Generate graph
- Send email alerts
- Write logs

---

# 2. config.py

## Purpose

Loads all configuration values from the .env file.

## Responsibilities

- Dashboard URL
- SMTP Settings
- Alert Threshold
- Timeout
- Retry Count
- Server Name
- Tenant ID

---

# 3. utils.py

## Purpose

Contains reusable helper functions.

## Responsibilities

- Send Email
- Save CSV Report
- Save Today's Data
- Load Yesterday's Data

---

# 4. database.py

## Purpose

Handles SQLite Database operations.

## Responsibilities

- Create Database
- Create Table
- Save Booking History
- Update Existing Records

---

# 5. graph.py

## Purpose

Generates booking trend graphs.

## Responsibilities

- Read booking data
- Create graph using Matplotlib
- Save PNG image

---

# 6. report.py

## Purpose

Displays booking summary in terminal.

## Responsibilities

- Healthy Report
- Alert Report
- Success Rate
- Failed Booking Summary

---

# 7. email_template.py

## Purpose

Creates professional HTML email.

## Responsibilities

- HTML Layout
- Alert Information
- Booking Summary
- Color Formatting

---

# 8. logger.py

## Purpose

Stores application logs.

## Responsibilities

- Info Logs
- Error Logs
- Warning Logs
- Execution Logs

---

# Project Flow

booking_alert.py

↓

config.py

↓

Dashboard

↓

BeautifulSoup

↓

database.py

↓

utils.py

↓

graph.py

↓

email_template.py

↓

logger.py

↓

END

---

# Interview Questions

Q1. Which is the main file?

Answer:
booking_alert.py

---

Q2. Which file loads configuration?

Answer:
config.py

---

Q3. Which file sends email?

Answer:
utils.py

---

Q4. Which file creates graph?

Answer:
graph.py

---

Q5. Which file handles database?

Answer:
database.py

---

# Quick Summary

Every file has a separate responsibility. This modular architecture makes the project easy to maintain, debug, and extend.