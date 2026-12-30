"""Send the one founder-requested Loqta agent email connectivity test.

This is deliberately not a general outreach sender. Recipient and message are
fixed in source; credentials are read only from environment secrets.
"""
import os
import smtplib
import ssl
from email.message import EmailMessage

RECIPIENT = "Sobh66665@yahoo.com"
SUBJECT = "اختبار إرسال البريد الإلكتروني"
BODY = (
    "هذه رسالة اختبار من وكيل Loqta عبر GitHub Actions للتأكد من أن "
    "مسار إرسال البريد الإلكتروني الخاص بالوكيل يعمل بشكل صحيح.\n\n"
    "إذا وصلتك هذه الرسالة، فالإرسال من الوكيل ناجح."
)

def main() -> None:
    username = os.environ.get("GMAIL_USERNAME", "").strip()
    password = os.environ.get("GMAIL_APP_PASSWORD", "").replace(" ", "")
    if not username or not password:
        raise SystemExit("Missing GMAIL_USERNAME or GMAIL_APP_PASSWORD repository secret.")
    if not username.lower().endswith("@gmail.com"):
        raise SystemExit("GMAIL_USERNAME must be the authorized Gmail sender address.")

    message = EmailMessage()
    message["From"] = username
    message["To"] = RECIPIENT
    message["Subject"] = SUBJECT
    message.set_content(BODY)

    context = ssl.create_default_context()
    with smtplib.SMTP_SSL("smtp.gmail.com", 465, context=context, timeout=30) as smtp:
        smtp.login(username, password)
        smtp.send_message(message)

    print(f"TEST_EMAIL_SENT recipient={RECIPIENT} subject={SUBJECT}")

if __name__ == "__main__":
    main()
