from utils import send_email
from email_template import create_email_template


body = create_email_template(
    "Booking Server",
    10,
    500,
    450,
    50,
    "Alert"
)


send_email(
    "Test HTML Email",
    body
)

print("Email sent successfully")