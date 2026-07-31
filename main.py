import pandas as pd
from pathlib import Path
from datetime import date
from send_email import send_email_now, sender_company
from os.path import join
from os import makedirs
import logging
from logger import logger, LOG_DB

FILE_PATH = Path(__file__)
SOURCE_DIR = FILE_PATH.resolve().parent if "__file__" in locals() else Path.cwd()

SPREADSHEET_PATH = join(SOURCE_DIR, "invoices", "customer_invoices.xlsx")
customers = pd.read_excel(SPREADSHEET_PATH)

def query_data_and_send_email(df):
    """
    Sends reminder emails for unpaid invoices whose reminder date has arrived.
    Updates the spreadsheet to prevent duplicate reminders.
    """
    present = date.today()
    email_counter = 0
    for index, row in df.iterrows():
        if (
            (present >= row["reminder_date"].date())
            and (row["has_paid"] == "no")
            and (row["email_sent"] is False)
        ):
            logger.info(
                f"Sending reminder to {row['email']} "
                f"(Invoice: {row['invoice_no']})"
                )
            
            try:
                send_email_now(
                    subject=f"[{sender_company}] Invoice: {row['invoice_no']}",
                    receiver_email=row["email"],
                    client_name=row["name"],
                    due_date=row["due_date"].strftime("%d, %b %Y"),
                    invoice_no=row["invoice_no"],
                    amount=row["amount"]
                )
                #df.loc[index, "email_sent"] = True
                email_counter += 1
            except Exception as e:
                logger.error(f"Failed to send email to {row['email']}: {e}")

    df.to_excel(SPREADSHEET_PATH, index=False)
    return f"Total Emails Sent: {email_counter}"

LOGS_PATH = "logs"
makedirs(LOGS_PATH, exist_ok=True)

if __name__ == "__main__":
    logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(name)s | %(levelname)s | %(message)s",
    datefmt='%Y-%m-%d %H:%M:%S',
    handlers=[
        logging.FileHandler(LOG_DB),
        logging.StreamHandler() # Sends logs to the console (terminal).
      ])
    logger.info(query_data_and_send_email(customers))