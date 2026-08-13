# 📧 Automated Email Sender

A Python automation system that reads customer invoice data from Excel, identifies invoices requiring payment reminders, and automatically sends personalized email notifications.

The application is designed to automate recurring administrative communication while maintaining execution logs and preventing duplicate reminders.

---

## ✨ Features

* 📊 **Excel data processing** — Reads customer and invoice information from Excel spreadsheets.
* 📅 **Date-based reminders** — Compares invoice reminder dates against the current date.
* 📧 **Automated email delivery** — Sends personalized payment reminders through Gmail SMTP.
* 🎨 **HTML emails** — Generates formatted HTML email content.
* 🔒 **Environment-based configuration** — Keeps credentials and configuration outside the source code.
* 🚫 **Duplicate prevention** — Tracks sent reminders to prevent the same reminder from being sent repeatedly.
* 📝 **Execution logging** — Records application activity for monitoring and troubleshooting.
* 🧪 **Automated testing** — Includes unit tests using Pytest.
* ⚙️ **Scheduled execution** — Supports unattended recurring execution through Windows Task Scheduler.

---

## 🔄 How It Works

The application follows an automated workflow:

```text
Customer invoice data
        │
        ▼
Read Excel spreadsheet
        │
        ▼
Check invoice reminder date
        │
        ├── Reminder not due → Skip
        │
        └── Reminder due
                │
                ▼
        Check reminder status
                │
                ├── Already sent → Skip
                │
                └── Not sent
                        │
                        ▼
                Generate email
                        │
                        ▼
                Gmail SMTP
                        │
                        ▼
                Send reminder
                        │
                        ▼
                Update spreadsheet
                        │
                        ▼
                Log execution
```

This allows the application to perform the complete reminder workflow without requiring manual intervention.

---

## 🗂️ Project Structure

```text
automated-email-sender/
│
├── invoices/
│   └── customer_invoices.xlsx
│
├── screenshots/
│   ├── before.png
│   ├── after.png
│   └── demo.gif
│
├── tests/
│   ├── test_main.py
│   └── test_send_email.py
│
├── .env.example
├── .gitignore
├── LICENSE
├── WINDOWS_TASK_SCHEDULER.md
├── logger.py
├── main.py
├── project_info.py
├── requirements.txt
├── send_email.py
└── README.md
```

---

## 🛠️ Tech Stack

| Technology                 | Purpose                         |
| -------------------------- | ------------------------------- |
| **Python**                 | Application development         |
| **Pandas**                 | Spreadsheet and data processing |
| **openpyxl**               | Excel file handling             |
| **SMTP**                   | Email delivery                  |
| **python-dotenv**          | Environment-based configuration |
| **Pytest**                 | Automated testing               |
| **Windows Task Scheduler** | Recurring unattended execution  |

---

## 🚀 Installation

### 1. Clone the repository

```bash
git clone https://github.com/ShawnCypherDev/automated-email-sender.git
```

### 2. Navigate into the project

```bash
cd automated-email-sender
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

---

## 🔐 Configuration

The application uses environment variables for email credentials and project configuration.

Create a `.env` file based on `.env.example`:

```text
EMAIL=
PASSWORD=
SMTP_SERVER=
SMTP_PORT=
SENDER_NAME=
SENDER_DEPARTMENT=
COMPANY=
COMPANY_PHRASE=
```

### Environment Variables

| Variable            | Purpose                         |
| ------------------- | ------------------------------- |
| `EMAIL`             | Sender email address            |
| `PASSWORD`          | SMTP authentication credential  |
| `SMTP_SERVER`       | SMTP server hostname            |
| `SMTP_PORT`         | SMTP server port                |
| `SENDER_NAME`       | Sender name displayed in emails |
| `SENDER_DEPARTMENT` | Sender department               |
| `COMPANY`           | Company name                    |
| `COMPANY_PHRASE`    | Company/signature text          |

> **Security:** Never commit your `.env` file or expose email credentials in source control. The repository provides `.env.example` as a configuration template.

---

## ▶️ Usage

Run the application with:

```bash
python main.py
```

The application will:

1. Read customer invoice information from the Excel spreadsheet.
2. Check the current date against invoice reminder dates.
3. Identify invoices requiring reminders.
4. Generate personalized email content.
5. Send reminder emails through Gmail SMTP.
6. Update the spreadsheet to record sent reminders.
7. Log the execution.

---

## 🧪 Testing

The project includes automated tests using **Pytest**.

Run the test suite with:

```bash
pytest
```

Tests are located in:

```text
tests/
├── test_main.py
└── test_send_email.py
```

Automated testing helps verify core application and email functionality without relying entirely on manual testing.

---

## ⚙️ Automated Scheduling

The application can be configured to run automatically using **Windows Task Scheduler**.

A scheduled task can be configured to:

* Execute the application at a specified time.
* Check invoice reminder dates.
* Send eligible payment reminders.
* Update the spreadsheet to prevent duplicate reminders.
* Record execution activity in the application logs.

For detailed setup instructions, see:

**[Windows Task Scheduler Guide](WINDOWS_TASK_SCHEDULER.md)**

This allows the application to operate as an unattended background automation workflow.

---

## 📝 Logging

Application activity is recorded through the project's logging system.

Logging provides visibility into:

* Application execution
* Email-sending activity
* Processing events
* Errors and failures
* Troubleshooting information

The `logs/` directory is generated automatically when the application runs and is intentionally excluded from the repository.

This prevents runtime-generated, user-specific, or potentially sensitive log data from being committed to source control.

---

## 🖼️ Demonstration

### Before

![Before](screenshots/before.png)

The invoice spreadsheet contains customer and payment information before the automated workflow executes.

### After

![After](screenshots/after.png)

The spreadsheet reflects the updated reminder state after processing.

### Full Demonstration

![Automated Email Sender Demo](screenshots/demo.gif)

---

## 🔮 Future Improvements

Potential improvements include:

* [ ] Add configurable email templates.
* [ ] Add support for multiple SMTP providers.
* [ ] Add a command-line interface for configuration.
* [ ] Improve reporting and execution summaries.
* [ ] Add more comprehensive integration tests.
* [ ] Add support for additional spreadsheet formats.
* [ ] Add automated email delivery reports.
* [ ] Add a graphical user interface.

---

## 📄 License

This project is licensed under the MIT License.

See the `LICENSE` file for details.
