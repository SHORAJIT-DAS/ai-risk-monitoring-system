import smtplib
from email.mime.text import MIMEText

EMAIL_USER = "shorajitdas064@gmail.com"
EMAIL_PASS = "ISHAN@1234"
TO_EMAIL = "shorajit.das2024@vitstudent.ac.in"

def send_alert(bank, score, reasons):
    subject = f"⚠️ RISK ALERT: {bank}"
    body = f"""
Bank: {bank}
Risk Score: {score}
Severity: HIGH

Reasons:
- {chr(10).join(reasons)}
"""

    msg = MIMEText(body)
    msg["Subject"] = subject
    msg["From"] = EMAIL_USER
    msg["To"] = TO_EMAIL

    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
        server.login(EMAIL_USER, EMAIL_PASS)
        server.send_message(msg)
