import pandas as pd
from pathlib import Path
from datetime import date
from send_email import send_email
from os.path import join

FILE_PATH = Path(__file__)
SOURCE_DIR = FILE_PATH.resolve().parent if "__file__" in locals() else Path.cwd()

SPREADSHEET_PATH = join(SOURCE_DIR, "invoices", "customers_reminder.xlsx")
customers = pd.read_excel(SPREADSHEET_PATH)
present = date.today()

import os

cwd = os.getcwd()
print(cwd)
print(Path.cwd())