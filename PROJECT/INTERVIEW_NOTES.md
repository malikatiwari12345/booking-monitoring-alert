# 🎤 INTERVIEW NOTES

# Project Name

Booking Monitoring Alert

---

# Project Introduction

Booking Monitoring Alert is a Python automation project that monitors the Yatra Booking Dashboard.

The application collects booking statistics, compares today's booking data with yesterday's data, generates CSV reports, and automatically sends professional HTML email alerts whenever booking failures or booking drops exceed the configured threshold.

The project also demonstrates DevOps concepts such as Docker, Docker Compose, Jenkins Pipeline, Logging, and Environment Variables.

---

# Problem Statement

Manual monitoring of booking dashboards is time-consuming and error-prone.

This project automates the monitoring process and immediately notifies the support team whenever abnormal booking activity is detected.

---

# Technologies Used

- Python 3
- Requests
- BeautifulSoup
- SMTP
- HTML Email
- Logging
- CSV
- Docker
- Docker Compose
- Jenkins
- Git
- GitHub
- Linux

---

# Project Workflow

1. Fetch dashboard data.
2. Parse HTML table.
3. Read booking success and failed count.
4. Compare today's data with yesterday.
5. Detect booking drop.
6. Detect failed booking threshold.
7. Generate CSV report.
8. Send HTML email alert.
9. Save logs.
10. Save today's data for future comparison.

---

# Major Python Concepts Used

- Functions
- Modules
- Exception Handling
- Loops
- Dictionaries
- Lists
- File Handling
- Logging
- Environment Variables
- SMTP
- CSV
- Requests Library
- BeautifulSoup

---

# DevOps Concepts Used

- Docker
- Docker Compose
- Jenkins Pipeline
- Environment Variables
- Linux
- Automation
- Monitoring
- Logging

---

# Interview Questions

## Q1. Why did you create this project?

To automate booking monitoring and reduce manual effort.

---

## Q2. Why did you use Python?

Python is simple, powerful, and widely used for automation and DevOps scripting.

---

## Q3. Why BeautifulSoup?

To parse HTML data from the dashboard.

---

## Q4. Why Logging?

To record application activity for monitoring and troubleshooting.

---

## Q5. Why Docker?

To package the application and run it consistently across different environments.

---

## Q6. Why Docker Compose?

To manage application configuration and volumes easily.

---

## Q7. Why Jenkins?

To automate build and deployment using CI/CD pipelines.

---

## Q8. Why Environment Variables?

To keep sensitive information like email credentials outside the source code.

---

## Q9. What happens when booking drops?

The script compares today's booking count with yesterday's data. If the configured threshold is exceeded, it sends an HTML email alert.

---

## Q10. What reports are generated?

- CSV Report
- Log File
- Previous Day Booking Data

---

# Challenges Faced

- SMTP authentication
- HTML email formatting
- Docker configuration
- Jenkins pipeline setup
- Exception handling
- Logging improvements

---

# Future Improvements

- Grafana Dashboard
- Prometheus Monitoring
- Slack Notifications
- Microsoft Teams Notifications
- Kubernetes Deployment

---

# Interview Summary

This project demonstrates real-world Python scripting, automation, monitoring, Docker, Jenkins, logging, and DevOps best practices.




2-Minute Interview Introduction

Project Name: Booking Monitoring Alert System

"Is project ko maine Python me develop kiya hai. Iska purpose booking dashboard ko automatically monitor karna hai.

Application dashboard se booking data fetch karti hai using HTTP requests aur BeautifulSoup ki help se HTML parse karti hai.

Uske baad current booking ko yesterday aur last week ke data se compare karti hai.

Agar booking threshold se niche chali jaye ya failed bookings increase ho jaye, to system automatically HTML email alert send karta hai.

Email ke saath CSV report, booking trend graph aur log file bhi attach hoti hai.

Project me SQLite database use kiya gaya hai booking history maintain karne ke liye.

Deployment aur automation ke liye maine Docker, Docker Compose aur Jenkins Pipeline use kiya hai.

Configuration ke liye .env file use ki gayi hai aur logging ke liye Python logging module."