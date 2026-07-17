# Booking Monitoring Alert System Architecture

---

# High Level Architecture

                 +------------------+
                 |  Booking Dashboard |
                 +------------------+
                           |
                           |
                    HTTP Request
                           |
                           ▼
                booking_alert.py
                           |
        ---------------------------------
        |        |        |             |
        ▼        ▼        ▼             ▼
   config.py  database.py  utils.py  logger.py
        |          |           |          |
        ▼          ▼           ▼          ▼
     .env      SQLite DB    Email/CSV   Logs
                           Report/Graph
                                |
                                ▼
                           SMTP Server
                                |
                                ▼
                           End User

---

# Complete Project Flow

1. Project starts from booking_alert.py

2. Configuration is loaded from .env using config.py

3. Dashboard URL is accessed using requests library.

4. BeautifulSoup parses the HTML dashboard.

5. Booking data is extracted.

6. Current booking is compared with yesterday's booking.

7. Booking history is stored in SQLite Database.

8. CSV report is generated.

9. Booking trend graph is generated.

10. HTML Email is created.

11. If booking drops or failures exceed threshold:
    - Alert Email is sent.

12. Log file is updated.

13. Program exits.

---

# Modules Used

booking_alert.py

Main controller of the application.

---

config.py

Loads all configuration values.

---

database.py

Stores booking history inside SQLite Database.

---

utils.py

Contains helper functions like:

- Email
- CSV
- Save data
- Load data

---

graph.py

Creates booking trend graph.

---

report.py

Generates terminal report.

---

email_template.py

Creates professional HTML Email.

---

logger.py

Maintains application logs.

---

# Data Flow

Dashboard

↓

Booking Parser

↓

Booking Comparison

↓

SQLite Database

↓

CSV Report

↓

Booking Graph

↓

HTML Email

↓

SMTP

↓

User

---

# Advantages

- Fully Automated

- Easy Monitoring

- Historical Data Tracking

- Professional Reporting

- Production Ready

- Docker Compatible

- Jenkins Compatible

---

# Interview Questions

Q1. What is the architecture of your project?

Q2. Why did you use modular architecture?

Q3. Which file controls the project?

Q4. Where is booking history stored?

Q5. How are alerts generated?

---

# Quick Summary

The project follows a modular architecture where booking_alert.py acts as the main controller. Different modules handle configuration, database, reporting, graph generation, logging, and email notifications independently.