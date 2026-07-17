"""
====================================================
Booking Monitoring Alert - Booking Trend Graph
====================================================

Author  : Malika Tiwari
Project : Booking Monitoring Alert
Version : 3.0
====================================================
"""

import os
import matplotlib.pyplot as plt

# ============================================
# Generate Booking Trend Graph
# ============================================

def generate_booking_graph(booking_data):

    os.makedirs("reports", exist_ok=True)

    hours = sorted(booking_data.keys())

    success = [
        booking_data[hour]["success"]
        for hour in hours
    ]

    plt.figure(figsize=(12, 6))

    plt.plot(
        hours,
        success,
        marker="o",
        linewidth=2,
        label="Successful Bookings"
    )

    plt.title(
        "Booking Success Trend",
        fontsize=14,
        fontweight="bold"
    )

    plt.xlabel("Hour")

    plt.ylabel("Successful Bookings")

    plt.xticks(hours)

    plt.grid(
        True,
        linestyle="--",
        alpha=0.5
    )

    plt.legend()

    plt.tight_layout()

    graph_file = "reports/booking_trend.png"

    plt.savefig(
        graph_file,
        dpi=150
    )

    plt.close()

    print(f"✅ Booking Trend Graph Generated : {graph_file}")