# Windows Task Scheduler Setup

## Prerequisites

- Python installed
- Project dependencies installed
- `.env` configured
- `customer_invoices.xlsx` available

## Step 1: Open Task Scheduler

Press Win + R

taskschd.msc

## Step 2: Create Basic Task

...

## Step 3: Action

Program/script:

C:\Python314\python.exe

Add arguments:

main.py

Start in:

C:\Users\YourName\automated-email-sender

## Step 4: Test

Run the task manually and verify:

- Emails are sent
- Spreadsheet updates
- Log file is created

### NOTE why the "Start in" field matters:
The Start in directory should be the project folder so the application can locate .env, invoices/customer_invoices.xlsx, and other project files correctly.