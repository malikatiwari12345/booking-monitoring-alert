"""
====================================================
Booking Monitoring Alert - Database Module
====================================================

Author  : Malika Tiwari
Project : Booking Monitoring Alert
Version : 4.0
====================================================
"""

import sqlite3
import os

# ============================================
# Database Configuration
# ============================================

os.makedirs("database", exist_ok=True)

DB_FILE = "database/booking.db"

# ============================================
# Create Database
# ============================================

def create_database():

    connection = sqlite3.connect(DB_FILE)

    cursor = connection.cursor()

    cursor.execute(
        """
    CREATE TABLE IF NOT EXISTS booking_history (

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        booking_date TEXT NOT NULL,

        hour INTEGER NOT NULL,

        success INTEGER,

        failed INTEGER,

        UNIQUE(booking_date, hour)

   )
        """
    )

    connection.commit()

    connection.close()

    print("✅ Database Ready")

# ============================================
# Save Booking History
# ============================================

from datetime import datetime


def save_booking_history(booking_data):

    connection = sqlite3.connect(DB_FILE)

    cursor = connection.cursor()

    today = datetime.now().strftime("%Y-%m-%d")

    for hour, values in booking_data.items():

        cursor.execute(
    """
    INSERT INTO booking_history
    (
        booking_date,
        hour,
        success,
        failed
    )
    VALUES (?, ?, ?, ?)

    ON CONFLICT(booking_date, hour)

    DO UPDATE SET

        success = excluded.success,

        failed = excluded.failed
    """,
    (
        today,
        hour,
        values["success"],
        values["failed"]
    )
)

    connection.commit()

    connection.close()

    print("✅ Booking History Saved")