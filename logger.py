"""
====================================================
Booking Monitoring Alert - Logger Configuration
====================================================

Author  : Malika Tiwari
Project : Booking Monitoring Alert
Version : 3.0
====================================================
"""

import os
import logging

# ============================================
# Create Logs Folder
# ============================================

os.makedirs("logs", exist_ok=True)

LOG_FILE = "logs/booking.log"

# ============================================
# Logger Configuration
# ============================================

logger = logging.getLogger("BookingMonitoring")

logger.setLevel(logging.INFO)

# Remove Old Handlers
if logger.hasHandlers():
    logger.handlers.clear()

# ============================================
# Log Format
# ============================================

formatter = logging.Formatter(
    "%(asctime)s | %(levelname)s | %(message)s"
)

# ============================================
# File Handler
# ============================================

file_handler = logging.FileHandler(LOG_FILE)

file_handler.setLevel(logging.INFO)

file_handler.setFormatter(formatter)

logger.addHandler(file_handler)

# ============================================
# Console Handler
# ============================================

console_handler = logging.StreamHandler()

console_handler.setLevel(logging.INFO)

console_handler.setFormatter(formatter)

logger.addHandler(console_handler)