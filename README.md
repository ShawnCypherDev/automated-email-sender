# Automated Email Sender

Automates invoice reminder emails based on customer payment status.

## Features

- Reads Excel spreadsheet
- Checks reminder dates
- Sends HTML emails
- Prevents duplicate emails
- Uses Gmail SMTP
- Stores credentials securely using environment variables (.env).

Please read .env.example to check how you should setup your .env.

## Tech Stack

- Python
- Pandas
- SMTP
- python-dotenv

## Installation

pip install -r requirements.txt

## Folder Structure

automated-email-sender/
│
├── invoices/
│   └── customer_invoices.xlsx
├── logs/
│   └── email_sender.log
├── main.py
├── send_email.py
├── requirements.txt
├── .env.example
└── README.md

## Environment Variables

EMAIL=
PASSWORD=
SMTP_SERVER=
SMTP_PORT=
SENDER_NAME=
SENDER_DEPARTMENT=
COMPANY=
COMPANY_PHRASE=

## How it actually works in action

1. Reads customer invoice information from Excel.
2. Checks today's date against the reminder date.
3. Sends reminder emails for unpaid invoices.
4. Marks emails as sent to prevent duplicates.
5. Saves the updated spreadsheet.

## Run

python main.py