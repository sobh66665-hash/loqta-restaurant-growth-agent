"""Send the one founder-requested Loqta agent email connectivity test.

This is deliberately not a general outreach sender. Recipient, sender and
message are fixed in source; credentials are read only from repository secrets.
"""
import os
import smtplib
import ssl
from email.message import EmailMessage

APPROVED_SENDER = "sobh66665@gmail.com"
RECIPIENT = "Sobh66665@yahoo.com"
SUBJECT = "Loqta Agent — Gmail delivery test"
BODY = (
    "This is a delivery test sent by the Loqta GitHub Actions agent workflow.\n"
    "The message was sent through the configured Gmail SMTP connection.\n"
    "No customer outreach was performed."
)


def main() -> None:
    sender = os.environ.get("GMAIL_ADDRESS", "").strip()
    password = os.environ.get("GMAIL_APP_PASSWORD", "").replace(" ", "")

    if not sender or not password:
        raise SystemExit("Missing GMAIL_ADDRESS or GMAIL_APP_PASSWORD repository secret.")
    if sender.lower() != APPROVED_SENDER:
        raise SystemExit("GMAIL_ADDRESS secret does not match the approved sender.")

    message = EmailMessage()
    message["From"] = sender
    message["To"] = RECIPIENT
    message["Subject"] = SUBJECT
    message.set_content(BODY)

    context = ssl.create_default_context()
    with smtplib.SMTP_SSL("smtp.gmail.com", 465, context=context, timeout=30) as smtp:
        smtp.login(sender, password)
        smtp.send_message(message)

    print(f"TEST_EMAIL_SENT recipient={RECIPIENT} subject={SUBJECT}")


if __name__ == "__main__":
    main()
