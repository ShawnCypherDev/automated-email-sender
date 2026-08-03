# ==========================================================================================
#
# ███████╗██╗  ██╗ █████╗ ██╗    ██╗███╗   ██╗ ██████╗██╗   ██╗██████╗ ██╗  ██╗███████╗██████╗
# ██╔════╝██║  ██║██╔══██╗██║    ██║████╗  ██║██╔════╝╚██╗ ██╔╝██╔══██╗██║  ██║██╔════╝██╔══██╗
# ███████╗███████║███████║██║ █╗ ██║██╔██╗ ██║██║      ╚████╔╝ ██████╔╝███████║█████╗  ██████╔╝
# ╚════██║██╔══██║██╔══██║██║███╗██║██║╚██╗██║██║       ╚██╔╝  ██╔═══╝ ██╔══██║██╔══╝  ██╔══██╗
# ███████║██║  ██║██║  ██║╚███╔███╔╝██║ ╚████║╚██████╗   ██║   ██║     ██║  ██║███████╗██║  ██║
# ╚══════╝╚═╝  ╚═╝╚═╝  ╚═╝ ╚══╝╚══╝ ╚═╝  ╚═══╝ ╚═════╝   ╚═╝   ╚═╝     ╚═╝  ╚═╝╚══════╝╚═╝  ╚═╝
#
#                              SHAWNCYPHERDEV • Since 2026
#
#
#              "Providing solutions through code—if it repeats, automate it."
#
#  Project : Automated Email Sender
#  Version : v2.1.0
#  GitHub  : https://github.com/ShawnCypherDev
#
# ==========================================================================================

import pandas as pd
from pathlib import Path
from datetime import date
from send_email import send_email_now, sender_company
from os.path import join
from logger import logger
from project_info import BUILD_SIGNATURE


FILE_PATH = Path(__file__)
SOURCE_DIR = FILE_PATH.resolve().parent if "__file__" in locals() else Path.cwd()

SPREADSHEET_PATH = join(SOURCE_DIR, "invoices", "customer_invoices.xlsx")

def load_customers():
    return pd.read_excel(SPREADSHEET_PATH)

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
            and (row["email_sent"] == False)
        ):
            logger.info(
                f"[CYPHER:{BUILD_SIGNATURE}] | "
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
            except Exception:
                logger.exception(f"[CYPHER:{BUILD_SIGNATURE}] | Failed to send email to {row['email']}")

    df.to_excel(SPREADSHEET_PATH, index=False)
    return email_counter



if __name__ == "__main__":
    customers = load_customers()
    emails_sent = query_data_and_send_email(customers)
    logger.info(f"[CYPHER:{BUILD_SIGNATURE}] | Total Emails Sent: {emails_sent}")