# 🚀 PROJECT MASTER

---

# 📌 Project Information

| Item | Details |
|------|---------|
| Project Name | Booking Monitoring Alert |
| Language | Python 3 |
| Project Type | Python Automation / DevOps |
| Status | 🟢 In Progress (98% Complete) |
| Repository | booking-monitoring-alert |

---

# 🎯 Project Goal

Build a production-ready Python automation project that monitors the Yatra Booking Dashboard, compares booking statistics with previous data, generates reports, and sends professional HTML email alerts whenever booking failures or booking drops exceed configured thresholds.

The project should demonstrate real-world DevOps automation practices including logging, Docker, Docker Compose, Jenkins pipeline integration, and clean Python scripting.

---

# 🏗️ Project Architecture

```text
                 Dashboard
                     │
                     ▼
           Fetch Booking Data
                     │
                     ▼
            Parse HTML Table
                     │
                     ▼
       Compare With Yesterday Data
                     │
      ┌──────────────┴──────────────┐
      │                             │
      ▼                             ▼
 Booking Healthy             Booking Drop
      │                             │
      ▼                             ▼
 Save CSV Report         Generate HTML Email
      │                             │
      └──────────────┬──────────────┘
                     ▼
                Save Logs
                     │
                     ▼
                 End Process
```

---

# 📂 Project Folder Structure

```text
booking-monitoring-alert/

├── booking_alert.py
├── config.py
├── utils.py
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
│   └── booking_report.csv

├── data/
│   └── last_success.txt

└── PROJECT/
    ├── PROJECT_MASTER.md
    ├── PROJECT_GOAL.md
    ├── TODO.md
    ├── CHANGELOG.md
    ├── INTERVIEW_NOTES.md
    └── EMAIL_FORMAT.md
```

---

# ✅ Completed Modules

- Python Automation Script
- Dashboard Monitoring
- Dashboard Parsing
- Booking Comparison
- Yesterday Data Comparison
- CSV Report Generation
- Logging
- Exception Handling
- HTML Email Template
- HTML Email Notification
- Environment Variables (.env)
- Docker
- Docker Compose
- Jenkins Pipeline
- GitHub Repository
- Professional README

---

# ⏳ Remaining Tasks

- Final End-to-End Testing
- Project Documentation Review
- Interview Preparation
- Final GitHub Push

---

# 🐞 Bugs Fixed

- SMTP Authentication Issue
- HTML Email Formatting
- Docker Build Errors
- Docker Compose Container Conflict
- Jenkins Docker Build
- CSV Report Generation
- Logging Improvements
- Duplicate Variable Initialization

---

# ⚙️ Technologies Used

- Python 3
- Requests
- BeautifulSoup
- SMTP
- HTML Email
- CSV
- Logging
- Docker
- Docker Compose
- Jenkins
- Git
- GitHub
- Linux
- Ubuntu

---

# 🎯 DevOps Concepts Covered

- Python Automation
- Linux Commands
- Environment Variables
- Logging
- Exception Handling
- HTML Email
- Docker Image
- Docker Container
- Docker Compose
- Jenkins Pipeline
- Git
- GitHub

---

# 📊 Project Outputs

The project generates:

- HTML Email Alerts
- CSV Reports
- Log Files
- Previous Day Booking Data

---

# 📁 Output Files

```text
logs/booking.log

reports/booking_report.csv

data/last_success.txt
```

---

# 🔮 Future Improvements

- Grafana Dashboard
- Prometheus Monitoring
- Slack Notification
- Microsoft Teams Notification
- Kubernetes Deployment
- Cron Scheduling
- Database Storage
- REST API Integration

---

# 🎤 Interview Topics

- Python Scripting
- Python Automation
- Logging
- Exception Handling
- Environment Variables
- SMTP
- HTML Email
- Docker
- Docker Compose
- Jenkins
- Git
- GitHub
- Linux
- DevOps Best Practices

---

# 📅 Learning Timeline

## Phase 1

- Python Script
- Dashboard Parsing
- Email Alert

## Phase 2

- Logging
- Exception Handling
- CSV Report

## Phase 3

- Docker
- Docker Compose
- Jenkins

## Phase 4

- Documentation
- Interview Preparation
- Final Testing

---

# 📈 Current Progress

```text
Python Automation        ██████████ 100%

Email Notification       ██████████ 100%

Logging                  ██████████ 100%

Docker                   ██████████ 100%

Docker Compose           ██████████ 100%

Jenkins                  ██████████ 100%

Documentation            █████████░ 95%

Interview Ready          █████████░ 90%
```

---

# 🏁 Current Status

**Project Status:** 🟢 Almost Complete

Estimated Completion:

**100% after documentation review and final testing.**

---

# 👩‍💻 Author

**Malika Tiwari**

Python | DevOps | SRE Learning Project

---

# ⭐ Notes

This project was created to practice real-world Python scripting and DevOps automation concepts including Docker, Jenkins, logging, monitoring, and production-ready project structure.