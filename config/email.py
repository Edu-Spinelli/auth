import os
import resend

resend.api_key = os.getenv("RESEND_API_KEY")


def send_email(to: str, subject: str, html: str):
    resend.Emails.send({
        "from": os.getenv("RESEND_FROM_EMAIL"),
        "to": to,
        "subject": subject,
        "html": html,
    })
