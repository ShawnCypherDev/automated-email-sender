import pytest
import pandas as pd
from datetime import date, timedelta
from unittest.mock import patch
from pathlib import Path
import sys

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.append(str(PROJECT_ROOT))

from main import query_data_and_send_email

def add_customer(
    name="John Doe", email="john@example.com", amount=50, invoice_no="INV-001",
    due_date=pd.Timestamp("2026-10-01"), reminder_date=pd.Timestamp(date.today()),
    has_paid="no", email_sent=False
    ):

    return {
        "name": name,
        "email": email,
        "invoice_no": invoice_no,
        "amount": amount,
        "due_date": due_date,
        "reminder_date": reminder_date,
        "has_paid": has_paid.lower(),
        "email_sent": email_sent,
    }



@patch("main.send_email_now")
@patch("pandas.DataFrame.to_excel")   # Prevent writing to disk
def test_send_email_for_unpaid_customer(mock_to_excel, mock_send_email):
    df = pd.DataFrame([add_customer()])

    result = query_data_and_send_email(df)

    mock_send_email.assert_called_once()
    assert result == 1


@patch("main.send_email_now")
@patch("pandas.DataFrame.to_excel")
def test_do_not_send_if_customer_has_paid(mock_to_excel, mock_send_email):
    df = pd.DataFrame([add_customer(has_paid="yes")])

    result = query_data_and_send_email(df)

    mock_send_email.assert_not_called()
    assert result == 0


@patch("main.send_email_now")
@patch("pandas.DataFrame.to_excel")
def test_do_not_send_if_email_already_sent(mock_to_excel, mock_send_email):
    df = pd.DataFrame([add_customer(email_sent=True)])

    result = query_data_and_send_email(df)

    mock_send_email.assert_not_called()
    assert result == 0


@patch("main.send_email_now")
@patch("pandas.DataFrame.to_excel")
def test_do_not_send_before_reminder_date(mock_to_excel, mock_send_email):
    df = pd.DataFrame([
        add_customer(reminder_date=pd.Timestamp(date.today() + timedelta(days=1)))
    ])

    result = query_data_and_send_email(df)

    mock_send_email.assert_not_called()
    assert result == 0


@patch("main.send_email_now")
@patch("pandas.DataFrame.to_excel")
def test_continue_if_email_fails(mock_to_excel, mock_send_email):
    mock_send_email.side_effect = Exception("SMTP Error")

    df = pd.DataFrame([add_customer()])

    result = query_data_and_send_email(df)

    mock_send_email.assert_called_once()
    assert result == 0