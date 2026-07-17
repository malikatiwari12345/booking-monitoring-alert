# 🚀 Booking Monitoring Alert

![Python](https://img.shields.io/badge/Python-3.12-blue)
![Docker](https://img.shields.io/badge/Docker-Enabled-blue)
![Jenkins](https://img.shields.io/badge/Jenkins-Pipeline-red)
![Status](https://img.shields.io/badge/Project-Completed-success)

---

## 📌 Project Overview

Booking Monitoring Alert is a Python-based automation project that continuously monitors the **Yatra Booking Dashboard**, compares today's booking statistics with historical booking data, generates reports, creates booking trend graphs, and sends professional HTML email alerts whenever booking failures or booking drops exceed configured thresholds.

The project follows DevOps best practices and includes Docker, Docker Compose, Jenkins Pipeline, Logging, CSV Reporting, Cron Scheduling, and Email Notifications.

---

# ✨ Features

- ✅ Dashboard Monitoring
- ✅ Dashboard Health Check
- ✅ Retry Logic
- ✅ Booking Data Parsing
- ✅ Compare Today's Data with Yesterday
- ✅ Booking Drop Detection
- ✅ Failed Booking Threshold Monitoring
- ✅ Professional HTML Email Alerts
- ✅ CSV Report Generation
- ✅ Booking Trend Graph Generation
- ✅ CSV Email Attachment
- ✅ Logging Support
- ✅ Environment Variable Configuration (.env)
- ✅ Docker Support
- ✅ Docker Compose Support
- ✅ Jenkins Pipeline
- ✅ Production Ready Project Structure

---

# 🏗 Project Architecture

```text
                    Yatra Dashboard
                           │
                           ▼
                  Python Monitoring Script
                           │
            ┌──────────────┴──────────────┐
            │                             │
            ▼                             ▼
      Fetch Dashboard              Load Previous Data
            │                             │
            └──────────────┬──────────────┘
                           ▼
                 Parse Booking Data
                           │
                           ▼
                 Compare Booking Data
                           │
          ┌────────────────┴───────────────┐
          │                                │
          ▼                                ▼
   Booking Healthy                  Booking Alert
          │                                │
          ▼                                ▼
 Generate CSV Report              Send HTML Email
 Generate Graph                   Attach CSV Report
 Save Logs
```

---

# 📂 Project Structure

```text
booking-monitoring-alert/

├── booking_alert.py
├── config.py
├── utils.py
├── logger.py
├── graph.py
├── report.py
├── email_template.py
├── Dockerfile
├── docker-compose.yml
├── Jenkinsfile
├── requirements.txt
├── README.md
├── .env

├── logs/
│   └── booking.log

├── reports/
│   ├── booking_report.csv
│   └── booking_trend.png

├── data/
│   └── last_success.csv

└── PROJECT/
    ├── PROJECT_MASTER.md
    ├── PROJECT_GOAL.md
    ├── TODO.md
    ├── CHANGELOG.md
    ├── INTERVIEW_NOTES.md
    └── EMAIL_FORMAT.md
```

---

# ⚙ Technologies Used

- Python 3
- Requests
- BeautifulSoup (bs4)
- SMTP
- HTML Email
- CSV
- Matplotlib
- Logging
- Docker
- Docker Compose
- Jenkins
- Git
- GitHub
- Linux

---

# 🚀 Installation

## Clone Repository

```bash
git clone https://github.com/malikatiwari12345/booking-monitoring-alert.git
```

---

## Go to Project Folder

```bash
cd booking-monitoring-alert
```

---

## Create Virtual Environment

```bash
python3 -m venv venv
```

---

## Activate Virtual Environment

```bash
source venv/bin/activate
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

# ⚙ Configure Environment

Create a `.env` file.

```env
URL=https://stats.yatra.com/cgi-bin/stats/nimble2/mybooking_air_newsite_nimble_dom.pl?tenantId=ALL

EMAIL_USER=your_email@gmail.com
EMAIL_PASSWORD=your_app_password
EMAIL_TO=your_email@gmail.com

SMTP_SERVER=smtp.gmail.com
SMTP_PORT=587

FAILED_THRESHOLD=3
BOOKING_DROP_THRESHOLD=20

SERVER_NAME=Production

TENANT_ID=ALL
```

---

# ▶ Run Project

```bash
python3 booking_alert.py
```

---

# ⏰ Run using Cron

Example (Every 5 Minutes)

```bash
*/5 * * * * cd /home/user/booking-monitoring-alert && /home/user/booking-monitoring-alert/venv/bin/python booking_alert.py >> booking.log 2>&1
```

---

# 🐳 Docker

## Build Docker Image

```bash
docker build -t booking-alert:v1 .
```

---

## Run Docker Container

```bash
docker run --name booking-alert booking-alert:v1
```

---

# 🐳 Docker Compose

```bash
docker compose up --build
```

---

# 🔧 Jenkins Pipeline

Pipeline performs:

- Checkout Source Code
- Install Dependencies
- Verify Python
- Build Docker Image
- Run Docker Container
- Health Check
- Pipeline Result

---

# 📧 Email Alert

Professional HTML Email is automatically sent whenever:

- Booking failures exceed configured threshold
- Booking count drops compared to yesterday

Email includes:

- Dashboard Summary
- Alert Details
- CSV Report Attachment

---

# 📊 Reports Generated

The application automatically generates:

- booking_report.csv
- booking_trend.png
- booking.log
- last_success.csv

---

# 📁 Output Files

```text
logs/
    booking.log

reports/
    booking_report.csv
    booking_trend.png

data/
    last_success.csv
```

---

# 🔮 Future Improvements

- Grafana Dashboard
- Prometheus Monitoring
- Slack Notification
- Microsoft Teams Alert
- Kubernetes Deployment
- Redis Cache
- REST API
- GitHub Actions
- Azure DevOps Pipeline
- SonarQube Integration
- Unit Testing

---

# 🎯 DevOps Concepts Covered

- Python Automation
- Linux
- Git
- GitHub
- Virtual Environment
- Environment Variables
- Logging
- Exception Handling
- Monitoring
- Alerting
- CSV Reporting
- HTML Email
- Docker
- Docker Compose
- Jenkins
- Cron Jobs

---

# 👩‍💻 Author

**Malika Tiwari**

Python | DevOps | SRE

Learning through Real-world Automation Projects

---

# ⭐ Support

If you found this project helpful, consider giving it a ⭐ on GitHub.

Happy Learning 🚀