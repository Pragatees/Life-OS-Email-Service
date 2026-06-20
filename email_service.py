import smtplib
from email.mime.text import MIMEText

from config import EMAIL, PASSWORD


def send_email(receiver_email: str, subject: str, message: str):

    mail = MIMEText(message)

    mail["Subject"] = subject
    mail["From"] = EMAIL
    mail["To"] = receiver_email

    try:

        with smtplib.SMTP("smtp.gmail.com", 587) as server:

            server.starttls()

            server.login(EMAIL, PASSWORD)

            server.send_message(mail)

        return True

    except Exception as e:

        print("Email Error:", e)

        return False