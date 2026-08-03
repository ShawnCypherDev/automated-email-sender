# ==========================================================================================
# SHAWNCYPHERDEV • Automated Email Sender
# Version: v2.1.0
# ==========================================================================================

# Automation: Send and Schedule emails in Python
from os import getenv
import smtplib
from email.message import EmailMessage
from email.utils import formataddr
from pathlib import Path
from dotenv import load_dotenv
from logger import logger
from project_info import BUILD_SIGNATURE


# Load the environment variables
MY_FILE = Path(__file__)
SOURCE_DIR = MY_FILE.resolve().parent if "__file__" in locals() else Path.cwd()
ENV_VARS = SOURCE_DIR / ".env"
load_dotenv(ENV_VARS)

"""
Here we will setup the email service provider we'll use:
Such as the port and server: e.g. server=outlook and  port=587
"""
PORT = getenv("SMTP_PORT")
EMAIL_SERVER = getenv("SMTP_SERVER")

# Read the environment variables
sender_email = getenv("EMAIL")
passwd_email = getenv("PASSWORD")
sender_name = getenv("SENDER_NAME")
sender_department = getenv("SENDER_DEPARTMENT")
sender_company = getenv("COMPANY")
company_phrase = getenv("COMPANY_PHRASE")

required = {
    "EMAIL": sender_email,
    "PASSWORD": passwd_email,
    "SMTP_SERVER": EMAIL_SERVER,
    "SMTP_PORT": PORT,
    "SENDER_NAME": sender_name,
    "SENDER_DEPARTMENT": sender_department,
    "COMPANY": sender_company,
}

for key, value in required.items():
    if not value:
        raise ValueError(f"Missing environment variable: {key}")

PORT = int(PORT)

def send_email_now(subject, receiver_email, client_name, due_date, invoice_no, amount):
    """
    Send an invoice reminder email to a customer.

     Args:
        subject: Email subject.
        receiver_email: Recipient's email address.
        client_name: Customer's name.
        due_date: Invoice due date.
        invoice_no: Invoice number.
        amount: Outstanding invoice amount.

    Raises:
        SMTPAuthenticationError
        SMTPConnectError
        SMTPRecipientsRefused
        SMTPException

        If an SMTP-related error occurs.
    """
    msg = EmailMessage()
    msg["Subject"] = subject
    msg["From"] = formataddr((f"{sender_company} - {sender_department}", f"{sender_email}"))
    msg["To"] = receiver_email
    msg["BCC"] = sender_email

    msg.set_content(
        f"""\
Hi {client_name},
We hope you are doing well.
This is a friendly reminder that payment of {amount} USD for invoice {invoice_no} is due on {due_date}.
Please let us know if everything is on track for payment or if you have any questions.


Best regards,
{sender_name}
{sender_department}
{sender_company}

{company_phrase}
""")

    # The HTML version of msgcontent. This converts the message into a multipart/alternative
    # container, with the original text message as the first part and the new HTML message as
    # the second part.
    msg.add_alternative(
        f"""\
<html>
    <body>
        <p>Hi {client_name},</p>
        <p>We hope you are doing well.</p>
        <p>This is a friendly reminder that payment of <strong>{amount} USD</strong> for invoice {invoice_no} is due on <strong>{due_date}</strong>.</p>
        <p>Please let us know if everything is on track for payment or if you have any questions.</p>
        <p>Best regards,</p>

        <p>
            <strong>{sender_name}</strong><br>
            {sender_department}<br>
            {sender_company}
        </p>

        <p><em>{company_phrase}</em></p>
    </body>
</html>

""", subtype="html"
    )

    # Now that we have our email body text, we are ready to send it
    try:
        with smtplib.SMTP(EMAIL_SERVER, PORT, timeout=30) as server:
            server.starttls()
            server.login(sender_email, passwd_email)
            server.send_message(msg)

        logger.info(f"[CYPHER:{BUILD_SIGNATURE}] | Email successfully sent to {receiver_email} (Invoice: {invoice_no})")

    except smtplib.SMTPAuthenticationError:
        logger.exception(
            f"[CYPHER:{BUILD_SIGNATURE}] | Authentication failed. Check EMAIL or PASSWORD in your .env file."
        )
        raise

    except smtplib.SMTPConnectError:
        logger.exception(f"[CYPHER:{BUILD_SIGNATURE}] | Could not connect to the SMTP server")
        raise

    except smtplib.SMTPRecipientsRefused:
        logger.exception(f"[CYPHER:{BUILD_SIGNATURE}] | Recipient address rejected: {receiver_email}")
        raise

    except smtplib.SMTPException:
        logger.exception(f"[CYPHER:{BUILD_SIGNATURE}] | SMTP error occurred")
        raise

    except Exception:
        logger.exception(f"[CYPHER:{BUILD_SIGNATURE}] | Unexpected error")
        raise

    

if __name__ == "__main__":
    send_email_now(
        subject="Payment Reminder",
        client_name="John Doe",
        receiver_email="example@gmail.com",
        due_date="31, July 2026",
        invoice_no="INV-21-12-009",
        amount="50",
    )