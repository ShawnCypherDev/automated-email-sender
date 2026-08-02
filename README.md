# Automated Email Sender

Automates invoice reminder emails based on customer payment status.

I designed a Python automation system that reads invoice data, identifies overdue customers, schedules reminder emails, logs execution, and automates recurring administrative tasks.

## Features

- Reads customer invoices from Excel
- Checks reminder dates
- Automatically sends payment reminders
- Sends HTML emails
- Prevents duplicate emails/reminders
- Uses Gmail SMTP
- Uses environment variables
- Logs all activity
- Includes automated unit tests
- Compatible with Windows Task Scheduler for fully automated execution
- Stores credentials securely using environment variables (.env).

Please read .env.example to check how you should setup your .env.

## Automation

This application can be scheduled to run automatically using Windows Task Scheduler.

For example, you can configure it to:

- Run every weekday at 08:00.
- Check for invoices whose reminder date has arrived.
- Send reminder emails automatically.
- Update the spreadsheet to prevent duplicate reminders.
- Log each execution for auditing and troubleshooting.

This allows the application to operate without manual intervention once configured.
See **WINDOWS_TASK_SCHEDULER.md** for a step-by-step setup guide.

## Tech Stack

- Python
- Pandas
- SMTP
- python-dotenv
- openpyxl
- pytest

## Installation

pip install -r requirements.txt

## Configure

Rename .env.example

to .env

and enter your email credentials.

## Folder Structure

automated-email-sender/
│
├── invoices/
│   └── customer_invoices.xlsx
├── logs/
│   └── email_sender.log
├── tests/
|   └── test_main.py
|   └── test_send_email.py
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

## Run tests

pytest

## Demo

### Before

![Before](screenshots/before.png)

### After

![After](screenshots/after.png)

### Full Demonstration

![Demo](screenshots/demo.gif)