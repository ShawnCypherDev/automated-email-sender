# Automation: Send and Schedule emails in Python
import os
import smtplib
from email.message import EmailMessage
from email.utils import formataddr
from pathlib import Path

from dotenv import load_dotenv

"""
Here we will setup the email service provider we'll use:
Such as the port and server: e.g. server=outlook and  port=587
"""
PORT = 587
EMAIL_SERVER = "smtp.gmail.com"


# Load the environment variables
current_file_directory = Path(__file__)
env_path = current_file_directory.resolve().parent if "__file__" in locals() else Path.cwd()
env_vars = env_path / ".env"
load_dotenv(env_vars)

# Read the environment variables
sender_email = os.getenv("EMAIL")
passwd_email = os.getenv("PASSWORD")



def send_email(subject, receiver_email, client_name, due_date, invoice_no, amount):
    # Create the base text email message
    msg = EmailMessage()
    msg["Subject"] = subject
    msg["From"] = formataddr(("Design & Data Industries.Co", f"{sender_email}"))
    msg["To"] = receiver_email
    msg["BCC"] = sender_email


    # This is now our plain text email message version and will be our backup solution
    # Because nowadays, almost all email softwares out there support HTML emails
    msg.set_content(
        f"""\
Hi {client_name},
We hope you are doing well.
We just wanted to drop you a quick note to remind you that {amount} USD in respect of our invoice {invoice_no} is due for payment on {due_date}.
We would really be grateful if you could confirm that everything is on track for payment.
Best regards
YOUR NAME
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
        <p>We just wanted to drop you a quick note to remind you that <strong>{amount} USD</strong> in respect of our invoice {invoice_no} is due for payment on <strong>{due_date}</strong>.</p>
        <p>We would really be grateful if you could confirm that everything is on track for payment.</p>
        <p>Best regards</p>
        <p>YOUR NAME</p>
    </body>
</html>

""", subtype="html"
    )

    # Now that we have our email body text, we are ready to send it
    # We use context manage to send our email
    with smtplib.SMTP(EMAIL_SERVER, PORT) as server:
        server.starttls()
        server.login(sender_email, passwd_email)
        server.sendmail(sender_email, receiver_email, msg.as_string())


if __name__ == "__main__":
    send_email(
        subject="Invoice Reminder",
        client_name="John Doe",
        # receiver_email="logorythms.testuser@gmail.com",
        # receiver_email="cypherryogenzzz777@gmail.com",
        receiver_email="raymayrain@gmail.com",
        due_date="31, July 2026",
        invoice_no="INV-21-12-009",
        amount="50",
    )



"""
I want my code to be able to open a spreadsheet, then go through each row and check if customers have paid

If customers have not paid, then it should execute the code and send in the reminder


The spreadsheet should have the following columns:
email | name | invoice_no | amount | due_date | reminder_date | has_paid

I also want to find a way for Python to automatically detect the reminder_date..
If the reminder_date is today, then the code should execute, else it will not do anything




We somehow need to access the spreadsheet if it's in docs.google.com
We have two routes: Secure and Insecure

For this project, we'll use the Insecure one. However there are many tutorials on YouTube on accessing your
spreadsheet using your credentials, which is of course more secure..

INSECURE ROUTE:
    --set your googl's doc General Access to "Anyone with the link"
"""