# Booking Monitoring Alert - Interview Questions & Answers

---

# Q1. Tell me about your project.

Answer:

I developed a Booking Monitoring Alert System using Python to automate booking monitoring.

The application connects to the Booking Dashboard, fetches booking data, compares today's bookings with historical data, stores booking history in SQLite, generates CSV reports and booking trend graphs, and automatically sends HTML email alerts whenever abnormal booking activity is detected.

---

# Q2. Why did you build this project?

Answer:

The Operations team had to manually monitor booking dashboards.

This process was slow and error-prone.

To reduce manual work and provide faster issue detection, I developed an automated monitoring system.

---

# Q3. Which technologies did you use?

Answer:

- Python
- Requests
- BeautifulSoup
- SQLite
- Matplotlib
- SMTP
- Logging
- Docker
- Docker Compose
- Jenkins
- Git
- GitHub

---

# Q4. Why did you use BeautifulSoup?

Answer:

The booking dashboard returns HTML data.

BeautifulSoup parses the HTML and extracts booking information from tables.

---

# Q5. Why did you use SQLite?

Answer:

SQLite is lightweight, requires no separate server, is easy to configure, and is sufficient for storing booking history in this project.

---

# Q6. Why did you use Docker?

Answer:

Docker packages the application along with all dependencies, making deployment consistent across different environments.

---

# Q7. Why did you use Jenkins?

Answer:

Jenkins automates the build and deployment process.

Whenever code changes are pushed, Jenkins can automatically build the Docker image and deploy the application.

---

# Q8. What happens if the dashboard is down?

Answer:

The application retries multiple times using the configured retry count.

If the dashboard remains unavailable, the error is logged and the program exits gracefully.

---

# Q9. How do you detect an alert?

Answer:

An alert is generated if:

- Booking drop exceeds the configured threshold.
- Failed bookings exceed the configured failure threshold.

---

# Q10. What reports does your application generate?

Answer:

- Terminal Report
- CSV Report
- Booking Trend Graph
- HTML Email Report
- Log File

---

# Q11. What is the role of config.py?

Answer:

It loads all configurable values from the .env file such as:

- Dashboard URL
- SMTP settings
- Retry count
- Alert thresholds
- Tenant ID
- Server name

---

# Q12. Which file controls the project?

Answer:

booking_alert.py is the main controller of the application.

---

# Q13. How is historical data stored?

Answer:

Booking history is stored in a SQLite database using the booking_history table.

---

# Q14. How do you compare today's booking with yesterday's booking?

Answer:

The application loads previous booking data, compares it hour by hour with today's data, and calculates the booking difference.

---

# Q15. What are the main modules in your project?

Answer:

- booking_alert.py
- config.py
- database.py
- utils.py
- graph.py
- report.py
- email_template.py
- logger.py

---

# Quick Revision

Project Type:
Booking Monitoring Automation

Language:
Python

Database:
SQLite

Containerization:
Docker

CI/CD:
Jenkins

Monitoring:
Booking Dashboard

Reports:
CSV + Graph + HTML Email + Logs