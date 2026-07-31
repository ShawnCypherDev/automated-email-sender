import pandas as pd
from datetime import date, timedelta
from unittest.mock import patch

from main import query_data_and_send_email


@patch("main.send_email_now")
@patch("pandas.DataFrame.to_excel")   # Prevent writing to disk
def test_send_email_for_unpaid_customer(mock_to_excel, mock_send_email):
    df = pd.DataFrame([
        {
            "name": "John Doe",
            "email": "john@example.com",
            "invoice_no": "INV-001",
            "amount": 50,
            "due_date": pd.Timestamp("2026-08-01"),
            "reminder_date": pd.Timestamp(date.today()),
            "has_paid": "no",
            "email_sent": False,
        }
    ])

    result = query_data_and_send_email(df)

    mock_send_email.assert_called_once()
    assert result == "Total Emails Sent: 1"


@patch("main.send_email_now")
@patch("pandas.DataFrame.to_excel")
def test_do_not_send_if_customer_has_paid(mock_to_excel, mock_send_email):
    df = pd.DataFrame([
        {
            "name": "John Doe",
            "email": "john@example.com",
            "invoice_no": "INV-001",
            "amount": 50,
            "due_date": pd.Timestamp("2026-08-01"),
            "reminder_date": pd.Timestamp(date.today()),
            "has_paid": "yes",
            "email_sent": False,
        }
    ])

    result = query_data_and_send_email(df)

    mock_send_email.assert_not_called()
    assert result == "Total Emails Sent: 0"


@patch("main.send_email_now")
@patch("pandas.DataFrame.to_excel")
def test_do_not_send_if_email_already_sent(mock_to_excel, mock_send_email):
    df = pd.DataFrame([
        {
            "name": "John Doe",
            "email": "john@example.com",
            "invoice_no": "INV-001",
            "amount": 50,
            "due_date": pd.Timestamp("2026-08-01"),
            "reminder_date": pd.Timestamp(date.today()),
            "has_paid": "no",
            "email_sent": True,
        }
    ])

    result = query_data_and_send_email(df)

    mock_send_email.assert_not_called()
    assert result == "Total Emails Sent: 0"


@patch("main.send_email_now")
@patch("pandas.DataFrame.to_excel")
def test_do_not_send_before_reminder_date(mock_to_excel, mock_send_email):
    df = pd.DataFrame([
        {
            "name": "John Doe",
            "email": "john@example.com",
            "invoice_no": "INV-001",
            "amount": 50,
            "due_date": pd.Timestamp("2026-08-01"),
            "reminder_date": pd.Timestamp(date.today() + timedelta(days=1)),
            "has_paid": "no",
            "email_sent": False,
        }
    ])

    result = query_data_and_send_email(df)

    mock_send_email.assert_not_called()
    assert result == "Total Emails Sent: 0"


@patch("main.send_email_now")
@patch("pandas.DataFrame.to_excel")
def test_continue_if_email_fails(mock_to_excel, mock_send_email):
    mock_send_email.side_effect = Exception("SMTP Error")

    df = pd.DataFrame([
        {
            "name": "John Doe",
            "email": "john@example.com",
            "invoice_no": "INV-001",
            "amount": 50,
            "due_date": pd.Timestamp("2026-08-01"),
            "reminder_date": pd.Timestamp(date.today()),
            "has_paid": "no",
            "email_sent": False,
        }
    ])

    result = query_data_and_send_email(df)

    mock_send_email.assert_called_once()
    assert result == "Total Emails Sent: 0"