"""
====================================================
Booking Monitoring Alert Configuration
====================================================

This file contains all configurable settings used
throughout the application.

Author : Malika Tiwari
Project : Booking Monitoring Alert
Version : 2.0
====================================================
"""

import os
from dotenv import load_dotenv

load_dotenv()

# =====================================
# Dashboard
# =====================================

URL = os.getenv("URL")

SERVER_NAME = os.getenv(
    "SERVER_NAME",
    "Booking Dashboard"
)

TENANT_ID = os.getenv(
    "TENANT_ID",
    "ALL"
)

# =====================================
# Retry
# =====================================

RETRY_COUNT = 3

REQUEST_TIMEOUT = 60

# =====================================
# Alert Threshold
# =====================================

BOOKING_DROP_THRESHOLD = 1

FAILED_THRESHOLD = 1

# =====================================
# SMTP
# =====================================

SMTP_SERVER = os.getenv("SMTP_SERVER")
SMTP_PORT = int(os.getenv("SMTP_PORT"))

EMAIL_USER = os.getenv("EMAIL_USER")
EMAIL_PASSWORD = os.getenv("EMAIL_PASSWORD")
EMAIL_TO = os.getenv("EMAIL_TO")