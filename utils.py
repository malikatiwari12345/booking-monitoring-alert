import smtplib
from email.mime.text import MIMEText
from config import *


def send_email(subject, body):

    msg = MIMEText(body)

    msg["Subject"] = subject
    msg["From"] = EMAIL_USER
    msg["To"] = EMAIL_TO

    server = smtplib.SMTP(SMTP_SERVER, SMTP_PORT)
    server.starttls()

    server.login(EMAIL_USER, EMAIL_PASSWORD)

    server.sendmail(
        EMAIL_USER,
        EMAIL_TO,
        msg.as_string()
    )

    server.quit()