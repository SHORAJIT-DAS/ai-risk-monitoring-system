# Backend/email_service.py

import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 587

SENDER_EMAIL = "shorajitdas064@gmail.com"
APP_PASSWORD = "fxqo wtez btsm uxaz"  # NOT normal gmail password

def send_risk_email(bank: str, risk_score: int):
    """
    Sends email alert when risk crosses threshold
    """

    receiver_email = "shorajitdas064@gmail.com"

    subject = f"⚠️ AI Risk Alert: {bank}"
    body = f"""
ALERT 🚨

Bank: {bank}
Risk Score: {risk_score}

Immediate investigation recommended.
"""

    msg = MIMEMultipart()
    msg["From"] = SENDER_EMAIL
    msg["To"] = receiver_email
    msg["Subject"] = subject
    msg.attach(MIMEText(body, "plain"))

    try:
        server = smtplib.SMTP(SMTP_SERVER, SMTP_PORT)
        server.starttls()
        server.login(SENDER_EMAIL, APP_PASSWORD)
        server.sendmail(SENDER_EMAIL, receiver_email, msg.as_string())
        server.quit()
        print("✅ Risk email sent successfully")

    except Exception as e:
        print("❌ Email failed:", e)
        raise
