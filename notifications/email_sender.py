import smtplib
from email.message import EmailMessage
from config.settings import Config

def send_email():

    msg = EmailMessage()

    msg["Subject"] = "Capstone Automation Report"
    msg["From"] = Config.SMTP_USER
    msg["To"] = Config.EMAIL_TO

    msg.set_content(
        "Please find the latest automation report."
    )

    with open("reports/users_report.html", "r") as file:
        html_content = file.read()

    msg.add_alternative(html_content, subtype="html")

    with smtplib.SMTP(
        Config.SMTP_SERVER,
        int(Config.SMTP_PORT)
    ) as server:

        server.starttls()

        server.login(
            Config.SMTP_USER,
            Config.SMTP_PASSWORD
        )

        server.send_message(msg)

    print("Email Sent Successfully")
