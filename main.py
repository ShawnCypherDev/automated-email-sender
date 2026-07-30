import pandas as pd
from pathlib import Path
from datetime import date
from send_email import send_email
from os.path import join

FILE_PATH = Path(__file__)
SOURCE_DIR = FILE_PATH.resolve().parent if "__file__" in locals() else Path.cwd()

SPREADSHEET_PATH = join(SOURCE_DIR, "invoices", "customers_reminder.xlsx")
customers = pd.read_excel(SPREADSHEET_PATH)

def query_data_and_send_email(df):
    present = date.today()
    email_counter = 0
    for index, row in df.iterrows():
        if (
            (present >= row["reminder_date"].date())
            and (row["has_paid"] == "no")
            and (row["email_sent"] is False)
        ):
            send_email(
                subject=f"[Design & Data Industries.Co] Invoice: {row['invoice_no']}",
                receiver_email=row["email"],
                client_name=row["name"],
                due_date=row["due_date"].strftime("%d, %b %Y"),
                invoice_no=row["invoice_no"],
                amount=row["amount"]
            )
            df.loc[index, "email_sent"] = True
            email_counter += 1

    df.to_excel(SPREADSHEET_PATH, index=False)
    return f"Total Emails Sent: {email_counter}"

num_of_emails_sent = query_data_and_send_email(customers)
ne = num_of_emails_sent
print(ne)