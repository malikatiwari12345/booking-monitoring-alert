# booking Project
## 🚀 Installation

### Clone Repository

```bash
git clone https://github.com/malikatiwari12345/booking-monitoring-alert.git
```

### Go to Project Folder

```bash
cd booking-monitoring-alert
```

### Create Virtual Environment

```bash
python3 -m venv venv
```

### Activate Virtual Environment

```bash
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Configure Environment

Create a `.env` file and add:

```env
EMAIL_USER=your_email@gmail.com
EMAIL_PASSWORD=your_16_character_app_password
EMAIL_TO=your_email@gmail.com

SMTP_SERVER=smtp.gmail.com
SMTP_PORT=587

FAILED_THRESHOLD=5
```

### Run the Project

```bash
python3 booking_alert.py
```
## 🏗️ Project Architecture

```
Yatra Stats Dashboard
          │
          ▼
   Python Script
          │
          ▼
Parse Booking Data
          │
          ▼
Check Failed Threshold
          │
     ┌────┴────┐
     │         │
 Failed < 5   Failed >= 5
     │         │
     ▼         ▼
 Healthy    Send Email Alert
```